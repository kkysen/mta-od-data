//! Sums over a routing run's paths, for the reports:
//! `PathRiders` for `mta-od-data ridership`,
//! and `compare_dates` for `mta-od-data analyze free-transfers`.
//!
//! A date has ~7M path rows over ~2M distinct paths, and a path's text lists every stop it passes,
//! so when these sums were done in SQL, most of the work was splitting, joining, and grouping text.
//! Here, a path is a list of leg numbers, with each distinct leg's text stored once.
//! Riders are summed as integers, so the sums are exact, and the same in any order.

use std::collections::{HashMap, HashSet};
use std::fs::File;
use std::path::{Path, PathBuf};
use std::sync::Arc;

use anyhow::{Context, Result, ensure};
use arrow_array::cast::AsArray;
use arrow_array::types::{ArrowPrimitiveType, Decimal128Type, UInt8Type, UInt32Type};
use arrow_array::{
    Array, ArrayRef, BooleanArray, Decimal128Array, PrimitiveArray, RecordBatch, StringArray,
    UInt32Array,
};
use parquet::arrow::ProjectionMask;
use parquet::arrow::arrow_reader::{
    ArrowReaderMetadata, ArrowReaderOptions, ParquetRecordBatchReaderBuilder,
};
use pyo3::{Python, pyclass, pyfunction, pymethods};
use rayon::iter::{
    IndexedParallelIterator, IntoParallelIterator, IntoParallelRefIterator, ParallelIterator,
};
use rustc_hash::{FxHashMap, FxHashSet};

use crate::assign::write_table;
use crate::od::Riders;

/// The number of a leg within a `Legs`.
type Leg = u32;

/// No leg.
const NONE: Leg = u32::MAX;

/// Every distinct leg in some paths' texts, each given a number.
/// A leg is a ride, `<route> <stop>><stop>>...`, or a walk, `walk <from>><to>`.
#[derive(Default)]
struct Legs {
    numbers: FxHashMap<Arc<str>, Leg>,
    texts: Vec<Arc<str>>,
}

impl Legs {
    fn number(&mut self, text: &str) -> Leg {
        if let Some(&leg) = self.numbers.get(text) {
            return leg;
        }
        let leg = u32::try_from(self.texts.len()).expect("under 2^32 legs");
        let text: Arc<str> = text.into();
        self.texts.push(Arc::clone(&text));
        self.numbers.insert(text, leg);
        leg
    }

    /// A leg's route, or `walk`, and its stops.
    fn split(&self, leg: Leg) -> (&str, impl DoubleEndedIterator<Item = &str>) {
        let text = &self.texts[leg as usize];
        let (route, stops) = text.split_once(' ').expect("a route, then stops");
        (route, stops.split('>'))
    }

    fn is_walk(&self, leg: Leg) -> bool {
        self.split(leg).0 == "walk"
    }

    fn first_stop(&self, leg: Leg) -> &str {
        self.split(leg).1.next().expect("a leg has stops")
    }

    fn last_stop(&self, leg: Leg) -> &str {
        self.split(leg).1.next_back().expect("a leg has stops")
    }
}

/// The paths of a path texts file as lists of legs, indexed by `path_id`.
struct Paths {
    /// Path `i`'s legs are `legs[first[i]..first[i + 1]]`.
    first: Vec<u32>,
    legs: Vec<Leg>,
}

