"""Unit tests for the milestone experiment scripts."""

from __future__ import annotations

import csv
import hashlib
import json
import sys
from pathlib import Path

import pytest

EXPERIMENTS: Path = Path(__file__).resolve().parents[1] / "experiments" / "scripts"
if str(EXPERIMENTS) not in sys.path:
    sys.path.insert(0, str(EXPERIMENTS))

import build_subset  # noqa: E402
import build_targets  # noqa: E402
import filter_schedule  # noqa: E402
import run_matrix  # noqa: E402
import summarize_results  # noqa: E402
import verify_milestone  # noqa: E402


def write_topology(path: Path, edges: list[tuple[int, int, float]]) -> None:
    """Write a topology edge list.

    Parameters
    ----------
    path : Path
        The file to write.
    edges : list of tuple of (int, int, float)
        The edges to write.

    Returns
    -------
    None
        The topology file is written.
    """
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(["src_block", "dst_block", "distance_m"])
        for source, target, distance in edges:
            writer.writerow([source, target, distance])


def write_rows(path: Path, header: list[str], rows: list[list[object]]) -> None:
    """Write a CSV with a header and rows.

    Parameters
    ----------
    path : Path
        The file to write.
    header : list of str
        The column names.
    rows : list of list of object
        The rows to write.

    Returns
    -------
    None
        The CSV is written.
    """
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


def build_run(out: Path) -> None:
    """Write a minimal process run directory.

    Parameters
    ----------
    out : Path
        The directory to write.

    Returns
    -------
    None
        The run directory holds one evaluation, one event log, and one values table.
    """
    out.mkdir(parents=True)
    evaluation = {
        "final_offset": 9,
        "accounts": {
            "state.biomass_t": 100.0,
            "state.fuel_t": 10.0,
            "state.snag_t": 1.0,
            "bridge.volume_m3": 200.0,
            "fire.burned_area_ha_event_sum_total": 40.0,
            "fire.burned_area_ha_cumulative_annual_total": 20.0,
            "fire.burned_area_ha_partial_total": 12.0,
            "fire.burned_area_ha_footprint": 20.0,
            "fire.count_total": 3,
            "harvest.area_ha_total": 5.0,
            "harvest.count_total": 1,
            "regeneration.count_total": 2,
            "salvage.count_total": 0,
            "salvage.volume_m3_total": 0.0,
            "mortality.volume_m3_total": 4.0,
            "product.HarvestedVolume.managed.Total.CC": 30.0,
        },
    }
    (out / "process_evaluation.json").write_text(json.dumps(evaluation), encoding="utf-8")
    events = {
        "event_digest": "abc123def4567890",
        "events": [
            {"event_type": "fire", "year": 1, "fragment_ids": [1], "area_ha": 20.0},
            {"event_type": "fire", "year": 1, "fragment_ids": [1], "area_ha": 20.0},
            {"event_type": "harvest", "year": 2, "block_ids": [7]},
        ],
    }
    (out / "process_events.json").write_text(json.dumps(events), encoding="utf-8")
    write_rows(
        out / "process_evaluation_values.csv",
        ["offset", "account", "value"],
        [[0, "state.biomass_t", "120.0"], [1, "fire.burned_area_ha", "40.0"]],
    )


def test_read_edges_is_symmetric(tmp_path: Path) -> None:
    """Every edge appears in the adjacency of both endpoints."""
    topology = tmp_path / "topology.csv"
    write_topology(topology, [(1, 2, 10.0), (2, 3, 20.0)])
    assert build_subset.read_edges(topology) == {1: [2], 2: [1, 3], 3: [2]}


def test_read_edges_skips_a_line_without_a_distance(tmp_path: Path) -> None:
    """A malformed line is ignored rather than raising."""
    topology = tmp_path / "topology.csv"
    topology.write_text("src_block,dst_block,distance_m\n1,2\n", encoding="utf-8")
    assert build_subset.read_edges(topology) == {}


