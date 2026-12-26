//! Assigns journeys to the MTA OD data's riders using RAPTOR; see `raptor_design.md`.
//! Python calls it through the `mta_od_data._raptor` module.

pub mod assign;
pub mod batch;
pub mod calendar;
pub mod cars;
pub mod gtfs;
pub mod lidar;
pub mod od;
pub mod passages;
pub mod pathways;
pub mod plans;
pub mod platform_walks;
pub mod platforms;
pub mod raptor;
pub mod report;
pub mod speeds;
pub mod sums;
pub mod timetable;
pub mod walks;

use std::collections::VecDeque;
use std::path::{Path, PathBuf};
use std::time::Instant;

use anyhow::{Context, Result};
use jiff::civil::{Date, Weekday};
use pyo3::types::{PyModule, PyModuleMethods};
use pyo3::{Bound, PyResult, Python, pyclass, pyfunction, pymethods, pymodule, wrap_pyfunction};
use rayon::iter::{IntoParallelRefIterator, ParallelIterator};

use crate::assign::{
    Config, DEFAULT_FARE_GATE_PENALTY_MIN, Transfers, TripLoads, Unassigned, assign_days,
    write_path_riders, write_path_texts, write_paths, write_platform_waits, write_trips,
    write_wait_histogram,
};
use crate::batch::{Version, load_versions, pick_dates};
use crate::gtfs::{Feed, Secs, parse_time};
use crate::od::{Complexes, OdRow, load_service_day, load_service_days};
use crate::plans::Plans;
use crate::platform_walks::PlatformWalks;
use crate::platforms::Platforms;
use crate::raptor::Router;
use crate::report::Timings;
use crate::sums::{DateCompared, PathRiders, py_compare_dates};
use crate::timetable::{StopIdx, Timetable};
use crate::walks::{PLATFORM_EDGES, StreetWalks, Walks};

/// Use mimalloc, since assigning a date allocates path texts, journeys, and intervals on every core,
/// and glibc's `malloc` and `free` took ~26% of a date's profiling samples.
#[cfg(not(feature = "dhat-heap"))]
#[global_allocator]
static ALLOCATOR: mimalloc::MiMalloc = mimalloc::MiMalloc;

#[cfg(feature = "dhat-heap")]
#[global_allocator]
static ALLOCATOR: dhat::Alloc = dhat::Alloc;

/// What `assign_date` did.
#[pyclass(frozen, get_all, module = "mta_od_data._raptor")]
pub struct AssignSummary {
    pub riders_in: f64,
    pub riders_assigned: f64,
    pub unassigned_no_stops: f64,
    pub unassigned_unreachable: f64,
    pub unassigned_no_departure: f64,
    /// How many path rows were written.
    pub paths: usize,
    /// The Parquet file of the paths' texts, by `path_id`,
    /// which is shared with the other dates routed together with this one.
    pub path_texts: PathBuf,
    /// The summary from `report::assignment`, for printing.
    pub report: String,
}

/// The inputs for transfers between complexes on the streets:
/// the street map, an `.osm.pbf`, and the time from each station entrance to its platforms
/// (`walks::load_stations`).
#[derive(Clone, Copy)]
pub struct Streets<'a> {
    pub osm: &'a Path,
    pub access: &'a Path,
}

impl Streets<'_> {
    /// Computes walks on the streets between station entrances.
    /// The walks measured inside stations are timed with `config`'s speeds and cars,
    /// so they're always the same ones routing uses.
    /// The modeled stations' files are read from `dir`, the config's directory.
    fn walk(&self, config: &Config, dir: &Path) -> Result<StreetWalks> {
        let stations = walks::load_stations(self.access, dir, &config.speeds, &config.cars)?;
        let osm = streets::osm::Osm::read(self.osm)?;
        let graph = streets::Graph::build(&osm);
        drop(osm);
        Ok(StreetWalks::compute(
            &graph,
            &stations,
            &[],
            walks::WALKING_SPEED_MM_PER_S,
            0,
        ))
    }
}