impl Paths {
    /// Reads the file at `path`, numbering its legs in `legs`.
    fn load(path: &Path, legs: &mut Legs) -> Result<Self> {
        let parts = map_row_groups(path, &["path_id", "path"], |batches| {
            // Each thread numbers legs on its own at first, and the numberings are merged afterwards.
            let mut legs = Legs::default();
            let (mut ids, mut numbers, mut ends) = (Vec::new(), Vec::new(), Vec::new());
            for batch in batches {
                let batch = batch?;
                ids.extend_from_slice(column::<UInt32Type>(&batch, 0)?.values());
                let texts = batch.column(1).as_string_opt::<i32>();
                for text in texts.context("`path` isn't a string")?.iter() {
                    let text = text.context("a path with no text")?;
                    numbers.extend(text.split(" | ").map(|leg| legs.number(leg)));
                    ends.push(numbers.len());
                }
            }
            Ok((ids, legs, numbers, ends))
        })?;
        let mut paths = Self {
            first: vec![0],
            legs: Vec::with_capacity(parts.iter().map(|(_, _, n, _)| n.len()).sum()),
        };
        for (ids, of_part, numbers, ends) in parts {
            for id in ids.iter().zip(paths.len()..) {
                ensure!(
                    *id.0 as usize == id.1,
                    "{}: `path_id`s don't count up from 0",
                    path.display()
                );
            }
            let renumbered: Vec<Leg> = of_part.texts.iter().map(|t| legs.number(t)).collect();
            let start = paths.legs.len();
            paths
                .legs
                .extend(numbers.iter().map(|&n| renumbered[n as usize]));
            for end in ends {
                paths.first.push(u32::try_from(start + end)?);
            }
        }
        Ok(paths)
    }

    fn len(&self) -> usize {
        self.first.len() - 1
    }

    fn get(&self, path: usize) -> &[Leg] {
        &self.legs[self.first[path] as usize..self.first[path + 1] as usize]
    }
}

/// Applies `f` to the batches of each row group of the Parquet file at `path`,
/// reading only `columns`, which must be in the file's order.
/// Each row group is processed on its own thread, and the results are in the file's order.
fn map_row_groups<T: Send>(
    path: &Path,
    columns: &[&str],
    f: impl Fn(&mut dyn Iterator<Item = Result<RecordBatch>>) -> Result<T> + Sync,
) -> Result<Vec<T>> {
    let open = || File::open(path).with_context(|| format!("opening {}", path.display()));
    let metadata = ArrowReaderMetadata::load(&open()?, ArrowReaderOptions::default())?;
    let schema = metadata.parquet_schema();
    let leaves = schema.columns();
    let indices = columns
        .iter()
        .map(|&name| {
            leaves
                .iter()
                .position(|c| c.name() == name)
                .with_context(|| format!("{} has no column {name:?}", path.display()))
        })
        .collect::<Result<Vec<_>>>()?;
    // A projection keeps the file's order.
    ensure!(
        indices.is_sorted(),
        "{}: columns not in order",
        path.display()
    );
    let mask = ProjectionMask::leaves(schema, indices);
    (0..metadata.metadata().num_row_groups())
        .into_par_iter()
        .with_max_len(1)
        .map(|group| {
            let reader =
                ParquetRecordBatchReaderBuilder::new_with_metadata(open()?, metadata.clone())
                    .with_projection(mask.clone())
                    .with_row_groups(vec![group])
                    .build()?;
            f(&mut reader.map(|batch| Ok(batch?)))
                .with_context(|| format!("reading {}", path.display()))
        })
        .collect()
}

/// `batch`'s `i`th column, with no nulls.
fn column<T: ArrowPrimitiveType>(batch: &RecordBatch, i: usize) -> Result<&PrimitiveArray<T>> {
    let name = || batch.schema_ref().field(i).name().clone();
    let column = batch.column(i);
    let values = column.as_primitive_opt::<T>().with_context(|| {
        format!(
            "{:?} is {}, not {}",
            name(),
            column.data_type(),
            T::DATA_TYPE
        )
    })?;
    ensure!(values.null_count() == 0, "{:?} has nulls", name());
    Ok(values)
}

/// One row of a path Parquet, or of a path riders one.
struct Row {
    /// The row's hour, or, in a path riders file, its `next_day`.
    when: u8,
    origin: u32,
    destination: u32,
    path: usize,
    /// In ten-thousandths.
    riders: i64,
    /// From entering until leaving the last train.
    secs: u32,
}