def test_choose_seed_takes_the_smallest_block_with_four_neighbours() -> None:
    """The seed is the smallest identifier that is connected enough."""
    adjacency = {5: [1, 2, 3, 4], 2: [1, 3, 4, 5], 1: [2, 3]}
    assert build_subset.choose_seed(adjacency) == 2


def test_choose_seed_raises_when_no_block_has_four_neighbours() -> None:
    """A disconnected estate has no seed."""
    with pytest.raises(ValueError, match="four neighbours"):
        build_subset.choose_seed({1: [2], 2: [1]})


def test_neighbourhood_is_breadth_first_and_respects_the_cap() -> None:
    """The neighbourhood grows by distance and stops at the requested size."""
    adjacency = {1: [2, 3], 2: [1, 4], 3: [1, 5], 4: [2], 5: [3]}
    assert build_subset.neighbourhood(adjacency, 1, 3) == [1, 2, 3]
    assert build_subset.neighbourhood(adjacency, 1, 5) == [1, 2, 3, 4, 5]


def test_filter_rows_keeps_one_treatment_in_file_order(tmp_path: Path) -> None:
    """Only the requested treatment survives, and the order is preserved."""
    source = tmp_path / "schedule.csv"
    source.write_text("block_id,treatment,offset\n5,CC,3\n7,FT,1\n6,CC,0\n", encoding="utf-8")
    rows = filter_schedule.filter_rows(source, "CC")
    assert [row["block_id"] for row in rows] == ["5", "6"]


def test_write_schedule_uses_the_pinned_header_and_lf(tmp_path: Path) -> None:
    """The written schedule has the header the pinned engine requires."""
    target = tmp_path / "out.csv"
    filter_schedule.write_schedule(target, [{"block_id": "5", "treatment": "CC", "offset": "3"}])
    assert target.read_bytes() == b"block_id,treatment,offset\n5,CC,3\n"


def test_standing_by_offset_reads_one_account(tmp_path: Path) -> None:
    """Only the named account is returned."""
    replay = tmp_path / "replay"
    replay.mkdir()
    write_rows(
        replay / "account_values.csv",
        ["offset", "account", "value"],
        [
            [0, "feature.Yield.managed.Total", "100.0"],
            [1, "feature.Yield.managed.Total", "130.0"],
            [0, "feature.Area.managed", "10.0"],
        ],
    )
    values = build_targets.standing_by_offset(replay, "feature.Yield.managed.Total")
    assert values == {0: 100.0, 1: 130.0}


def test_decadal_reference_is_the_first_period_increase() -> None:
    """The reference is the standing increase over the first period, rounded."""
    values = {0: 916233.0545664545, 9: 1005690.3025112564}
    assert build_targets.decadal_reference(values, 10) == 89457.0


def test_target_rows_scale_the_reference_and_keep_the_band() -> None:
    """A scaled arm keeps the band around its own target."""
    rows = build_targets.target_rows(89457.0, 0.8, 0.05, 30, 10, "S3 low harvest")
    assert [row["period"] for row in rows] == [1, 2, 3]
    assert rows[0]["minimum"] == 67987.3
    assert rows[0]["maximum"] == 75143.9
    assert rows[2]["year"] == 30


def test_write_targets_emits_one_entry_per_period(tmp_path: Path) -> None:
    """The targets file carries one entry per period."""
    rows = build_targets.target_rows(1000.0, 1.0, 0.05, 20, 10, "S1 timber")
    target = tmp_path / "targets.yaml"
    build_targets.write_targets(target, rows)
    text = target.read_text(encoding="utf-8")
    assert text.startswith('targets:\n- account: "product.HarvestedVolume.managed.Total.CC"')
    assert text.count("account:") == 2


def test_digest_is_empty_for_a_missing_file(tmp_path: Path) -> None:
    """A missing file digests to the empty string."""
    assert run_matrix.digest(tmp_path / "absent.json") == ""


