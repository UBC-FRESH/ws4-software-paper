"""Unit tests for the E9d-hybrid decision scripts."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

EXPERIMENTS: Path = Path(__file__).resolve().parents[1] / "experiments" / "scripts"
if str(EXPERIMENTS) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS))

import _values  # noqa: E402
import compare_selected  # noqa: E402
import rank_portfolio  # noqa: E402
import run_plan_parallel  # noqa: E402
import verify_crn  # noqa: E402


def test_as_float_accepts_numbers_and_numeric_strings() -> None:
    """A numeric string and a number both read as a float."""
    assert _values.as_float(1) == 1.0
    assert _values.as_float("2.5") == 2.5


def test_as_float_rejects_a_boolean_and_a_word() -> None:
    """A boolean and a non-numeric string are refused."""
    with pytest.raises(TypeError, match="must be a number"):
        _values.as_float(True)
    with pytest.raises(TypeError, match="must be a number"):
        _values.as_float("many")


def test_as_int_accepts_an_integral_float() -> None:
    """An integral float reads as an integer; a fractional one does not."""
    assert _values.as_int(3.0) == 3
    with pytest.raises(TypeError, match="must be an integer"):
        _values.as_int(3.5)


def test_as_int_list_returns_an_empty_list_for_a_missing_value() -> None:
    """A missing fragment list reads as empty rather than raising."""
    assert _values.as_int_list(None) == []
    assert _values.as_int_list([1, "2"]) == [1, 2]


def test_lower_tail_cvar_averages_the_lowest_share() -> None:
    """The lower-tail CVaR is the mean of the lowest share of the sample."""
    values = [10.0, 20.0, 30.0, 40.0, 50.0]
    assert rank_portfolio.lower_tail_cvar(values, 0.2) == 10.0
    assert rank_portfolio.lower_tail_cvar(values, 0.4) == 15.0
    assert rank_portfolio.lower_tail_cvar([], 0.2) == 0.0


def test_ignition_signature_is_sorted_and_comparable() -> None:
    """The signature of two logs with the same ignitions is equal."""
    events = [
        {"event_type": "fire_ignition", "year": 1, "fragment_ids": [3, 2]},
        {"event_type": "fire_ignition", "year": 0, "fragment_ids": [1]},
        {"event_type": "fire", "year": 0, "fragment_ids": [1]},
    ]
    signature = verify_crn.ignition_signature(events)
    assert signature == [(0, (1,)), (1, (2, 3))]


def test_burned_severity_keys_on_year_and_fragment() -> None:
    """Every burned fragment-year carries its severity."""
    events = [
        {"event_type": "fire", "year": 2, "fragment_ids": [7], "severity_value": 0.5},
        {"event_type": "fire_ignition", "year": 2, "fragment_ids": [7]},
    ]
    assert verify_crn.burned_severity(events) == {(2, 7): 0.5}


def test_run_metrics_reads_the_three_outcomes(tmp_path: Path) -> None:
    """The held-out comparison reads harvest, biomass, and footprint."""
    (tmp_path / "process_evaluation_accounts.csv").write_text(
        "offset,account,value\n"
        "9,product.HarvestedVolume.managed.Total.CC,100.0\n"
        "9,state.biomass_t,200.0\n"
        "9,fire.burned_area_ha_footprint,300.0\n",
        encoding="utf-8",
    )
    metrics = compare_selected.run_metrics(tmp_path)
    assert metrics == {"harvest_m3": 100.0, "biomass_t": 200.0, "footprint_ha": 300.0}


def test_chunk_rows_keeps_plan_order_and_covers_every_row() -> None:
    """Round-robin chunks cover every row once and stay in plan order."""
    rows = [{"run_id": f"r{index}"} for index in range(7)]
    chunks = run_plan_parallel.chunk_rows(rows, 3)
    assert [len(chunk) for chunk in chunks] == [3, 2, 2]
    flattened = [row["run_id"] for chunk in chunks for row in chunk]
    assert sorted(flattened) == sorted(row["run_id"] for row in rows)
    assert chunks[0][0]["run_id"] == "r0"


def test_chunk_rows_drops_empty_chunks() -> None:
    """More workers than rows yields only the non-empty chunks."""
    rows = [{"run_id": "r0"}]
    assert len(run_plan_parallel.chunk_rows(rows, 4)) == 1