/// `write_paths`' columns that `fold_rows` reads.
const PATHS: &[&str] = &[
    "hour",
    "origin",
    "destination",
    "path_id",
    "riders",
    "wait_s",
    "in_vehicle_s",
    "walk_s",
];

/// `write_path_riders`' columns. There are no time columns, so a row's `secs` are 0.
const PATH_RIDERS: &[&str] = &["next_day", "origin", "destination", "path_id", "riders"];

/// Folds the rows of each row group of the Parquet file at `path`, each group on its own thread,
/// reading `columns`, which is `PATHS` or `PATH_RIDERS`.
/// `f` is given each row in turn, with a `T` that starts as `T::default()`.
fn fold_rows<T: Default + Send>(
    path: &Path,
    columns: &[&str],
    f: impl Fn(&mut T, Row) -> Result<()> + Sync,
) -> Result<Vec<T>> {
    map_row_groups(path, columns, |batches| {
        let mut folded = T::default();
        for batch in batches {
            let batch = batch?;
            let when = column::<UInt8Type>(&batch, 0)?.values();
            let u32s = |i: usize| -> Result<_> { Ok(column::<UInt32Type>(&batch, i)?.values()) };
            let (origins, destinations, paths) = (u32s(1)?, u32s(2)?, u32s(3)?);
            let riders = column::<Decimal128Type>(&batch, 4)?;
            ensure!(riders.scale() == Riders::SCALE, "riders' scale");
            let riders = riders.values();
            let secs: Vec<_> = (5..columns.len()).map(u32s).collect::<Result<_>>()?;
            for i in 0..batch.num_rows() {
                let row = Row {
                    when: when[i],
                    origin: origins[i],
                    destination: destinations[i],
                    path: paths[i] as usize,
                    riders: i64::try_from(riders[i])?,
                    secs: secs.iter().map(|secs| secs[i]).sum(),
                };
                f(&mut folded, row)?;
            }
        }
        Ok(folded)
    })
}

/// Sums for each path over some rows, covering the range from the first path seen to the last.
/// This is meant for one row group, which holds whole origins,
/// and no two origins share a path.
struct ByPath<T> {
    first: usize,
    sums: Vec<T>,
}

impl<T> Default for ByPath<T> {
    fn default() -> Self {
        Self {
            first: 0,
            sums: Vec::new(),
        }
    }
}

impl<T: Copy + Default> ByPath<T> {
    /// The `n` sums for `path`.
    fn at(&mut self, path: usize, n: usize) -> &mut [T] {
        if self.sums.is_empty() {
            self.first = path;
        } else if path < self.first {
            let before = (self.first - path) * n;
            self.sums
                .splice(0..0, std::iter::repeat_n(T::default(), before));
            self.first = path;
        }
        let i = (path - self.first) * n;
        if self.sums.len() < i + n {
            self.sums.resize(i + n, T::default());
        }
        &mut self.sums[i..i + n]
    }
}

/// What a row's riders are multiplied by on one day:
/// the ratio of fare evaders to paid riders,
/// and `mta-od-data scale-od`'s factors by origin and destination complex.
/// A complex with no trips from or to it has no factor.
type DayFactors = (f64, Option<(HashMap<u32, f64>, HashMap<u32, f64>)>);

/// The factors for a date and for the next one, which the service day's hours from 24 use.
type Factors = (DayFactors, DayFactors);

/// `DayFactors` with the factors in arrays indexed by complex.
struct Factor {
    riders: f64,
    scale: Option<(Vec<f64>, Vec<f64>)>,
}

impl Factor {
    fn new((riders, scale): &DayFactors) -> Self {
        let dense = |factors: &HashMap<u32, f64>| {
            let len = factors.keys().max().map_or(0, |&c| c as usize + 1);
            let mut dense = vec![0.0; len];
            for (&c, &f) in factors {
                dense[c as usize] = f;
            }
            dense
        };
        Self {
            riders: *riders,
            scale: scale.as_ref().map(|(o, d)| (dense(o), dense(d))),
        }
    }

