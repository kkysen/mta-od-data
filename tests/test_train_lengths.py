from pathlib import Path

from mta_od_data.ridership.compute import load_train_lengths


def test_a_routes_length_is_the_average_of_its_trains(tmp_path: Path) -> None:
    path = tmp_path / "train_lengths.json5"
    path.write_text(
        """{
            "one": 500.5,
            "mixed": [{ feet: 600, trains: 3 }, { feet: 480, trains: 1 }],
        }"""
    )
    assert load_train_lengths(path) == {"one": 500.5, "mixed": 570.0}


def test_c_is_between_its_8_and_10_car_trains() -> None:
    assert 484 < load_train_lengths()["C"] < 602.1
