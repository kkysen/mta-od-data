"""Write a routing run's path files by hand for tests, as `raptor` writes them."""

from pathlib import Path

from mta_od_data.analyze.common import connection


def write_paths(path: Path, rows: list[tuple[int, int, int, int, float, int]]) -> None:
    """Write a path Parquet of `(hour, origin, destination, path_id, riders, seconds)`
    rows.
    All of each row's seconds are waiting time."""
    values = ", ".join(str(row) for row in rows)
    connection().execute(
        f"""
        COPY (
            SELECT h::UTINYINT AS hour, o::UINTEGER AS origin,
                d::UINTEGER AS destination, p::UINTEGER AS path_id,
                r::DECIMAL(9, 4) AS riders, s::UINTEGER AS wait_s,
                0::UINTEGER AS in_vehicle_s, 0::UINTEGER AS walk_s
            FROM (VALUES {values}) t(h, o, d, p, r, s)
        ) TO '{path}' (FORMAT parquet, COMPRESSION zstd)
        """
    )


def write_riders(path: Path, rows: list[tuple[int, int, int, int, float]]) -> None:
    """Write a path riders Parquet of
    `(next_day, origin, destination, path_id, riders)` rows."""
    values = ", ".join(str(row) for row in rows)
    connection().execute(
        f"""
        COPY (
            SELECT n::UTINYINT AS next_day, o::UINTEGER AS origin,
                d::UINTEGER AS destination, p::UINTEGER AS path_id,
                r::DECIMAL(9, 4) AS riders
            FROM (VALUES {values}) t(n, o, d, p, r)
        ) TO '{path}' (FORMAT parquet, COMPRESSION zstd)
        """
    )


def write_texts(path: Path, texts: list[str]) -> None:
    """Write a path texts Parquet.
    Each path's `path_id` is its index in `texts`."""
    values = ", ".join(str(row) for row in enumerate(texts))
    connection().execute(
        f"""
        COPY (
            SELECT i::UINTEGER AS path_id, t AS path
            FROM (VALUES {values}) t(i, t) ORDER BY i
        ) TO '{path}' (FORMAT parquet, COMPRESSION zstd)
        """
    )
