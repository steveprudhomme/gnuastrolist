# ECC-H — Reproducible measurements and budgets

[Version française](PERFORMANCES.md)

The benchmark compares four fixed offline workloads. A benchmark measures performance using a defined scenario.
No time threshold is imposed on pytest or CI, the automated change checks.
The budgets below trigger local analysis after a new measurement on a comparable machine.

## Protocol

Prerequisite: use the isolated ECC-D environment from the project root.

1. Set the source path with the first command.
2. Run the benchmark with the second command.

```powershell
$env:PYTHONPATH=(Resolve-Path src).Path
local/ecc-dev/Scripts/python.exe scripts/benchmark.py --repeat 3 --output local/benchmark-results.json
```

Expected result: the script publishes the measurement JSON at `local/benchmark-results.json`, provided destination checks pass.

The script creates a fresh process for each repetition.
Imports and report/inventory preparation are excluded from the timer.
The JSON destination is checked before any measurement: only under the project's `local/`, with an existing parent directory.
Symbolic links, junctions, and multiple hard links are rejected.
These link types can give a file or directory another path.
There is no implicit replacement: add `--overwrite` to replace an existing JSON file.
Final publication is atomic, making the completed file visible in one replacement.
Without that option, a file created by another process during measurement is preserved.
`measured_on` is the actual UTC launch timestamp, distinct from the astronomical scenario's fixed date.

Catalogue and satellite-element loading are included.
There is no implicit application warm-up, but the system disk cache may be warm: this is not a cold-disk measurement.
Sockets are blocked, preventing network connections, and IERS settings are temporary.
IERS supplies Earth-orientation data.
The context also enforces `iers_degraded_accuracy=warn`, including under Astropy 6.1, then restores all three settings after success or error.
`PYTHONHASHSEED=0` stabilises sets. Each process's warnings are preserved in JSON, without hiding them.

Three runs measure time with `perf_counter`, without memory instrumentation.
A fourth run separately measures peak allocations with `tracemalloc`.
Instrumentation records resource use. Its slower execution time is excluded from the median, the middle timing value.
Peak process RSS comes from `GetProcessMemoryInfo` on Windows or `getrusage` on POSIX.
RSS measures resident process memory; here it includes imports, preparation, and native allocations.
This peak is not additional memory relative to an empty process.
The traced Python peak does not cover all native allocations. The two measurements therefore have different meanings.

1. **Combined catalogues**: Messier, Caldwell, NGC, GCVS, Bayer, and Flamsteed; all magnitudes, deduplication, public visibility calculation, and enrichment.
   Magnitude measures brightness. The workload has 32,648 objects, 13 instants over two hours, an 85° altitude threshold, and 189 selected objects.
   The narrow field bounds seasonal-enrichment cost; a wide field can cost much more.
   This scenario does not cover comet or asteroid orbits.
2. **Satellites**: all 737 bundled element sets, 41 instants over 20 min at 30 s steps, a 0° threshold, and 130 selections.
   The age check is deliberately bypassed to exercise the numeric engine on the whole catalogue.
   This result does not recommend observing from outdated TLEs, the two-line orbital element records.
3. **Large reports**: 1,000 combined-catalogue records, with explicitly synthetic Alt/Az, weather, and Moon data.
   Alt/Az means altitude and azimuth: height above the horizon and horizontal direction.
   Actual TXT rendering and atomic PDF export include fonts: 486,859 TXT bytes and 437,123 PDF bytes in this measurement.
   No number in this scenario is an astronomical reference.
4. **Synthetic Seestar**: prior creation of 1,000 directories and 10,000 fake files named like stacked images.
   Measure the scanner and 1,000 status lookups; 1,000 names are recognised.
   No real FITS image, user archive, or source path supplied by argument is used.
   All files are created under `local/benchmark`, then removed by the temporary context.
   Existing Seestar tests separately verify that scanning performs no writes.

All scenarios use Greenwich on 17 November 2026 at 22:00 UTC.
Catalogues come from planning baseline `a814a49`; ECC-H does not change production code.
The script fingerprint and versions are in [the complete JSON evidence](PERFORMANCES_REFERENCE.json).
A fingerprint is a calculated identifier of file content.

## Measurements of 17 November 2026

Windows 11 (10.0.22631), Intel64 Family 6 Model 183 Stepping 1, Python 3.13.6, Astropy 7.2.0, NumPy 2.4.0, SGP4 2.25, ReportLab 4.4.7.
Measurements were sequential, without the two compatibility suites run later.
Other applications' load was not controlled. MiB means 1,048,576 bytes.

