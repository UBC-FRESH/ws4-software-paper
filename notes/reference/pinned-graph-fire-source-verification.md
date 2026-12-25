# Pinned graph-fire source verification

Date: 2026-12-25 (follow-up to the 2026-12-24 editorial source inspection).
Task: P4.3 (#36), PR #52, author review #49. This evidence supports the wildfire and ecological
initialization descriptions in `paper/paper.tex`; no model files, inputs, schedules, outcomes,
figures or manuscript text were changed.

## Revisions and retrieval

Read the three files directly from [WS4 execution revision
0f870cc3](https://github.com/UBC-FRESH/ws4/tree/0f870cc3ae5dc1c2fb69caa0d592878611ce6ad9)
using the GitHub file-content API at that exact commit. Saved the returned UTF-8 contents to
repository-relative paths in a temporary source-only directory. The execution tree is recorded as
`5d46c16494e5a367e0ee4344d7c76417c15fd665` in the replacement experiment evidence.
Read the same three file blobs at the merged revision
`c6b10e1afac964c2fa824eb28a27d64cf2493699`; all three blob IDs were identical.
To reproduce, use a checkout of WS4 at the execution revision, or retrieve the files with
`git show REV:path` from a clone. The following command was executed on the retrieved files on
2026-12-25:

```bash
git hash-object ws4/ecosystem/dataset.py ws4/ecosystem/fire.py ws4/cli.py
```

Output (also exactly matches the GitHub blob IDs, in order):

```text
98fc74b9c532303355bd40804d72a769f686a589
147a433796f38a20ed6ebf2078a0e9cc8ce2bcb4
732ec2a682dbc6810d16ae02596f85712642a0ac
```

## Source inspection

The following source ranges were read from the hashed files. Reproduce by running the same
line-number inspection on those files (e.g., `nl -ba FILE | sed -n '260,275p'`).

| Source and lines | Observed behaviour |
| --- | --- |
| `ws4/ecosystem/dataset.py:260-275,681-692` | `_fragment_edges` receives detailed **block** topology rows. Skips rows linking a block to itself, then iterates over the Cartesian product of member fragments from the two distinct blocks. Each pair retains the supplied block-pair distance. Deduplicates unordered fragment pairs; creates no within-block edges. The same function is called during dataset preparation when topology is supplied. |
| `ws4/ecosystem/fire.py:336-368` | The fire process indexes each supplied edge in both directions; this is a modelled network of fragment connections, not a shared-boundary geometry test. |
| `ws4/ecosystem/dataset.py:104-132,134-190,460-474,543-550,619-659` | The source returns the fallback label PL if species curves are missing or their positive total is zero. PL and PLI are mapped to reference succession traits `pinubank` (a proxy, not calibrated lodgepole pine parameters). The default surface fuel is 0.0 t/ha and the value is assigned to each initial cohort. The default wood density and expansion are 0.5 and 1.5; the volume conversion multiplies by both (lines 245-257). |
| `ws4/cli.py:2988-3055,3105-3164` | `run-dataset` defaults include PL, initial fuel 0.0, biomass source auto, batch fire true, and no FWI scenario file. The supplied topology, initial fuel and species options reach `ProcessDataset.from_directory`. The behaviour implementation is constructed only with a supplied FWI scenario file; otherwise behaviour is None. Ignition rate and batch fire are passed to FireConfig. |
| `ws4/ecosystem/fire.py:269-283,385-416,443-499,777-849` | The defaults, positive-fuel eligibility, Poisson draws, uniform severity, capped mortality, finite spread-step limit, and edge-crossing expression are as reported in the article. Fuel is area-weighted at fragment level. Spread selects the behaviour path only if configured. With graph spread and no directional effect, probability is baseline times the clipped fuel/reference ratio times exponential distance decay. |
| `ws4/ecosystem/fire.py:711-775,1080-1099` | In annual batch mode, propagation uses the state passed to the batch before mortality application; ignitions starting in already-reached fragments are skipped. The area split combines mortality fractions as one minus the product of surviving fractions. Surviving and killed fractions sum to the original fraction; killed area is assigned age zero and zero live biomass, with a standing-dead pool based on the snag fraction. |

The connection construction depends on the chosen block partition and topology; it does not
establish actual geometrical fragment adjacency. Initial zero fuel is a model default, not an
inventory observation. The experiment does not calibrate fire, use FBP or evaluate raster fire
growth.

## Isolated executable source check

Executed 2026-12-25 with Python 3.12.16 after verifying the above blob hashes. The following
command reproduces the check from the pinned checkout. It extracts the existing functions from
the source and supplies a synthetic topology and a simple edge stand-in, avoiding dependencies
on inventory data or the full engine. It checks code behaviour and defaults only; it does not
repeat the stochastic experiments or independently validate their fire regime.

```bash
python - <<'PY'
from ast import AnnAssign, Attribute, Call, ClassDef, FunctionDef, Module, Name, parse
from collections import namedtuple
from math import exp
import math
from pathlib import Path
from types import SimpleNamespace
from typing import Mapping, Sequence

dataset = parse(Path("ws4/ecosystem/dataset.py").read_text())
fire = parse(Path("ws4/ecosystem/fire.py").read_text())
cli = parse(Path("ws4/cli.py").read_text())
graph = next(n for n in dataset.body if isinstance(n, FunctionDef) and n.name == "_fragment_edges")
Edge = namedtuple("FireEdge", "source target distance_m bearing_deg", defaults=[None])
# Duplicate reverse topology row and a block self-edge are deliberate.
rows = [(10, 20, 4.0, 100.0), (20, 10, 4.0, 100.0), (10, 10, 2.0, 0.0)]
namespace = dict(Path=Path, Mapping=Mapping, Sequence=Sequence, FireEdge=Edge,
                 load_patch_edges_detailed=lambda _: rows)
exec(compile(Module(body=[graph], type_ignores=[]), "<pinned graph>", "exec"), namespace)
construct_edges = namespace["_fragment_edges"]
edges = construct_edges(Path("unused.csv"), {10: (1, 2), 20: (3, 4), 30: (5,)})
actual = sorted((e.source, e.target, e.distance_m) for e in edges)
assert actual == [(1, 3, 100.0), (1, 4, 100.0), (2, 3, 100.0), (2, 4, 100.0)]
print("graph edges:", actual)
print("within-block edges: 0; isolated block edges: 0; duplicate reverse edges: 0")
process = next(n for n in dataset.body if isinstance(n, ClassDef) and n.name == "ProcessDataset")
from_dir = next(n for n in process.body if isinstance(n, FunctionDef) and n.name == "from_directory")
default = dict(zip((a.arg for a in from_dir.args.kwonlyargs), from_dir.args.kw_defaults))
run = next(n for n in cli.body if isinstance(n, FunctionDef) and n.name == "ecosystem_run_dataset")
cli_defaults = dict(zip((a.arg for a in run.args.args), run.args.defaults))
assert default["initial_fuel_t_ha"].value == 0.0
assert default["species"].value == "PL"
assert cli_defaults["initial_fuel"].args[0].value == 0.0
assert cli_defaults["species"].args[0].value == "PL"
assert cli_defaults["batch_fire"].args[0].value is True
assert cli_defaults["fwi_scenarios"].args[0].value is None
print("dataset and CLI initial fuel = 0.0 t/ha; fallback = PL")
print("CLI batch_fire = True; fwi_scenarios = None")
conf = next(n for n in fire.body if isinstance(n, ClassDef) and n.name == "FireConfig")
defaults = {n.target.id: n.value.value for n in conf.body if isinstance(n, AnnAssign) and isinstance(n.target, Name)}
assert defaults["ignition_rate_per_fragment_year"] == 0.01
assert defaults["base_spread_probability"] == 0.45
assert defaults["fuel_reference_t_ha"] == 20.0
assert defaults["distance_scale_m"] == 250.0
assert defaults["wind_strength"] == 0.0
assert defaults["severity_min"] == 0.2 and defaults["severity_max"] == 1.0
assert defaults["mortality_factor"] == 0.8 and defaults["max_spread_steps"] == 10_000
print("FireConfig: ignition 0.01, base spread 0.45, fuel reference 20.0, distance scale 250.0, wind 0.0, severity [0.2, 1.0], mortality 0.8, 10000 steps")
fire_process = next(n for n in fire.body if isinstance(n, ClassDef) and n.name == "FireProcess")
spread = next(n for n in fire_process.body if isinstance(n, FunctionDef) and n.name == "_spread_probability")
namespace = dict(math=math, FireEdge=Edge)
exec(compile(Module(body=[spread], type_ignores=[]), "<pinned spread>", "exec"), namespace)
fn = namespace["_spread_probability"]
p = SimpleNamespace(config=SimpleNamespace(**defaults))
edge = Edge(1, 3, 100.0)
assert fn(p, 0.0, edge) == 0.0
assert math.isclose(fn(p, 10.0, edge), 0.45 * 0.5 * exp(-100.0 / 250.0))
assert math.isclose(fn(p, 40.0, edge), 0.45 * exp(-100.0 / 250.0))
print("edge probabilities (0, 10, 40 t/ha at 100 m):", [round(fn(p, x, edge), 9) for x in (0.0, 10.0, 40.0)])
PY
```

Output (exit 0):

```text
graph edges: [(1, 3, 100.0), (1, 4, 100.0), (2, 3, 100.0), (2, 4, 100.0)]
within-block edges: 0; isolated block edges: 0; duplicate reverse edges: 0
dataset and CLI initial fuel = 0.0 t/ha; fallback = PL
CLI batch_fire = True; fwi_scenarios = None
FireConfig: ignition 0.01, base spread 0.45, fuel reference 20.0, distance scale 250.0, wind 0.0, severity [0.2, 1.0], mortality 0.8, 10000 steps
edge probabilities (0, 10, 40 t/ha at 100 m): [0.0, 0.15082201, 0.301644021]
```

## Connection to executed experiment

The frozen `experiments/configs/block_eligibility_replacement_protocol.yaml` (blob
`bc37ebc699bfb27b5bf7cdf4739df981ee16687c`) specifies the default graph configuration,
batch fire, pinned topology files and annual process order. The archived commands use
`experiments/scripts/run_plan_parallel.py`, which invokes `experiments/scripts/run_matrix.py`
(lines 113-130; blob `e5500e507d2c4637aaaabaef87c7f15ca595b414`). This supplies the dataset,
schedule, years, topology and seed to `ws4 ecosystem run-dataset`, appending flags only from
the matrix's `extra` field.

Checked examples from the recorded run matrices (first data row in each; retrieved 2026-12-25):

| Record (under experiments/) | Seed | Topology | Extra flags | Status |
| --- | ---: | --- | --- | --- |
| `run_matrix_replacement_screen_tsa23_recorded.csv` | 301 | `subset_1000/topology.csv` | None | ok |
| `run_matrix_replacement_screen_tsa29_recorded.csv` | 601 | `tsa29_subset_1000/topology.csv` | None | ok |
| `run_matrix_replacement_holdout_tsa23_open_recorded.csv` | 801 | `subset_1000/topology.csv` | None | ok |

The protocol and full experiment evidence remain in
[`block-eligibility-corrected-evidence.md`](block-eligibility-corrected-evidence.md).
The source checks above verify the interpretation of the configuration, without making a
calibration claim or introducing new results.