    /// `row`'s riders, in `UNIT`s.
    fn of(&self, row: &Row) -> i64 {
        let at = |factors: &[f64], c: u32| factors.get(c as usize).copied().unwrap_or(0.0);
        let riders = row.riders as f64 / 10f64.powi(Riders::SCALE.into()) * self.riders;
        let riders = match &self.scale {
            None => riders,
            Some((origins, destinations)) => {
                riders * at(origins, row.origin) * at(destinations, row.destination)
            }
        };
        (riders * UNIT).round() as i64
    }
}

/// Riders are summed in ten-billionths, far below any digit reported.
const UNIT: f64 = 1e10;

/// A path riders Parquet, its path texts file, the number of days it stands for,
/// and the factors for each column.
type DateColumns = (PathBuf, PathBuf, i64, Vec<Factors>);

/// The average riders on each path over a routing run's dates, weighting each date by its days.
/// Riders can be counted in more than one way, with one column for each.
#[pyclass(frozen, module = "mta_od_data._raptor")]
pub struct PathRiders {
    legs: Legs,
    /// For each path texts file, its paths, and each path's riders by column, times `days`, in `UNIT`s.
    /// A path that appears in two files is listed twice, which is fine,
    /// since every sum here is over all paths.
    paths: Vec<(Paths, Vec<i64>)>,
    columns: usize,
    days: i64,
}

impl PathRiders {
    pub fn load(dates: &[DateColumns]) -> Result<Self> {
        let columns = dates.first().map_or(0, |(_, _, _, columns)| columns.len());
        let mut all = Self {
            legs: Legs::default(),
            paths: Vec::new(),
            columns,
            days: dates.iter().map(|&(_, _, days, _)| days).sum(),
        };
        let mut index: HashMap<&Path, usize> = HashMap::new();
        for (riders, texts, days, factors) in dates {
            ensure!(factors.len() == columns, "each date has the same columns");
            let i = match index.get(texts.as_path()) {
                Some(&i) => i,
                None => {
                    let paths = Paths::load(texts, &mut all.legs)?;
                    let riders = vec![0; paths.len() * columns];
                    all.paths.push((paths, riders));
                    index.insert(texts, all.paths.len() - 1);
                    all.paths.len() - 1
                }
            };
            let factors: Vec<[Factor; 2]> = factors
                .iter()
                .map(|(today, tomorrow)| [Factor::new(today), Factor::new(tomorrow)])
                .collect();
            let sums = fold_rows(riders, PATH_RIDERS, |sums: &mut ByPath<i64>, row| {
                let next_day = usize::from(row.when);
                for (sum, factors) in sums.at(row.path, columns).iter_mut().zip(&factors) {
                    *sum += factors[next_day].of(&row);
                }
                Ok(())
            })?;
            let of_paths = &mut all.paths[i].1;
            for of_group in sums {
                let first = of_group.first * columns;
                ensure!(
                    first + of_group.sums.len() <= of_paths.len(),
                    "{}: a path with no text in {}",
                    riders.display(),
                    texts.display()
                );
                for (all, sum) in of_paths[first..].iter_mut().zip(of_group.sums) {
                    *all += sum * days;
                }
            }
        }
        Ok(all)
    }