| Workload | Min–max time, s | Median, s | Untraced peak RSS, MiB | Traced Python peak, MiB |
| --- | ---: | ---: | ---: | ---: |
| Combined catalogues | 0.673–0.701 | 0.680 | 176.4 | 97.3 |
| Satellites | 1.871–1.902 | 1.875 | 157.0 | 81.5 |
| TXT + PDF, 1,000 records | 2.361–2.486 | 2.447 | 124.4 | 29.2 |
| Inventory, 10,000 files | 0.205–0.229 | 0.208 | 65.6 | 3.6 |

Peak RSS during the instrumented run is respectively 305.9 / 249.1 / 163.6 / 68.3 MiB.
Do not compare these values with the untraced RSS budgets below.
An IERS warning about polar motion outside coverage appears for catalogues and is retained in the evidence.
The benchmark is not astrometric validation of these dates; astrometry concerns position measurements.
See [independent references](SCIENCE_SATELLITE_REFERENCES.en.md).

## Budgets after measurement

| Identical workload | Median budget, s | Untraced RSS budget, MiB | Traced Python budget, MiB |
| --- | ---: | ---: | ---: |
| Combined catalogues | 3 | 256 | 128 |
| Satellites | 6 | 256 | 128 |
| Reports, 1,000 records | 8 | 192 | 64 |
| Seestar, 10,000 files | 1 | 128 | 16 |

Time budgets exceed three times measured maxima and are rounded to absorb computer and disk activity.
Memory uses readable steps above peaks, with at least about 30% RSS/Python margin and more for small workloads.
These are regression-prevention targets for this size and computer, not contractual ceilings or CI assertions.
Not all permitted CLI maxima are measured here, and growth is not extrapolated linearly.

To investigate a budget overrun:

1. Repeat the measurement three times with little other activity.
2. Check object counts.
3. Compare versions and warnings.
4. Profile the affected workload to locate resource use.

Do not automatically raise a budget to make a result pass.
JSON contains no personal path, computer name, or real Seestar archive.
Linux measurements and measurements on other hardware remain to be performed.

## Local ECC checks

ECC methods applied: `python-testing` and `verification-loop`.
The former covers independent parameterised cases, the horizon, public output, and restored IERS context.
The latter covers Ruff, tests, sources, difference review, and scope review.
The plan predates implementation in `a814a49`.
Skyfield is installed only in the worktree's `local/reference-venv`; no application dependency was added.
A venv is an isolated Python environment; a worktree is a separate local working copy.

First suite with the parent Python: **604 passed, 3 skipped, 27 warnings** (ERFA/IERS already present).
The independent test alone: **40 passed**, with a visible expired-leap-second-table alert.
Checks using environments supplied by the coordinator also passed:

| Environment | Complete suite | Visible warnings |
| --- | --- | --- |
| Python 3.13.6 / Astropy 8.0.2 / NumPy 2.5.5 / SGP4 2.27 | 604 passed, 3 skipped | 12 ERFA |
| Python 3.10.16 / Astropy 6.1.7 / NumPy 2.2.6 / SGP4 2.27 | 604 passed, 3 skipped | 87 IERS/ERFA |

The three skipped cases concern two Windows symbolic-link creations and one POSIX FIFO, a special communication file.
No new warning suppression was added.
Ruff, SVG XML parsing, whitespace checks, and two identical reconstructions of the fixture passed.
A fixture supplies fixed test data.
Ordinary tests do not need Skyfield in these environments. The coordinator's environments remained unchanged.
Neither distribution building nor a new application typing check was required for these test and measurement files.
No remote or observational validation is claimed. Shared progress files remain the coordinator's responsibility.

### Targeted corrections after review

The JSON evidence and measurements above remain those of the initial script, with `script_sha256` retained, before output protections.
Measurements were not relabelled as a new campaign.
The correction adds explicit IERS policy for Python 3.10, preflight validation, deliberate replacement, and atomic publication.
Both scripts share these protections through a standard-library helper independent of GNU Astrolist/Astropy.
The scientific fixture was recalculated with the local Skyfield venv.
Only script fingerprints changed; all 38 positions remain identical.
Targeted checks cover references and output, with Skyfield dependency simulated only for command tests.
No Skyfield calculation is simulated in the frozen fixture.
An actual catalogue worker run under Python 3.10 completes with 32,648 entries, 13 instants, and 189 selections.
Accuracy warnings remain visible.

After correction, only targeted `tests/test_scientific_references.py` tests passed in both environments supplied by the coordinator.
Each reported **56 passed, 3 skipped, 1 ERFA warning**.
The three skipped cases require Windows symbolic-link creation.
Hard links are genuinely tested; junctions are also covered through simulated metadata.
Tests check rejection before calculation, source aliases, interrupted atomic publication, concurrent destination creation, explicit replacement, and dynamic timestamps.
The IERS context is checked after success and error.
Complete suites were not rerun for this targeted correction.