/// The path of a date's street transfers file, in the same directory as its paths file, `out`.
pub fn street_transfers_out(out: &Path, date: Date) -> PathBuf {
    out.with_file_name(format!("street-transfers-{date}.csv"))
}

/// Writes `transfers`, `(from, to, walk)`, to the CSV at `path`, listing each pair once.
/// Stops are written as station IDs, which is how path texts name the ends of walks.
fn write_street_transfers(
    path: &Path,
    tt: &Timetable,
    transfers: &[(StopIdx, StopIdx, Secs)],
) -> Result<()> {
    let id = |s: StopIdx| tt.stops[s as usize].station.as_str();
    let mut rows: Vec<(&str, &str, Secs)> = transfers
        .iter()
        .map(|&(a, b, walk)| (id(a), id(b), walk))
        .collect();
    rows.sort_unstable();
    // All of a station's stops count as one for walking, including each direction's
    // and those split by platform.
    rows.dedup_by_key(|&mut (a, b, _)| (a, b));
    let mut out =
        csv::Writer::from_path(path).with_context(|| format!("writing {}", path.display()))?;
    out.write_record(["from_stop_id", "to_stop_id", "walk"])?;
    for (a, b, walk) in rows {
        out.write_record([a, b, &walk.to_string()])?;
    }
    out.flush()?;
    Ok(())
}

/// One date to assign, on its feed version, writing its paths to `out`.
/// Its path texts go beside the first `out` of the dates routed together.
pub struct Job<'a> {
    pub version: &'a Version,
    pub date: Date,
    pub out: PathBuf,
}

/// Assigns `date`'s OD rows on `version`'s timetable for it,
/// with the config at `config`, and writes the paths to `out`, zstd at `zstd_level`,
/// changing trains between complexes on the streets too with `streets`.
#[allow(clippy::too_many_arguments)]
pub fn assign_date(
    version: &Version,
    date: Date,
    od: &Path,
    stations: &Path,
    platforms: &Path,
    config: &Path,
    streets: Option<Streets>,
    out: &Path,
    zstd_level: i32,
) -> Result<AssignSummary> {
    let job = Job {
        version,
        date,
        out: out.to_owned(),
    };
    let mut summaries = assign_dates(
        &[job],
        od,
        stations,
        platforms,
        config,
        streets,
        zstd_level,
        true,
    )?;
    Ok(summaries.pop().expect("one summary per job"))
}

/// Dates whose timetables route the same, which share one routing.
struct Group {
    tt: Timetable,
    complexes: Complexes,
    /// Indices into the jobs.
    jobs: Vec<usize>,
}

/// The IDs of each pattern's trips. These are specific to a date:
/// a group uses its first date's timetable, which doesn't have the other dates' trip IDs
/// (`routes_like` ignores them).
fn trip_ids(tt: &Timetable) -> Vec<Vec<String>> {
    tt.patterns
        .iter()
        .map(|p| p.trips.iter().map(|t| t.trip_id.clone()).collect())
        .collect()
}