    /// Sums the riders on every path by key and column, and averages them, in `UNIT`s.
    /// `f` is given a path's legs and a function to call with each key the path counts toward.
    fn sum_by<K: Copy + Eq + std::hash::Hash + Ord + Send>(
        &self,
        f: impl Fn(&[Leg], &mut dyn FnMut(K)) + Sync,
    ) -> Vec<(K, Vec<i64>)> {
        let chunks: Vec<(&Paths, &[i64], std::ops::Range<usize>)> = self
            .paths
            .iter()
            .flat_map(|(paths, riders)| {
                (0..paths.len())
                    .step_by(CHUNK)
                    .map(move |i| (paths, riders.as_slice(), i..(i + CHUNK).min(paths.len())))
            })
            .collect();
        let columns = self.columns;
        // Each key's starting index in `sums`, which holds `columns` entries for each key.
        let merged = chunks
            .into_par_iter()
            .fold(
                || (FxHashMap::<K, usize>::default(), Vec::<i128>::new()),
                |(mut index, mut sums), (paths, riders, chunk)| {
                    for path in chunk {
                        let riders = &riders[path * columns..][..columns];
                        f(paths.get(path), &mut |key| {
                            let at = *index.entry(key).or_insert(sums.len());
                            if at == sums.len() {
                                sums.resize(at + columns, 0);
                            }
                            for (sum, &n) in sums[at..].iter_mut().zip(riders) {
                                *sum += i128::from(n);
                            }
                        });
                    }
                    (index, sums)
                },
            )
            .reduce(Default::default, |(mut index, mut sums), (from, more)| {
                if index.is_empty() {
                    return (from, more);
                }
                for (key, i) in from {
                    let at = *index.entry(key).or_insert(sums.len());
                    if at == sums.len() {
                        sums.resize(at + columns, 0);
                    }
                    for (sum, n) in sums[at..].iter_mut().zip(&more[i..i + columns]) {
                        *sum += n;
                    }
                }
                (index, sums)
            });
        let (index, sums) = merged;
        let days = i128::from(self.days);
        let average =
            |n: &i128| i64::try_from((n + days / 2) / days).expect("under a billion riders a day");
        let mut rows: Vec<(K, Vec<i64>)> = index
            .into_iter()
            .map(|(key, i)| (key, sums[i..i + columns].iter().map(average).collect()))
            .collect();
        rows.sort_unstable_by_key(|&(key, _)| key);
        rows
    }

    /// The next ride in `after`, the legs that follow, skipping walks, or `NONE`.
    /// `walks` says whether each leg is a walk.
    fn next_ride(walks: &[bool], after: &[Leg]) -> Leg {
        let mut rides = after.iter().filter(|&&l| !walks[l as usize]);
        rides.next().copied().unwrap_or(NONE)
    }
}

/// Paths summed at once by a thread.
const CHUNK: usize = 1 << 14;

#[pymethods]
impl PathRiders {
    /// For each of `dates`, its path riders Parquet, its path texts file, the number of days it stands for,
    /// and the `Factors` for each column.
    #[staticmethod]
    #[pyo3(name = "load")]
    fn py_load(py: Python<'_>, dates: Vec<DateColumns>) -> Result<Self> {
        py.detach(|| Self::load(&dates))
    }

    /// The days averaged over.
    #[getter]
    fn days(&self) -> i64 {
        self.days
    }

    /// The ways riders are counted.
    #[getter]
    fn columns(&self) -> usize {
        self.columns
    }

