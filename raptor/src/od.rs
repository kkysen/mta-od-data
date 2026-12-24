//! Loads the OD data's rows for one (year, month, day of week),
//! and finds each station complex's stops in a timetable.

use std::collections::{BTreeMap, HashSet};
use std::fs::File;
use std::ops::Range;
use std::path::Path;

use anyhow::{Context, Result, bail};
use arrow_array::cast::AsArray;
use arrow_array::types::{Decimal128Type, Int64Type};
use arrow_array::{Array, RecordBatch};
use arrow_schema::DataType;
use jiff::ToSpan;
use jiff::civil::{Date, Weekday};
use parquet::arrow::ProjectionMask;
use parquet::arrow::arrow_reader::{
    ArrowReaderMetadata, ArrowReaderOptions, ParquetRecordBatchReaderBuilder,
};
use parquet::file::metadata::{ParquetMetaData, RowGroupMetaData};
use parquet::file::statistics::Statistics;
use rayon::iter::ParallelIterator;
use rayon::slice::ParallelSlice;
use serde::Deserialize;

use crate::timetable::{SERVICE_DAY_START, StopIdx, Timetable};

/// Station complex IDs go up to ~640.
pub type ComplexId = u16;

/// A rider count in ten-thousandths, exactly matching the OD Parquet's `DECIMAL(9,4)`
/// in half the space of an `f64`
/// (an `f32` can't hold 4 decimal places above 1,024).
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq, PartialOrd, Ord)]
pub struct Riders(pub u32);

impl Riders {
    /// The number of decimal places.
    pub const SCALE: i8 = 4;
    const UNIT: f64 = 1e4;

    /// Rounded to the nearest ten-thousandth.
    pub fn from_f64(riders: f64) -> Self {
        Self((riders * Self::UNIT).round() as u32)
    }

    pub fn to_f64(self) -> f64 {
        f64::from(self.0) / Self::UNIT
    }
}

/// One OD row: the average riders, for a (month, day of week),
/// going from one complex to another and entering in one hour.
#[derive(Clone, Debug, PartialEq)]
pub struct OdRow {
    pub hour: u8,
    pub origin: ComplexId,
    pub destination: ComplexId,
    pub riders: Riders,
}

const YEAR: &str = "Year";
const MONTH: &str = "Month";
const DAY_OF_WEEK: &str = "Day of Week";
const HOUR: &str = "Hour of Day";
const ORIGIN: &str = "Origin Station Complex ID";
const DESTINATION: &str = "Destination Station Complex ID";
const RIDERSHIP: &str = "Estimated Average Ridership";

/// The name the OD data uses for `date`'s day of week.
pub fn day_of_week(date: Date) -> &'static str {
    match date.weekday() {
        Weekday::Monday => "Monday",
        Weekday::Tuesday => "Tuesday",
        Weekday::Wednesday => "Wednesday",
        Weekday::Thursday => "Thursday",
        Weekday::Friday => "Friday",
        Weekday::Saturday => "Saturday",
        Weekday::Sunday => "Sunday",
    }
}

/// The rows of the OD Parquet (the output of `mta-od-data fetch od`)
/// for `date`'s service day (see `SERVICE_DAY_START`).
/// These are the hours from the service day's start for `date`'s (year, month, day of week),
/// and the next date's hours before the start, numbered from 24.
pub fn load_service_day(path: &Path, date: Date) -> Result<Vec<OdRow>> {
    let mut days = load_service_days(path, &[date])?;
    Ok(days.pop().unwrap_or_default())
}