/// Assigns each job's date like `assign_date` does,
/// but routes each distinct timetable only once, for all the dates that have it.
/// For example, a feed version's Mondays through Thursdays mostly share one timetable.
/// With `streets`, riders can also change trains between complexes by walking on the streets,
/// leaving the system and re-entering without paying again, at the config's walking speeds.
/// The transfers this adds for each date are written beside its paths
/// (`street_transfers_out`).
/// Without `hourly`, the paths aren't written to `out`, only each path's riders over the whole day
/// (`path_riders_out`), which is a sixth of the size and all that most reports read.
/// The length of each stop's platform (`PLATFORM_EDGES`) is read from the file next to `stations`,
/// and used for transfers whose stairs' location isn't known.
/// The summaries are in the same order as `jobs`.
#[allow(clippy::too_many_arguments)]
pub fn assign_dates(
    jobs: &[Job],
    od: &Path,
    stations: &Path,
    platforms: &Path,
    config: &Path,
    streets: Option<Streets>,
    zstd_level: i32,
    hourly: bool,
) -> Result<Vec<AssignSummary>> {
    // The profiler writes `dhat-heap.json` to the working directory when dropped.
    #[cfg(feature = "dhat-heap")]
    let _profiler = dhat::Profiler::new_heap();
    // The walks and passages measured for `raptor` are read from the config's directory.
    let dir = config
        .parent()
        .with_context(|| format!("{} is in no directory", config.display()))?;
    let (config, config_text) = Config::load(config)?;

    let platforms = match config.transfers {
        Transfers::Osm => Some(Platforms::load(platforms)?),
        Transfers::Gtfs => None,
    };

    let plans = Plans::load(dir)?;
    let platform_walks = PlatformWalks::load(
        &stations.with_file_name(PLATFORM_EDGES),
        &plans,
        &config.speeds,
        &config.cars,
    )?;
    let passages = passages::load(dir)?;
    let lidar_walks = lidar::load(dir)?;
    let osm_walks = lidar::load_osm(dir)?;
    let drawn_walks = lidar::load_drawn(dir)?;
    let street_walks = streets.map(|s| s.walk(&config, dir)).transpose()?;
    let start = Instant::now();
    let timetables: Vec<(Timetable, Complexes)> = jobs
        .par_iter()
        .map(|job| -> Result<_> {
            let mut tt = Timetable::build(&job.version.feed, job.date)?;
            if let Some(platforms) = &platforms {
                tt.split_platforms(platforms);
            }
            let complexes = Complexes::load(stations, &tt)?;
            match config.transfers {
                Transfers::Gtfs => {}
                Transfers::Osm => tt.use_osm_transfers(
                    complexes.stops.values().map(Vec::as_slice),
                    platforms.as_ref().expect("loaded for osm"),
                    &platform_walks,
                    &config.speeds,
                ),
            }
            // Walks along OSM's indoor ways, where OSM has any, override the estimates for OSM transfers.
            tt.use_walks(&osm_walks, &plans, &config.speeds, &config.cars);
            // Walks read off station drawings override those.
            tt.use_walks(&drawn_walks, &plans, &config.speeds, &config.cars);
            // Pathways, where a feed has them, override both.
            if !job.version.feed.pathways.is_empty() {
                let gate_penalty = (config.fare_gate_penalty_min * 60.0).round() as Secs;
                let (walks, report) =
                    pathways::walks(&job.version.feed, &tt, gate_penalty, pathways::MAX_WALK);
                tt.use_pathways(&walks, &report.covered);
            }
            // Walks from LiDAR maps override any other walk inside the fare gates.
            // They're applied before passages, whose walks are computed from them.
            // The maps may measure a platform from its other end, so they don't use the plans.
            tt.use_walks(
                &lidar_walks,
                &Plans::default(),
                &config.speeds,
                &config.cars,
            );
            tt.use_passages(&passages, &complexes, &platform_walks, &config.speeds);
            // Street transfers go last, so that they don't replace any existing walk.
            if let Some(all) = &street_walks {
                let walks = Walks::for_feed(all, &[&tt], &[]);
                let added = tt.use_street_transfers(&walks.all_transfers);
                write_street_transfers(&street_transfers_out(&job.out, job.date), &tt, &added)?;
            }
            Ok((tt, complexes))
        })
        .collect::<Result<_>>()?;
    let mut groups: Vec<Group> = Vec::new();
    let mut job_trip_ids = Vec::with_capacity(jobs.len());
    for (i, (tt, complexes)) in timetables.into_iter().enumerate() {
        job_trip_ids.push(trip_ids(&tt));
        match groups.iter_mut().find(|g| g.tt.routes_like(&tt)) {
            Some(group) => group.jobs.push(i),
            None => groups.push(Group {
                tt,
                complexes,
                jobs: vec![i],
            }),
        }
    }
    eprintln!(
        "built {} timetables, {} distinct, in {:.1?}",
        jobs.len(),
        groups.len(),
        start.elapsed()
    );

    let mut summaries: Vec<Option<AssignSummary>> = jobs.iter().map(|_| None).collect();
    let dates = |group: &Group| -> Vec<Date> { group.jobs.iter().map(|&i| jobs[i].date).collect() };
    // One timetable's dates are loaded while the previous one's are assigned,
    // and up to `WRITERS` threads writing output files run while later ones are assigned.
    std::thread::scope(|scope| -> Result<()> {
        let load = |group: &Group| {
            let dates = dates(group);
            scope.spawn(move || -> Result<_> {
                let start = Instant::now();
                let days = load_service_days(od, &dates)?;
                Ok((days, start.elapsed()))
            })
        };
        let mut loading = groups.first().map(load);
        let mut writing = VecDeque::new();
        for (g, group) in groups.iter().enumerate() {
            let (days, loaded) = join(loading.take().expect("loading this group"))?;
            loading = groups.get(g + 1).map(load);
            let start = Instant::now();
            let tt = &group.tt;
            let loads: Vec<TripLoads> = days.iter().map(|_| TripLoads::new(tt)).collect();
            let rows: Vec<&[OdRow]> = days.iter().map(Vec::as_slice).collect();
            let (assigned, texts) = assign_days(tt, &group.complexes, &rows, &config, &loads);
            let dates = dates(group);
            let timings = Timings {
                loaded,
                assigned: start.elapsed(),
                dates: dates.len(),
            };
            eprintln!(
                "assigned timetable {} of {} in {:.1?}, for {}",
                g + 1,
                groups.len(),
                timings.assigned,
                dates
                    .iter()
                    .map(Date::to_string)
                    .collect::<Vec<_>>()
                    .join(", ")
            );
            let first = &jobs[group.jobs[0]];
            let path_texts = path_texts_out(&first.out, first.date);
            while writing.len() >= WRITERS {
                join(writing.pop_front().expect("WRITERS > 0"))?;
            }
            writing.push_back({
                let path_texts = path_texts.clone();
                let metadata = vec![
                    ("feed".to_string(), first.version.path.display().to_string()),
                    (
                        "dates".to_string(),
                        dates
                            .iter()
                            .map(Date::to_string)
                            .collect::<Vec<_>>()
                            .join(","),
                    ),
                    ("config".to_string(), config_text.clone()),
                ];
                scope.spawn(move || -> Result<()> {
                    let start = Instant::now();
                    write_path_texts(&path_texts, &texts, metadata, zstd_level)?;
                    eprintln!("wrote {} in {:.1?}", path_texts.display(), start.elapsed());
                    Ok(())
                })
            });
            for (((&i, rows), paths), loads) in
                group.jobs.iter().zip(&days).zip(assigned).zip(loads)
            {
                let job = &jobs[i];
                let metadata = vec![
                    ("feed".to_string(), job.version.path.display().to_string()),
                    ("date".to_string(), job.date.to_string()),
                    ("config".to_string(), config_text.clone()),
                    ("path_texts".to_string(), file_name(&path_texts)),
                ];
                let Unassigned {
                    no_stops,
                    unreachable,
                    no_departure,
                } = paths.unassigned;
                summaries[i] = Some(AssignSummary {
                    riders_in: report::riders(rows.iter()),
                    riders_assigned: report::assigned(&paths),
                    unassigned_no_stops: no_stops,
                    unassigned_unreachable: unreachable,
                    unassigned_no_departure: no_departure,
                    paths: paths.len(),
                    path_texts: path_texts.clone(),
                    report: report::assignment(rows, &paths, config.max_rides, &timings),
                });
                while writing.len() >= WRITERS {
                    join(writing.pop_front().expect("WRITERS > 0"))?;
                }
                let ids = &job_trip_ids[i];
                let trips = trips_out(&job.out, job.date);
                let trips_metadata = metadata.clone();
                let riders = path_riders_out(&job.out, job.date);
                let riders_metadata = metadata.clone();
                let waits = waits_out(&job.out, job.date);
                let waits_metadata = metadata.clone();
                let histogram = histogram_out(&job.out, job.date);
                let histogram_metadata = metadata.clone();
                writing.push_back(scope.spawn(move || -> Result<()> {
                    let start = Instant::now();
                    if hourly {
                        write_paths(&job.out, &paths, job.date, metadata, zstd_level)?;
                        eprintln!("wrote {} in {:.1?}", job.out.display(), start.elapsed());
                    }
                    let start = Instant::now();
                    write_path_riders(&riders, &paths, riders_metadata, zstd_level)?;
                    drop(paths);
                    eprintln!("wrote {} in {:.1?}", riders.display(), start.elapsed());
                    let start = Instant::now();
                    write_trips(&trips, tt, ids, &loads, trips_metadata, zstd_level)?;
                    eprintln!("wrote {} in {:.1?}", trips.display(), start.elapsed());
                    let start = Instant::now();
                    write_platform_waits(&waits, tt, &loads, waits_metadata, zstd_level)?;
                    eprintln!("wrote {} in {:.1?}", waits.display(), start.elapsed());
                    let start = Instant::now();
                    write_wait_histogram(&histogram, &loads, histogram_metadata, zstd_level)?;
                    eprintln!("wrote {} in {:.1?}", histogram.display(), start.elapsed());
                    Ok(())
                }));
            }
        }
        for handle in writing {
            join(handle)?;
        }
        Ok(())
    })?;
    Ok(summaries
        .into_iter()
        .map(|s| s.expect("every job is in a group"))
        .collect())
}