    /// Writes riders by each ride and the legs around it, as Parquets,
    /// each column's riders as `r0`, `r1`, and so on,
    /// exact decimals, so sums of them are the same in any order,
    /// and legs by number:
    /// - `legs`: each distinct `leg`'s `route`, or `walk`,
    ///   and its `stops`, separated by `>`;
    /// - `boards`: `leg`, the leg just `before` it, if any,
    ///   and whether boarding it is a `transfer`, i.e. not the path's first ride;
    /// - `alights`: `leg`, the leg just `after` it, if any,
    ///   and the path's `next_ride`, skipping any walk, if any.
    fn write_rides(
        &self,
        py: Python<'_>,
        legs: PathBuf,
        boards: PathBuf,
        alights: PathBuf,
    ) -> Result<()> {
        py.detach(|| {
            let split = || {
                let texts = self.legs.texts.iter();
                texts.map(|text| text.split_once(' ').expect("a route, then stops"))
            };
            write_table(
                &legs,
                vec![
                    (
                        "leg".into(),
                        Arc::new(UInt32Array::from_iter_values(
                            0..self.legs.texts.len() as Leg,
                        )),
                    ),
                    (
                        "route".into(),
                        Arc::new(StringArray::from_iter_values(
                            split().map(|(route, _)| route),
                        )),
                    ),
                    (
                        "stops".into(),
                        Arc::new(StringArray::from_iter_values(
                            split().map(|(_, stops)| stops),
                        )),
                    ),
                ],
            )?;
            let walks: Vec<bool> = (0..self.legs.texts.len() as Leg)
                .map(|leg| self.legs.is_walk(leg))
                .collect();
            let boarding = self.sum_by(|path, add: &mut dyn FnMut((Leg, Leg, bool))| {
                let (mut before, mut transfer) = (NONE, false);
                for &leg in path {
                    if !walks[leg as usize] {
                        add((leg, before, transfer));
                        transfer = true;
                    }
                    before = leg;
                }
            });
            let alighting = self.sum_by(|path, add: &mut dyn FnMut((Leg, Leg, Leg))| {
                for (i, &leg) in path.iter().enumerate() {
                    if !walks[leg as usize] {
                        let after = &path[i + 1..];
                        let next = after.first().copied().unwrap_or(NONE);
                        add((leg, next, Self::next_ride(&walks, after)));
                    }
                }
            });
            let legs = |legs: &mut dyn Iterator<Item = Leg>| -> ArrayRef {
                let legs = legs.map(|l| (l != NONE).then_some(l));
                Arc::new(legs.collect::<UInt32Array>())
            };
            let transfers: BooleanArray = boarding.iter().map(|&((.., t), _)| Some(t)).collect();
            let mut columns = vec![
                ("leg".into(), legs(&mut boarding.iter().map(|r| r.0.0))),
                ("before".into(), legs(&mut boarding.iter().map(|r| r.0.1))),
                ("transfer".into(), Arc::new(transfers) as ArrayRef),
            ];
            columns.extend(self.rider_columns(&boarding));
            write_table(&boards, columns)?;
            let mut columns = vec![
                ("leg".into(), legs(&mut alighting.iter().map(|r| r.0.0))),
                ("after".into(), legs(&mut alighting.iter().map(|r| r.0.1))),
                (
                    "next_ride".into(),
                    legs(&mut alighting.iter().map(|r| r.0.2)),
                ),
            ];
            columns.extend(self.rider_columns(&alighting));
            write_table(&alights, columns)
        })
    }

    /// The riders for each label, by column.
    /// A path counts once toward each label that any of its legs has.
    /// `labels` lists each leg's labels as `(leg, label)` pairs, with legs given by number.
    fn by_label(&self, py: Python<'_>, labels: Vec<(Leg, u32)>) -> Result<Vec<(u32, Vec<f64>)>> {
        let mut of_leg = vec![Vec::new(); self.legs.texts.len()];
        for (leg, label) in labels {
            let of_leg = of_leg.get_mut(leg as usize);
            of_leg.with_context(|| format!("no leg {leg}"))?.push(label);
        }
        let labels = of_leg;
        Ok(py.detach(|| {
            self.sum_by(|path, add| {
                for (i, &leg) in path.iter().enumerate() {
                    for label in &labels[leg as usize] {
                        let had = |&l: &Leg| labels[l as usize].contains(label);
                        if !path[..i].iter().any(had) {
                            add(*label);
                        }
                    }
                }
            })
            .into_iter()
            .map(|(label, riders)| (label, riders.iter().map(|&n| n as f64 / UNIT).collect()))
            .collect()
        }))
    }
}

impl PathRiders {
    fn rider_columns<'r, K>(
        &self,
        rows: &'r [(K, Vec<i64>)],
    ) -> impl Iterator<Item = (String, ArrayRef)> + use<'r, K> {
        (0..self.columns).map(move |k| {
            let riders = rows.iter().map(|(_, r)| i128::from(r[k]));
            let riders = Decimal128Array::from_iter_values(riders)
                .with_precision_and_scale(18, 10)
                .expect("a precision and scale there are");
            (format!("r{k}"), Arc::new(riders) as ArrayRef)
        })
    }
}