/// `load_service_day` for each of `dates`, reading the file once.
/// Row groups are decoded in parallel,
/// since on one core, loading took longer than the routing it runs alongside.
/// Only the row groups that may contain the dates' rows are read.
/// There are few of them when the file is sorted by year, month, and day of week,
/// as `fetch od` writes it.
pub fn load_service_days(path: &Path, dates: &[Date]) -> Result<Vec<Vec<OdRow>>> {
    let open = || File::open(path).with_context(|| format!("opening {}", path.display()));
    let metadata = ArrowReaderMetadata::load(&open()?, ArrowReaderOptions::default())?;
    let schema = metadata.parquet_schema();
    let columns = [
        YEAR,
        MONTH,
        DAY_OF_WEEK,
        HOUR,
        ORIGIN,
        DESTINATION,
        RIDERSHIP,
    ];
    let indices = columns
        .iter()
        .map(|&name| {
            schema
                .columns()
                .iter()
                .position(|c| c.name() == name)
                .with_context(|| format!("{} has no column {name:?}", path.display()))
        })
        .collect::<Result<Vec<_>>>()?;
    let day_columns = [indices[0], indices[1], indices[2]];
    let mask = ProjectionMask::leaves(schema, indices);

    let start = i64::from(SERVICE_DAY_START / (60 * 60));
    let mut slices = Vec::new();
    for (k, &date) in dates.iter().enumerate() {
        slices.push(Slice::new(date, start..24, 0, k));
        slices.push(Slice::new(date.checked_add(1.day())?, 0..start, 24, k));
    }
    let row_groups = row_groups_with(metadata.metadata(), day_columns, &slices);
    // Use a few chunks per thread, so that threads that finish early can take more.
    let chunk = row_groups
        .len()
        .div_ceil(4 * rayon::current_num_threads())
        .max(1);
    let chunks: Vec<Vec<Vec<OdRow>>> = row_groups
        .par_chunks(chunk)
        .map(|row_groups| -> Result<_> {
            let reader =
                ParquetRecordBatchReaderBuilder::new_with_metadata(open()?, metadata.clone())
                    .with_projection(mask.clone())
                    .with_row_groups(row_groups.to_vec())
                    .build()?;
            let mut rows = vec![Vec::new(); dates.len()];
            for batch in reader {
                read_batch(&batch?, &slices, &mut rows)?;
            }
            Ok(rows)
        })
        .collect::<Result<_>>()?;
    // Concatenate in the file's order, as if a single reader had read it.
    let mut rows: Vec<Vec<OdRow>> = (0..dates.len())
        .map(|k| Vec::with_capacity(chunks.iter().map(|c| c[k].len()).sum()))
        .collect();
    for chunk in chunks {
        for (rows, chunk) in rows.iter_mut().zip(chunk) {
            rows.extend(chunk);
        }
    }
    Ok(rows)
}

/// The row groups that may contain rows of `slices`,
/// judging by their statistics for the year, month, and day of week columns, at `columns`.
fn row_groups_with(
    metadata: &ParquetMetaData,
    [year, month, day]: [usize; 3],
    slices: &[Slice],
) -> Vec<usize> {
    (0..metadata.num_row_groups())
        .filter(|&i| {
            let group = metadata.row_group(i);
            slices.iter().any(|s| {
                may_have_int(group, year, s.year)
                    && may_have_int(group, month, s.month)
                    && may_have_text(group, day, s.day)
            })
        })
        .collect()
}

/// Whether `group`'s integer `column` may contain `value`. Without statistics, assumes it may.
fn may_have_int(group: &RowGroupMetaData, column: usize, value: i64) -> bool {
    let Some(Statistics::Int64(s)) = group.column(column).statistics() else {
        return true;
    };
    s.min_opt().is_none_or(|&min| min <= value) && s.max_opt().is_none_or(|&max| value <= max)
}

/// Like `may_have_int`, but for a string column.
fn may_have_text(group: &RowGroupMetaData, column: usize, value: &str) -> bool {
    let Some(Statistics::ByteArray(s)) = group.column(column).statistics() else {
        return true;
    };
    let value = value.as_bytes();
    s.min_opt().is_none_or(|min| min.data() <= value)
        && s.max_opt().is_none_or(|max| value <= max.data())
}