/// The path of a date's trips file, in the same directory as its paths file, `out`.
pub fn trips_out(out: &Path, date: Date) -> PathBuf {
    out.with_file_name(format!("trips-{date}.parquet"))
}

/// The path of a date's path riders file, in the same directory as its paths file, `out`.
pub fn path_riders_out(out: &Path, date: Date) -> PathBuf {
    out.with_file_name(format!("path-riders-{date}.parquet"))
}

/// The path of a date's platform waits file, in the same directory as its paths file, `out`.
pub fn waits_out(out: &Path, date: Date) -> PathBuf {
    out.with_file_name(format!("platform-waits-{date}.parquet"))
}

/// The path of a date's wait histogram file, in the same directory as its paths file, `out`.
pub fn histogram_out(out: &Path, date: Date) -> PathBuf {
    out.with_file_name(format!("wait-histogram-{date}.parquet"))
}

/// The path of a group's path texts file, in the same directory as its first date's paths file, `out`.
fn path_texts_out(out: &Path, date: Date) -> PathBuf {
    out.with_file_name(format!("path-texts-{date}.parquet"))
}

fn file_name(path: &Path) -> String {
    path.file_name()
        .map_or_else(String::new, |n| n.to_string_lossy().into_owned())
}

/// The number of files written at once.
/// Each date's paths, ~150 MB, stay in memory until written,
/// as do each group's path texts.
const WRITERS: usize = 4;