/// One date's paths and texts for the current network, the same with `--street-walks`,
/// and the transfers that added, as the stations walked from and to.
type DatePair = (
    (PathBuf, PathBuf),
    (PathBuf, PathBuf),
    HashSet<(String, String)>,
);

/// Riders changing from one ride to the next, by the station they get off at and the one they get on at.
type Changes = Vec<(String, String, f64)>;

/// A comparison of one date routed as today and with `--street-walks`.
#[pyclass(frozen, get_all, module = "mta_od_data._raptor")]
pub struct DateCompared {
    /// The riders on paths with street walks whose OD row was also routed as today.
    riders: f64,
    /// The seconds those riders save: each OD row's mean journey as today, minus each of its new paths'.
    saved: f64,
    /// The riders on a path that uses an added transfer, and the seconds they save.
    riders_with: f64,
    saved_with: f64,
    /// For each added transfer, its riders and the seconds they save,
    /// split evenly between the added transfers on a path: `(from, to, riders, saved)`.
    transfers: Vec<(String, String, f64, f64)>,
    changes_today: Changes,
    changes_free: Changes,
}

/// By origin, each OD row's riders and their total seconds, keyed by destination and hour.
type ByOrigin = FxHashMap<u32, FxHashMap<(u32, u8), (i64, i64)>>;

/// Compares each of `dates`.
pub fn compare_dates(dates: &[DatePair]) -> Result<Vec<DateCompared>> {
    let mut legs = Legs::default();
    let mut texts: HashMap<&Path, Paths> = HashMap::new();
    for ((_, today), (_, free), _) in dates {
        for file in [today, free] {
            if !texts.contains_key(file.as_path()) {
                texts.insert(file, Paths::load(file, &mut legs)?);
            }
        }
    }
    let walks: Vec<bool> = (0..legs.texts.len() as Leg)
        .map(|leg| legs.is_walk(leg))
        .collect();
    dates
        .iter()
        .map(|date| compare_date(date, &legs, &walks, &texts))
        .collect()
}