def test_digest_matches_sha256(tmp_path: Path) -> None:
    """An existing file digests to its SHA-256."""
    target = tmp_path / "file.json"
    target.write_bytes(b"{}")
    assert run_matrix.digest(target) == hashlib.sha256(b"{}").hexdigest()


def test_write_record_uses_lf_and_the_given_columns(tmp_path: Path) -> None:
    """The record is written with LF endings and only the given columns."""
    record = tmp_path / "record.csv"
    run_matrix.write_record(record, ["run_id", "status"], [{"run_id": "a", "status": "ok"}])
    assert record.read_bytes() == b"run_id,status\na,ok\n"


def test_run_one_skips_an_existing_evaluation(tmp_path: Path) -> None:
    """A completed run is recorded without being executed again."""
    out = tmp_path / "proc"
    out.mkdir()
    (out / "process_evaluation.json").write_text("{}", encoding="utf-8")
    row = {
        "output": "proc",
        "dataset": "d",
        "schedule": "s",
        "topology": "t",
        "years": "10",
        "seed": "301",
    }
    record = run_matrix.run_one(tmp_path / "ws4", tmp_path, row, 5.0)
    assert record["status"] == "skipped-existing"
    assert record["digest"] == hashlib.sha256(b"{}").hexdigest()


def test_run_one_refuses_a_partial_directory(tmp_path: Path) -> None:
    """A directory without an evaluation is not overwritten."""
    (tmp_path / "proc").mkdir()
    row = {
        "output": "proc",
        "dataset": "d",
        "schedule": "s",
        "topology": "t",
        "years": "10",
        "seed": "301",
    }
    record = run_matrix.run_one(tmp_path / "ws4", tmp_path, row, 5.0)
    assert record["status"] == "blocked-partial"


FIRE_EVENTS: list[dict[str, object]] = [
    {"event_type": "fire", "year": 1, "fragment_ids": [1], "area_ha": 10.0},
    {"event_type": "fire", "year": 1, "fragment_ids": [1], "area_ha": 10.0},
    {"event_type": "fire", "year": 2, "fragment_ids": [2], "area_ha": 5.0},
]


def test_burned_by_offset_counts_a_fragment_once_per_offset() -> None:
    """Two events on one fragment in one offset burn its area once."""
    by_offset = summarize_results.burned_by_offset(FIRE_EVENTS, {1: 10.0, 2: 5.0})
    assert by_offset == {1: 10.0, 2: 5.0}


def test_summarise_run_reports_the_engine_measures_and_the_independent_count(
    tmp_path: Path,
) -> None:
    """The summary carries the engine's measures and checks them against the event log."""
    build_run(tmp_path / "proc")
    row = {
        "run_id": "r",
        "lane": "fire",
        "arm": "s1",
        "seed": "301",
        "years": "10",
        "output": "proc",
        "status": "ok",
        "elapsed": "1.5",
    }
    result = summarize_results.summarise_run(tmp_path, row, {1: 20.0})
    assert result["engine_event_sum_ha"] == 40.0
    assert result["engine_cumulative_annual_ha"] == 20.0
    assert result["engine_partial_ha"] == 12.0
    assert result["engine_footprint_ha"] == 20.0
    assert result["independent_annual_unique_ha"] == 20.0
    assert result["engine_matches_independent"] is True
    assert result["harvest_volume_m3"] == 30.0
    assert result["mortality_volume_m3"] == 4.0
    assert result["harvest_blocks"] == 1


def test_trajectories_fills_offsets_without_fire(tmp_path: Path) -> None:
    """The derived series reports zero for an offset with no fire."""
    build_run(tmp_path / "proc")
    row = {"lane": "fire", "arm": "s1", "seed": "301", "years": "3", "output": "proc"}
    rows = summarize_results.trajectories(tmp_path, row, {1: 20.0})
    derived = [item for item in rows if item["account"] == summarize_results.DERIVED_BURNED]
    assert [item["offset"] for item in derived] == ["0", "1", "2"]
    assert [item["value"] for item in derived] == ["0.000000", "20.000000", "0.000000"]