/// Joins a thread, passing on its panic.
fn join<T>(handle: std::thread::ScopedJoinHandle<'_, T>) -> T {
    handle
        .join()
        .unwrap_or_else(|panic| std::panic::resume_unwind(panic))
}

/// The stops at each station or stop in `ids`.
fn stops(tt: &Timetable, ids: &[String]) -> Result<Vec<u32>> {
    let mut stops = Vec::new();
    for id in ids {
        let at = tt.stops_at(id);
        anyhow::ensure!(!at.is_empty(), "no stop {id}");
        stops.extend(at);
    }
    Ok(stops)
}

fn secs(s: &str) -> Result<Secs> {
    parse_time(s).with_context(|| format!("expected HH:MM:SS, got {s:?}"))
}

#[pymethods]
impl Version {
    /// Loads the feed zip at `path`.
    #[staticmethod]
    #[pyo3(name = "open")]
    fn py_open(py: Python<'_>, path: PathBuf) -> Result<Self> {
        py.detach(|| Self::open(&path))
    }

    #[getter]
    fn path(&self) -> &Path {
        &self.path
    }

    /// The first date of its `calendar.txt`.
    #[getter]
    fn start(&self) -> Date {
        self.start
    }

    /// The last date of its `calendar.txt`.
    #[getter]
    fn end(&self) -> Date {
        self.end
    }
}

