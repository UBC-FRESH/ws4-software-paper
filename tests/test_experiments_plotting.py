"""Unit tests for the trajectory plotting script."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

pytest.importorskip("matplotlib")

EXPERIMENTS: Path = Path(__file__).resolve().parents[1] / "experiments" / "scripts"
if str(EXPERIMENTS) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS))

import plot_trajectories  # noqa: E402

SERIES: dict[tuple[str, str], dict[int, dict[str, float]]] = {
    ("s1", "state.biomass_t"): {0: {"301": 10.0}, 1: {"301": 4.0, "302": 6.0}},
    ("s1", "derived.distinct_burned_area_ha"): {0: {"301": 10.0}, 1: {"301": 4.0, "302": 6.0}},
}


def test_read_series_keys_by_arm_account_offset_and_seed(tmp_path: Path) -> None:
    """The series keeps one value per arm, account, offset and seed."""
    path = tmp_path / "trajectories.csv"
    path.write_text(
        "arm,seed,offset,account,value\n"
        "s1,301,0,state.biomass_t,10.0\n"
        "s1,302,0,state.biomass_t,20.0\n",
        encoding="utf-8",
    )
    series = plot_trajectories.read_series(path)
    assert series[("s1", "state.biomass_t")][0] == {"301": 10.0, "302": 20.0}


def test_statistics_for_fills_a_seed_that_reported_no_value() -> None:
    """A derived series counts a silent seed as zero."""
    offsets, means, lows, highs = plot_trajectories.statistics_for(
        SERIES, "s1", "derived.distinct_burned_area_ha", True
    )
    assert offsets == [0, 1]
    assert means == [5.0, 5.0]
    assert lows == [0.0, 4.0]
    assert highs == [10.0, 6.0]


def test_statistics_for_without_fill_uses_reported_values_only() -> None:
    """An engine account averages only the values it reported."""
    _, means, lows, highs = plot_trajectories.statistics_for(SERIES, "s1", "state.biomass_t", False)
    assert means == [10.0, 5.0]
    assert lows == [10.0, 4.0]
    assert highs == [10.0, 6.0]
