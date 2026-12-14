# Impact evidence

Status: living record
Date: 2026-12-14
Related: `notes/paper-plan.md` (section 7), `notes/section-plan.md` (section 1, Impact)

The impact section asks for the new research questions the software enables, how it improves existing
ones, how it changes daily practice, and how widespread its use is inside and outside the intended
user group. This note holds the evidence for the last of those, and the citable artifacts for the
others.

Every row was read from a command on the date above.

## Citable artifacts that use WS4

| Artifact | Form | What it shows |
| --- | --- | --- |
| `UBC-FRESH/femic-tsa46-instance` | Public repository | A WS4 model instance for Great Bear Rainforest North |
| `UBC-FRESH/femic-tsa47-instance` | Public repository | A WS4 model instance for Great Bear Rainforest South |
| `UBC-FRESH/femic-tsa27-instance` | Public repository | A WS4 model instance for the Revelstoke TSA |
| `UBC-FRESH/femic-tsa48-instance` | Public repository | A WS4 model instance for the North Island TSA |
| `UBC-FRESH/femic-northisland-instance` | Public repository | A WS4 model instance for the North Island TSA area of interest |
| `UBC-FRESH/fresh-cbm` | Public repository | Carbon state tables and a lookup client used by WS4 |
| `UBC-FRESH/fresh-woodlots` | Public repository | A public planning portal built on WS4 |

The dependency was established with a code search for `ws4` in `pyproject.toml` files across the
organisation, which returned these seven public repositories and two private ones. The private ones
are not listed here, because this repository is public and they cannot be cited until they are.

## Spread of use

| Measure | Value | Source | Date |
| --- | --- | --- | --- |
| PyPI downloads, last month | 25 | `https://pypistats.org/api/packages/ws4/recent` | 2026-12-14 |
| PyPI downloads, last week | 1 | The same | 2026-12-14 |
| PyPI downloads, last day | 0 | The same | 2026-12-14 |
| GitHub stars | 1 | `gh api repos/UBC-FRESH/ws4` | 2026-12-14 |
| GitHub forks | 0 | The same | 2026-12-14 |
| Public repositories that depend on WS4 | 7 | The code search above | 2026-12-14 |
| Issues opened against WS4 | 933 | `gh api "search/issues?q=repo:UBC-FRESH/ws4+type:issue&per_page=1"` | 2026-12-12 |
| Issues authored by accounts other than the maintainer | 4 | The same search, across all pages | 2026-12-14 |

## What this means for the paper

- **Use inside the intended user group is real and citable**: seven public repositories depend on
  WS4, and five of them are model instances for named forest estates.
- **Use outside the lab is minimal**: 25 downloads in a month, one star, no forks, and four issues
  from accounts other than the maintainer. The paper must say that plainly rather than imply
  adoption.
- **The impact claim is therefore near-term significance, not realised external impact**: the
  software changes how the lab's own analyses are built, and it is released for others to use.
- The lab's research manuscripts that use WS4 are not public yet, so they cannot be cited. When one
  is published, it belongs in this table with its DOI.

## What is not evidence

- A private workflow that cannot be cited.
- A statement that someone "uses" WS4 without an artifact.
- The issue and pull-request counts, which measure the lab's own development process rather than
  adoption.