/// Every feed version zip file in `dir`, oldest first.
#[pyfunction(name = "load_versions")]
fn py_load_versions(py: Python<'_>, dir: PathBuf) -> Result<Vec<Version>> {
    py.detach(|| load_versions(&dir))
}

/// For each (month, weekday) in `[start, end]`, Monday to Friday,
/// or Monday to Sunday with `weekends`,
/// picks its representative date and the feed version to route it on,
/// and counts how many of the month's dates in the range fall on that weekday.
#[pyfunction(name = "pick_weekdays")]
#[pyo3(signature = (versions, start, end, weekends = false))]
fn py_pick_weekdays<'py>(
    versions: Vec<Bound<'py, Version>>,
    start: Date,
    end: Date,
    weekends: bool,
) -> Result<Vec<(Date, Bound<'py, Version>, usize)>> {
    let mut weekdays = vec![
        Weekday::Monday,
        Weekday::Tuesday,
        Weekday::Wednesday,
        Weekday::Thursday,
        Weekday::Friday,
    ];
    if weekends {
        weekdays.extend([Weekday::Saturday, Weekday::Sunday]);
    }
    let refs: Vec<&Version> = versions.iter().map(Bound::get).collect();
    let picks = pick_dates(&refs, start, end, &weekdays)?;
    Ok(picks
        .into_iter()
        .map(|p| (p.date, versions[p.version].clone(), p.days))
        .collect())
}

/// `assign_date`, releasing the GIL while it runs.
#[pyfunction(name = "assign_date")]
#[pyo3(signature = (
    version, date, od, stations, platforms, config, out, zstd_level, streets = None,
))]
#[allow(clippy::too_many_arguments)]
fn py_assign_date(
    py: Python<'_>,
    version: &Bound<'_, Version>,
    date: Date,
    od: PathBuf,
    stations: PathBuf,
    platforms: PathBuf,
    config: PathBuf,
    out: PathBuf,
    zstd_level: i32,
    streets: Option<(PathBuf, PathBuf)>,
) -> Result<AssignSummary> {
    let version = version.get();
    py.detach(|| {
        assign_date(
            version,
            date,
            &od,
            &stations,
            &platforms,
            &config,
            streets
                .as_ref()
                .map(|(osm, access)| Streets { osm, access }),
            &out,
            zstd_level,
        )
    })
}