def test_schedule_header_reads_the_first_line(tmp_path: Path) -> None:
    """The header is read even when the schedule has no rows."""
    path = tmp_path / "s.csv"
    path.write_text("block_id,treatment,offset\n", encoding="utf-8")
    assert verify_milestone.schedule_header(path) == ("block_id", "treatment", "offset")


def test_schedule_header_is_empty_for_an_empty_file(tmp_path: Path) -> None:
    """An empty file has no header."""
    path = tmp_path / "s.csv"
    path.write_text("", encoding="utf-8")
    assert verify_milestone.schedule_header(path) == ()


def test_independent_fragment_edges_deduplicates_undirected_pairs() -> None:
    """A block edge listed twice still produces one fragment pair."""
    topology = [(1, 2), (2, 1)]
    block_fragments = {1: [10, 11], 2: [20]}
    assert verify_milestone.independent_fragment_edges(topology, block_fragments) == 2


def test_independent_fragment_edges_skips_a_self_edge() -> None:
    """An edge from a block to itself produces no fragment pair."""
    assert verify_milestone.independent_fragment_edges([(1, 1)], {1: [10]}) == 0


def test_topology_edges_reads_pairs(tmp_path: Path) -> None:
    """The edge list is read as block pairs."""
    path = tmp_path / "t.csv"
    path.write_text("src_block,dst_block,distance_m\n1,2,5.0\n2,3,6.0\n", encoding="utf-8")
    assert verify_milestone.topology_edges(path) == [(1, 2), (2, 3)]


def test_process_values_keys_by_account_and_offset(tmp_path: Path) -> None:
    """Process accounts are keyed by account and offset."""
    out = tmp_path / "run"
    out.mkdir()
    write_rows(
        out / "process_evaluation_values.csv",
        ["offset", "account", "value"],
        [[0, "bridge.volume_m3", "10.5"]],
    )
    assert verify_milestone.process_values(out) == {("bridge.volume_m3", 0): 10.5}


def test_conventional_harvest_sums_inside_the_horizon(tmp_path: Path) -> None:
    """A product value at the horizon boundary is excluded."""
    path = tmp_path / "product_values.csv"
    write_rows(
        path,
        ["offset", "account", "value"],
        [
            [0, "product.HarvestedVolume.managed.Total.CC", "5.0"],
            [10, "product.HarvestedVolume.managed.Total.CC", "7.0"],
        ],
    )
    account = "product.HarvestedVolume.managed.Total.CC"
    assert verify_milestone.conventional_harvest(path, account, 10) == 5.0


def test_cell_marks_a_missing_value() -> None:
    """A missing value is marked rather than printed as zero."""
    assert verify_milestone.cell(None) == "not run"
    assert verify_milestone.cell(1234.0) == "1,234"


def test_read_run_metadata_reads_the_counts_a_run_reports(tmp_path: Path) -> None:
    """The fragment, cohort, block, and edge counts come from the run metadata."""
    (tmp_path / "process_dataset.json").write_text(
        json.dumps({"fragments": 1797, "cohorts": 3778, "blocks": 1000, "edges": 12121}),
        encoding="utf-8",
    )
    metadata = verify_milestone.read_run_metadata(tmp_path)
    assert metadata == {"fragments": 1797, "cohorts": 3778, "blocks": 1000, "edges": 12121}


def test_metadata_matches_dataset_compares_the_fragment_count() -> None:
    """A metadata fragment count that disagrees with the dataset fails the comparison."""
    metadata = {"fragments": 1797, "cohorts": 3778, "blocks": 1000, "edges": 12121}
    assert verify_milestone.metadata_matches_dataset(metadata, 1797, 1000, 12121)
    assert not verify_milestone.metadata_matches_dataset(metadata, 3778, 1000, 12121)
    assert not verify_milestone.metadata_matches_dataset(metadata, 1797, 999, 12121)