/// Some hours of one (year, month, day of week) of the OD data,
/// and the service day those hours belong to.
struct Slice {
    year: i64,
    month: i64,
    day: &'static str,
    hours: Range<i64>,
    /// Added to the hours to put them on the service day's clock.
    shift: u8,
    /// The index of the service day.
    to: usize,
}

impl Slice {
    fn new(date: Date, hours: Range<i64>, shift: u8, to: usize) -> Self {
        Self {
            year: i64::from(date.year()),
            month: i64::from(date.month()),
            day: day_of_week(date),
            hours,
            shift,
            to,
        }
    }
}

/// Appends each of `batch`'s rows that's in any of `slices` to that slice's service day in `rows`.
fn read_batch(batch: &RecordBatch, slices: &[Slice], rows: &mut [Vec<OdRow>]) -> Result<()> {
    let column = |name: &str| {
        batch
            .column_by_name(name)
            .with_context(|| format!("no column {name:?}"))
    };
    let int = |name: &str| -> Result<_> {
        column(name)?
            .as_primitive_opt::<Int64Type>()
            .with_context(|| format!("{name:?} isn't INT64"))
    };
    let (years, months, hours) = (int(YEAR)?, int(MONTH)?, int(HOUR)?);
    let (origins, destinations) = (int(ORIGIN)?, int(DESTINATION)?);
    let days = column(DAY_OF_WEEK)?;
    let days = days
        .as_string_opt::<i32>()
        .with_context(|| format!("{DAY_OF_WEEK:?} isn't a string"))?;
    let ridership = column(RIDERSHIP)?;
    let DataType::Decimal128(_, scale) = *ridership.data_type() else {
        bail!("{RIDERSHIP:?} is {}, not a decimal", ridership.data_type());
    };
    if scale != Riders::SCALE {
        bail!("{RIDERSHIP:?} has scale {scale}, not {}", Riders::SCALE);
    }
    let ridership = ridership.as_primitive::<Decimal128Type>();

    for i in 0..batch.num_rows() {
        let (year, month, hour) = (years.value(i), months.value(i), hours.value(i));
        // Two service days may share a (year, month, day of week), in which case both get the row.
        let mut matching = slices
            .iter()
            .filter(|s| {
                s.year == year
                    && s.month == month
                    && s.hours.contains(&hour)
                    && s.day == days.value(i)
            })
            .peekable();
        if matching.peek().is_none() {
            continue;
        }
        if [
            years.is_null(i),
            hours.is_null(i),
            origins.is_null(i),
            destinations.is_null(i),
            ridership.is_null(i),
        ]
        .contains(&true)
        {
            bail!("OD row with a null");
        }
        let row = OdRow {
            hour: u8::try_from(hour)?,
            origin: ComplexId::try_from(origins.value(i))?,
            destination: ComplexId::try_from(destinations.value(i))?,
            riders: Riders(u32::try_from(ridership.value(i))?),
        };
        for s in matching {
            rows[s.to].push(OdRow {
                hour: row.hour + s.shift,
                ..row.clone()
            });
        }
    }
    Ok(())
}

#[derive(Deserialize)]
struct StationRow {
    gtfs_stop_id: String,
    complex_id: ComplexId,
}

/// The stops in a timetable that trains serve, for each complex,
/// read from the station reference CSV (`data/stations.csv`).
pub struct Complexes {
    pub stops: BTreeMap<ComplexId, Vec<StopIdx>>,
    /// `gtfs_stop_id`s that aren't in the timetable.
    pub unknown_stops: Vec<String>,
    /// Stops that are in the timetable, but that no trip serves on its date.
    pub unserved_stops: Vec<String>,
}