/// `assign_dates` on `(version, date, out)` jobs, releasing the GIL while it runs.
#[pyfunction(name = "assign_dates")]
#[pyo3(signature = (
    jobs, od, stations, platforms, config, zstd_level, streets = None, hourly = true,
))]
#[allow(clippy::too_many_arguments)]
fn py_assign_dates(
    py: Python<'_>,
    jobs: Vec<(Bound<'_, Version>, Date, PathBuf)>,
    od: PathBuf,
    stations: PathBuf,
    platforms: PathBuf,
    config: PathBuf,
    zstd_level: i32,
    streets: Option<(PathBuf, PathBuf)>,
    hourly: bool,
) -> Result<Vec<AssignSummary>> {
    let jobs: Vec<Job> = jobs
        .iter()
        .map(|(version, date, out)| Job {
            version: version.get(),
            date: *date,
            out: out.clone(),
        })
        .collect();
    py.detach(|| {
        assign_dates(
            &jobs,
            &od,
            &stations,
            &platforms,
            &config,
            streets
                .as_ref()
                .map(|(osm, access)| Streets { osm, access }),
            zstd_level,
            hourly,
        )
    })
}

/// A summary of the feed zip at `feed`.
#[pyfunction]
fn feed_report(py: Python<'_>, feed: PathBuf) -> Result<String> {
    py.detach(|| Ok(report::feed(&Feed::open(&feed)?)))
}

/// A report of what was found while building `date`'s timetable from `feed`.
#[pyfunction]
fn timetable_report(py: Python<'_>, feed: PathBuf, date: Date) -> Result<String> {
    py.detach(|| {
        let feed = Feed::open(&feed)?;
        let tt = Timetable::build(&feed, date)?;
        let mut out = report::timetable(&tt);
        if !feed.pathways.is_empty() {
            let gate_penalty = (DEFAULT_FARE_GATE_PENALTY_MIN * 60.0) as Secs;
            let walks = pathways::walks(&feed, &tt, gate_penalty, pathways::MAX_WALK);
            out += &report::pathways(&walks.1);
        }
        Ok(out)
    })
}

/// The earliest-arrival journeys between two sets of stops, at most one for each number of rides.
#[pyfunction]
#[pyo3(signature = (feed, date, origins, destinations, depart, max_rides = raptor::DEFAULT_MAX_RIDES))]
fn route_report(
    py: Python<'_>,
    feed: PathBuf,
    date: Date,
    origins: Vec<String>,
    destinations: Vec<String>,
    depart: &str,
    max_rides: usize,
) -> Result<String> {
    let depart = secs(depart)?;
    py.detach(|| {
        let tt = Timetable::build(&Feed::open(&feed)?, date)?;
        let (from, to) = (stops(&tt, &origins)?, stops(&tt, &destinations)?);
        let router = Router::with_max_rides(&tt, max_rides);
        let (legs, journeys) = router.query(&from, depart).journeys(&to);
        Ok(report::journeys(&tt, &legs, &journeys))
    })
}

/// Every Pareto-optimal journey between two sets of stops departing in `[after, before)`.
#[pyfunction]
#[pyo3(signature = (feed, date, origins, destinations, after, before, max_rides = raptor::DEFAULT_MAX_RIDES))]
#[allow(clippy::too_many_arguments)]
fn profile_report(
    py: Python<'_>,
    feed: PathBuf,
    date: Date,
    origins: Vec<String>,
    destinations: Vec<String>,
    after: &str,
    before: &str,
    max_rides: usize,
) -> Result<String> {
    let (after, before) = (secs(after)?, secs(before)?);
    py.detach(|| {
        let tt = Timetable::build(&Feed::open(&feed)?, date)?;
        let (from, to) = (stops(&tt, &origins)?, stops(&tt, &destinations)?);
        let router = Router::with_max_rides(&tt, max_rides);
        let (legs, mut journeys) = router.profile(&from, after, before, &[&to]);
        journeys[0].sort_by_key(|j| (j.depart, j.rides()));
        Ok(report::journeys(&tt, &legs, &journeys[0]))
    })
}

/// The OD rows for `date`'s (year, month, day of week),
/// and how their station complexes map to stops in `date`'s timetable.
#[pyfunction]
fn od_report(
    py: Python<'_>,
    feed: PathBuf,
    date: Date,
    od: PathBuf,
    stations: PathBuf,
) -> Result<String> {
    py.detach(|| {
        let tt = Timetable::build(&Feed::open(&feed)?, date)?;
        let complexes = Complexes::load(&stations, &tt)?;
        let rows = load_service_day(&od, date)?;
        Ok(report::od(&complexes, &rows))
    })
}

#[pymodule]
#[pyo3(name = "_raptor")]
fn raptor_module(m: &Bound<'_, PyModule>) -> PyResult<()> {
    m.add_class::<Version>()?;
    m.add_class::<AssignSummary>()?;
    m.add_class::<PathRiders>()?;
    m.add_class::<DateCompared>()?;
    m.add("DEFAULT_MAX_RIDES", raptor::DEFAULT_MAX_RIDES)?;
    m.add_function(wrap_pyfunction!(py_load_versions, m)?)?;
    m.add_function(wrap_pyfunction!(py_pick_weekdays, m)?)?;
    m.add_function(wrap_pyfunction!(py_assign_date, m)?)?;
    m.add_function(wrap_pyfunction!(py_assign_dates, m)?)?;
    m.add_function(wrap_pyfunction!(py_compare_dates, m)?)?;
    m.add_function(wrap_pyfunction!(feed_report, m)?)?;
    m.add_function(wrap_pyfunction!(timetable_report, m)?)?;
    m.add_function(wrap_pyfunction!(route_report, m)?)?;
    m.add_function(wrap_pyfunction!(profile_report, m)?)?;
    m.add_function(wrap_pyfunction!(od_report, m)?)?;
    Ok(())
}
