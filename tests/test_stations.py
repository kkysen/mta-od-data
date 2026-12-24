"""`Complex` and `Station` are compared by identity,
which holds only because loading interns them.
"""

from pathlib import Path

import pytest

from mta_od_data import DATA
from mta_od_data.analyze.common import (
    Complex,
    MissingComplex,
    MissingComplexError,
    Station,
    complexes_of,
)
from mta_od_data.analyze.deinterlining import resolve_pairs

COMPLEXES = DATA / "complexes.csv"
STATIONS = DATA / "stations.csv"


def test_loading_twice_yields_the_same_objects(tmp_path: Path) -> None:
    """A run loads each file once, but nothing enforces that.
    If a second load returned objects that are equal but distinct,
    every `==` and dict lookup on them would be silently wrong.

    The second load reads a copy of the file,
    because loading is cached by (path, text),
    so the same path would return the first load itself.
    That is a different property, which the caching tests already cover.
    """
    copy = tmp_path / "complexes.csv"
    copy.write_text(COMPLEXES.read_text())
    complexes_by_id = Complex.load_all(COMPLEXES)
    again = Complex.load_all(copy)
    # Compare only the complexes: the gaps in the ids hold a `MissingComplex`,
    # which is built on each load and isn't a complex.
    assert all(
        a is b
        for a, b in zip(complexes_of(complexes_by_id), complexes_of(again), strict=True)
    )

    stations = Station.load_all(STATIONS, complexes_by_id)
    # Resolve against the *other* load's complexes,
    # since a `Station` is interned by its fields, and its complex is one of them.
    stations_again = Station.load_all(STATIONS, again)
    assert all(a is b for a, b in zip(stations, stations_again, strict=True))


def test_a_file_is_read_once_until_its_text_changes(tmp_path: Path) -> None:
    """Test both cache keys.
    A complex file is cached by its path and text,
    since a gap in it holds the path to name in an error.
    A station file is cached by its text and the complexes it resolves against."""
    complexes_path = tmp_path / "complexes.csv"
    complexes_path.write_text(COMPLEXES.read_text())
    stations_path = tmp_path / "stations.csv"
    stations_path.write_text(STATIONS.read_text())

    complexes_by_id = Complex.load_all(complexes_path)
    assert Complex.load_all(complexes_path) is complexes_by_id
    stations = Station.load_all(stations_path, complexes_by_id)
    assert Station.load_all(stations_path, complexes_by_id) is stations

    complexes_path.write_text(
        COMPLEXES.read_text().replace("Astoria-Ditmars Blvd", "Ditmars")
    )
    rewritten = Complex.load_all(complexes_path)
    assert rewritten is not complexes_by_id
    # The stations are loaded again too,
    # since the complexes are half of their cache key.
    assert Station.load_all(stations_path, rewritten) is not stations


def test_a_different_file_is_a_different_station(tmp_path: Path) -> None:
    """Interning is by value, not by id.
    Ids are unique only within one station file,
    so a run on another station file must not be given
    the rows of whichever file happened to be read first."""
    edited = tmp_path / "complexes.csv"
    edited.write_text(COMPLEXES.read_text().replace("Astoria-Ditmars Blvd", "Ditmars"))
    complexes_by_id = Complex.load_all(COMPLEXES)
    others = Complex.load_all(edited)
    changed = [
        (mine, theirs)
        for mine, theirs in zip(
            complexes_of(complexes_by_id), complexes_of(others), strict=True
        )
        if mine is not theirs
    ]
    assert [mine.name for mine, _ in changed] == ["Astoria-Ditmars Blvd"]
    assert [theirs.name for _, theirs in changed] == ["Ditmars"]


def test_an_id_no_complex_has_says_so_when_read() -> None:
    """`ComplexesById` can be a tuple of `Complex`
    because a `MissingComplex` fills each gap in the ids,
    so no code checks for one.
    Reading a field of one has to report that the complex file is out of date."""
    complexes_by_id = Complex.load_all(COMPLEXES)
    holes = [c for c in complexes_by_id if isinstance(c, MissingComplex)]
    assert holes, "the real complex file has gaps in its ids"
    with pytest.raises(MissingComplexError, match="refetch station reference data"):
        holes[0].display()


def test_an_id_past_the_last_one_is_named(tmp_path: Path) -> None:
    """This is the one case that indexing can't report itself,
    so `resolve_pairs` catches the `IndexError` and says which id it was."""
    complexes_by_id = Complex.load_all(COMPLEXES)
    past_end = len(complexes_by_id) + 1
    with pytest.raises(MissingComplexError, match=f"complex {past_end} not found"):
        resolve_pairs([(1, past_end, 100.0)], complexes_by_id, COMPLEXES)