impl Complexes {
    pub fn load(stations_csv: &Path, tt: &Timetable) -> Result<Self> {
        let served: HashSet<StopIdx> = tt
            .patterns
            .iter()
            .flat_map(|p| p.stops.iter().copied())
            .collect();
        let mut complexes = Self {
            stops: BTreeMap::new(),
            unknown_stops: Vec::new(),
            unserved_stops: Vec::new(),
        };
        let mut reader = csv::Reader::from_path(stations_csv)
            .with_context(|| format!("opening {}", stations_csv.display()))?;
        for row in reader.deserialize() {
            let row: StationRow = row?;
            let stops = complexes.stops.entry(row.complex_id).or_default();
            let at = tt.stops_at(&row.gtfs_stop_id);
            let len = stops.len();
            stops.extend(at.iter().filter(|s| served.contains(s)));
            if at.is_empty() {
                complexes.unknown_stops.push(row.gtfs_stop_id);
            } else if stops.len() == len {
                complexes.unserved_stops.push(row.gtfs_stop_id);
            }
        }
        Ok(complexes)
    }
}

#[cfg(test)]
mod tests {
    use super::*;

    use std::sync::Arc;

    use arrow_array::{Decimal128Array, Int64Array, StringArray};
    use parquet::arrow::ArrowWriter;
    use parquet::file::properties::WriterProperties;

    #[test]
    fn service_day_of_parquet() {
        let ints = |v: &[i64]| Arc::new(Int64Array::from(v.to_vec())) as Arc<dyn Array>;
        let batch = RecordBatch::try_from_iter([
            (YEAR, ints(&[2025, 2025, 2025, 2024, 2025, 2025, 2025])),
            (MONTH, ints(&[9, 9, 10, 9, 9, 9, 9])),
            (
                DAY_OF_WEEK,
                Arc::new(StringArray::from(vec![
                    "Wednesday",
                    "Tuesday",
                    "Wednesday",
                    "Wednesday",
                    "Wednesday",
                    "Thursday",
                    "Thursday",
                ])) as _,
            ),
            (HOUR, ints(&[8, 8, 8, 8, 2, 3, 4])),
            (ORIGIN, ints(&[1, 1, 1, 1, 1, 1, 1])),
            (DESTINATION, ints(&[2, 2, 2, 2, 2, 2, 2])),
            (
                RIDERSHIP,
                Arc::new(
                    Decimal128Array::from(vec![12_345, 1, 1, 1, 1, 7, 1])
                        .with_precision_and_scale(9, 4)
                        .unwrap(),
                ) as _,
            ),
        ])
        .unwrap();
        let path =
            std::env::temp_dir().join(format!("raptor-od-test-{}.parquet", std::process::id()));
        // One row group per row, so that each row is read or skipped on its own.
        let properties = WriterProperties::builder()
            .set_max_row_group_row_count(Some(1))
            .build();
        let file = File::create(&path).unwrap();
        let mut writer = ArrowWriter::try_new(file, batch.schema(), Some(properties)).unwrap();
        writer.write(&batch).unwrap();
        let metadata = writer.close().unwrap();

        let date = Date::new(2025, 9, 3).unwrap();
        let rows = load_service_day(&path, date);
        std::fs::remove_file(&path).unwrap();
        let slices = [
            Slice::new(date, 4..24, 0, 0),
            Slice::new(date.tomorrow().unwrap(), 0..4, 24, 0),
        ];
        // The row groups for September 2025's Wednesdays and Thursdays, at any hour.
        assert_eq!(row_groups_with(&metadata, [0, 1, 2], &slices), [0, 4, 5, 6]);
        let row = |hour, riders| OdRow {
            hour,
            origin: 1,
            destination: 2,
            riders: Riders(riders),
        };
        // Wednesday's 02:00 belongs to Tuesday's service day, and Thursday's 03:00 to Wednesday's.
        assert_eq!(rows.unwrap(), [row(8, 12_345), row(27, 7)]);
    }

    #[test]
    fn day_names() {
        assert_eq!(day_of_week(Date::new(2025, 9, 3).unwrap()), "Wednesday");
        assert_eq!(day_of_week(Date::new(2025, 9, 7).unwrap()), "Sunday");
    }
}