fn compare_date(
    ((today, today_texts), (free, free_texts), added): &DatePair,
    legs: &Legs,
    walks: &[bool],
    texts: &HashMap<&Path, Paths>,
) -> Result<DateCompared> {
    let scale = 10f64.powi(Riders::SCALE.into());
    let added: FxHashSet<Leg> = added
        .iter()
        .filter_map(|(a, b)| legs.numbers.get(format!("walk {a}>{b}").as_str()).copied())
        .collect();

    #[derive(Default)]
    struct Today {
        rows: ByOrigin,
        riders: ByPath<i64>,
    }
    let groups = fold_rows(today, PATHS, |sums: &mut Today, row| {
        if row.origin != row.destination {
            let rows = sums.rows.entry(row.origin).or_default();
            let sum = rows.entry((row.destination, row.when)).or_default();
            sum.0 += row.riders;
            sum.1 += row.riders * i64::from(row.secs);
            sums.riders.at(row.path, 1)[0] += row.riders;
        }
        Ok(())
    })?;
    let mut rows = ByOrigin::default();
    let mut today_riders = Vec::with_capacity(groups.len());
    for group in groups {
        for (origin, more) in group.rows {
            let of_origin = rows.entry(origin).or_default();
            if of_origin.is_empty() {
                *of_origin = more;
                continue;
            }
            for (key, (riders, secs)) in more {
                let sum = of_origin.entry(key).or_default();
                sum.0 += riders;
                sum.1 += secs;
            }
        }
        today_riders.push(group.riders);
    }

    #[derive(Default)]
    struct Free {
        /// The riders on each path, from every OD row except those within one complex.
        riders: ByPath<i64>,
        /// The riders whose OD row also exists as today, and the seconds they save.
        saved: ByPath<(f64, f64)>,
    }
    let groups = fold_rows(free, PATHS, |sums: &mut Free, row| {
        if row.origin == row.destination {
            return Ok(());
        }
        sums.riders.at(row.path, 1)[0] += row.riders;
        let today = rows
            .get(&row.origin)
            .and_then(|r| r.get(&(row.destination, row.when)));
        if let Some(&(riders, secs)) = today {
            let sum = &mut sums.saved.at(row.path, 1)[0];
            let of_row = row.riders as f64 / scale;
            sum.0 += of_row;
            // If the row's riders as today round to none, there's no journey to compare against.
            if riders > 0 {
                sum.1 += of_row * (secs as f64 / riders as f64 - f64::from(row.secs));
            }
        }
        Ok(())
    })?;

    let paths = &texts[free_texts.as_path()];
    let mut date = DateCompared {
        riders: 0.0,
        saved: 0.0,
        riders_with: 0.0,
        saved_with: 0.0,
        transfers: Vec::new(),
        changes_today: changes(
            &texts[today_texts.as_path()],
            today_riders.iter(),
            legs,
            walks,
        ),
        changes_free: changes(paths, groups.iter().map(|g| &g.riders), legs, walks),
    };
    let mut transfers: FxHashMap<Leg, (f64, f64)> = FxHashMap::default();
    for group in &groups {
        for (path, &(riders, saved)) in (group.saved.first..).zip(&group.saved.sums) {
            date.riders += riders;
            date.saved += saved;
            let made = || paths.get(path).iter().filter(|l| added.contains(l));
            let n = made().count();
            if n > 0 {
                date.riders_with += riders;
                date.saved_with += saved;
            }
            for &leg in made() {
                let sum = transfers.entry(leg).or_default();
                sum.0 += riders;
                sum.1 += saved / n as f64;
            }
        }
    }
    date.transfers = transfers
        .into_iter()
        .map(|(leg, (riders, saved))| {
            let (from, to) = (legs.first_stop(leg), legs.last_stop(leg));
            (from.to_owned(), to.to_owned(), riders, saved)
        })
        .collect();
    date.transfers
        .sort_unstable_by(|a, b| (&a.0, &a.1).cmp(&(&b.0, &b.1)));
    Ok(date)
}

/// The riders, by path, who change from each ride to the path's next ride, skipping any walk,
/// keyed and ordered by where they get off and where they get on.
fn changes<'r>(
    paths: &Paths,
    riders: impl Iterator<Item = &'r ByPath<i64>>,
    legs: &Legs,
    walks: &[bool],
) -> Changes {
    let riders: Vec<&ByPath<i64>> = riders.collect();
    let by_group: Vec<FxHashMap<(Leg, Leg), i64>> = riders
        .par_iter()
        .map(|group| {
            let mut sums: FxHashMap<(Leg, Leg), i64> = FxHashMap::default();
            for (path, &riders) in (group.first..).zip(&group.sums) {
                let rides = || paths.get(path).iter().filter(|&&l| !walks[l as usize]);
                for (&ride, &next) in rides().zip(rides().skip(1)) {
                    *sums.entry((ride, next)).or_default() += riders;
                }
            }
            sums
        })
        .collect();
    let mut sums: std::collections::BTreeMap<(&str, &str), i64> = Default::default();
    for ((ride, next), riders) in by_group.into_iter().flatten() {
        *sums
            .entry((legs.last_stop(ride), legs.first_stop(next)))
            .or_default() += riders;
    }
    sums.into_iter()
        .map(|((off, on), n)| {
            let riders = n as f64 / 10f64.powi(Riders::SCALE.into());
            (off.to_owned(), on.to_owned(), riders)
        })
        .collect()
}

/// `compare_dates`, without holding the GIL.
#[pyfunction(name = "compare_dates")]
pub fn py_compare_dates(py: Python<'_>, dates: Vec<DatePair>) -> Result<Vec<DateCompared>> {
    py.detach(|| compare_dates(&dates))
}
