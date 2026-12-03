# Validation

[Version française](VALIDATION.md)

This journal retains historical results and intermediate states in full.
They describe the stage recorded, not proof that the same checks passed again today.
CI means continuous integration: automated checks run on GitHub.
A wheel is a Python installation archive; an sdist is a source archive.
IERS tables describe Earth orientation. ERFA supplies astronomical calculation routines.
Synthetic tests use constructed examples, not real observations.

## DOC-PUB — DITA publication without LaTeX, 3 December 2026

Plan recorded before code: `ba4f2ba`. The 18 topics in each language feed all four formats.
Notices retain scientific limits, rights, and the font licence.
The previous LaTeX chapters contained no independent editorial content to transfer.
The manual's LaTeX engine and files are removed; the previous command name remains a forwarding entry point.
Astronomical reports and calculations remain unchanged. No real Seestar storage is used.

### Application and publication tests

Python 3.11.9 and 3.13.6: 909 tests passed, 12 skipped, and 15 warnings per environment.
Coverage: 90.51%; global and critical floors pass.
After the final HTML styles, all 45 targeted tests pass in each environment, with one skipped.
Ruff, typing of the two configured modules, links, and the targeted secret check pass.

### Generated documents and readers

All 42 XML files pass the official DITA 1.3 Base RELAX NG grammars.
PDF2/FOP produces 82 French pages and 78 English pages.
Pages, accents, bookmarks, internal links, and 26 distinct illustrations per language are checked.
Local links are checked in all 19 HTML pages for each language.
The sampled paths work offline, with keyboard navigation and a 390-pixel screen width.
GNU Info opens Top, a menu entry, and a cross-reference in each language.
The four man pages open with man-db without warnings.
Results, files, and hashes are in the [versioned report](publication/validation.json).

Beginner trials, complete accessibility audits, and formal ISO review remain open.
External supplementary links are not followed during the offline HTML trial.
No push, PR, GitHub setting change, or external scientific validation is performed.


## DOC-R to DOC-V — Local evidence, 3 December 2026

Plans recorded before implementation: `03dee68`, `9229cdd`, `23dfec3`,
`17bf431`, `52e91dd`, `0d24203`, and `61c32ac`.
The migration inventory tracks the 59 original documents.
The progressive README retains its previous reference in the user guide.
The documentation mandate includes the progressive presentation rule.

### Application and generator tests

Python 3.11.9 and 3.13.6: 886 tests passed, 11 skipped, and 15 warnings each.
Coverage is 90.51%; global and critical floors pass.
After the contents layout correction, all 23 targeted LaTeX tests pass in both environments.
Ruff, gradual typing of the two configured modules, and the targeted secret check pass.

### Documentation checks

Language pairs, local links, anchors, and reconstruction checks pass.
All 38 XML files pass the official DITA 1.3 Base RELAX NG grammar.
The four rebuilt man pages render without warnings with UTF-8 groff.
The XeLaTeX PDFs have 113 French pages and 109 English pages.
Every page has a checked rendering; no text extends outside the pages.
Final logs report no overflow or missing character.
Evidence is in `docs/dita/validation.json` and `docs/latex/validation.json`.

Beginner trials, full accessibility audits, and formal ISO review remain open.
Local checks prove neither GitHub publication nor external scientific validation.
No access to real Seestar storage; no change to astronomical calculations.


## DOC-M — Bilingual catalogue and delivery review, 3 December 2026

This work revises eleven French documents and adds their eleven complete English translations.
It covers CHANGELOG, asteroids, comets, updates, cache, versioning, releases, reproducibility, quality, validation, and the lock file guide.
Histories remain complete. Version headings and their dates retain their original order.
Commands and identifiers retain their spelling. English explanations do not promise an English interface.

Targeted local check: twenty-two documents, paired links, 64 local links, and 21 original code blocks checked.
Headings and technical identifiers were also compared.
Policy, version, and fragment checking passes. Ruff and diff whitespace checking pass.
The global repository check still reports links to DITA guides and new manual folders.
Those files belong to other documentation work packages. This record does not declare the whole repository validated.

The review targets short sentences and separates release actions.
Historical technical lists retain their details; formulas and commands remain exact, even when long.
This check compares texts. It does not rerun historical astronomical results or application tests.
No beginner trial, rendered accessibility audit, STE certification, or formal ISO review is claimed.
Those checks remain to be recorded separately. This work modifies no code, dependency lock file, or real Seestar storage.

## SATPOS satellite coordinates — local validation

Plan committed before code: `4b1e6e9`.
Synthetic geometry tests check that azimuth and altitude come from the same accepted sample.
They reject a maximum outside the azimuth field and apply solar and ceiling filters before selection.
Azimuths differ between instants to detect confusion with the initial position.
No new orbital model is added.

Five new cases test public screen/TXT/PDF outputs and formatting.
They cover two decimals, zero distinct from absence, partially or entirely missing coordinates, local time with seconds, and mixed selection with a fixed object.
TXT matches screen output, and PDF contains the same coordinates.
Existing geometry and ceiling checks are extended.

Windows, Python 3.11.9 and 3.13.6: **800 tests passed, eight skipped, and 15 warnings** each.
Combined coverage: **90.51%**, meeting global and critical floors.
Ruff, progressive typing on the two configured modules, links, and targeted secret search pass.
Archives checked and wheel installed offline.
The synthetic PDF and explanatory diagram were visually inspected: readable labels and coordinates, without overlap.

This validation is local, without access to real Seestar archives.
No new astronomical dataset, observational validation, or actual release preparation for this work.
After these local checks, the owner authorizes GitHub publication.
The five remote checks will be verified on the PR commit before claiming success.
Publication does not constitute a merge into main.

## SemVer versioning — local validation

Local plan recorded before code: `b508c05`.
The 46 new tests cover the three categories, their priority, compatibility breaks, invalid versions/dates, fragments, public commands, and simulated PR consistency.
Simulated PRs use synthetic Git repositories.
Tests also cover links, concurrent changes, errors, and interruptions during replacement and restoration.
Backups remain present if restoration fails.

Windows, Python 3.11.9 and 3.13.6: **795 tests passed, eight skipped, and 15 warnings** each; combined coverage **90.49%**.
The versioning tool reaches **93.99% of lines and 87.04% of branches**.
Global and critical-path floors pass in both cases.
Ruff, progressive typing on the two configured modules, local links, and targeted secret search pass.
Wheel and source archive checked.
The wheel was installed offline in the checking environment; version and catalogues verified outside the sources.
The script extracted from the source archive validates policy and prepares a preview without installing the application.
The tutorial's explanatory diagram was visually inspected.

An initial full run under restricted access met Windows permission refusals on temporary folders.
Results above come from two complete runs with necessary local access and separate coverage files.
No failed result is presented as successful.

Tests use synthetic copies only.
No access to real Seestar storage, no actual version preparation in the current project, no tag or publication.
The version remains 0.11.0; preview proposes 0.12.0.
Added CI checks are tested locally; remote execution remains for a future authorized publication.

Publication then integration authorized: PR #15 passes five Linux/Windows and distribution checks on `e25c041`.
The owner then requests merging into main.
After verification of PR #14's five checks on `ae13c05`, it is merged by `cc6c670`.
PR #15 is retargeted to main and updated with this base.
Its checks must be reverified on the new commit before merging.
This journal does not presume their result.

## ALTMAX altitude ceiling — local validation

Local plan recorded before code: `3d84a0b`.
The new option was tested before implementation, then 33 regressions pass.
They cover inclusive bounds, extreme/point intervals, invalid types/values, prechecks without side effects, and `--fov-v`/old-centre compatibility.
They also cover the service and screen/TXT/PDF.
New test geometries are explicitly synthetic.

Windows, isolated Python 3.11.9 and 3.13.6 environments: **749 tests passed, eight skipped, 15 warnings** per environment.
Combined coverage **90.38%**, meeting separate line/branch floors.
Two additional warnings come from comet readings in new synthetic cases; no alert is hidden.
Ruff, progressive typing, and links pass.
Wheel/sdist checked, including the new diagram and regressions.
The tutorial diagram and wheel PDF were visually inspected.
The wheel installed outside the sources shows 20°–80° and produces TXT/PDF with objects.
The partial-inclusion note appears on the PDF's first page.
After this presentation adjustment, 38 targeted tests pass under each Python version.
No source file from Seestar storage is used.

The validation above is local.
The owner then authorizes GitHub publication.
Linux/GitHub results must be verified on the PR's latest commit before any remote-validation report.
The ceiling applies to accepted samples, not the entire path or an exposure's duration.
Existing crossing dates concern the lower boundary; they do not provide a complete window under the ceiling.
No hardware control or mechanical telescope validation is added.

## ECC-D through ECC-I summary — before ALTMAX

Isolated Windows Python 3.11.9 and 3.13.6: **716 tests passed, eight skipped, 13 warnings** each.
Combined coverage **90.34%**, separate thresholds met.
Four audits without known advisories; Ruff, progressive typing, links, archives/installations, and six diagrams checked.
A PDF with objects and synthetic Seestar statuses was inspected.
Cache simulation verified without creating a lock.

The five GitHub checks for `a3804fe` pass on Windows/Linux 3.11/3.13 and delivery.
Plans published before code: `a814a49`, then `1f2745c` for Python 3.11 minimum.
PR #12 is retargeted to main after ECC-B #10 and ECC-C #11.
The #10 → #11 → #12 merge cycle is then explicitly authorized.
The following sections retain the technical journal and intermediate measurements.
They do not replace this recorded current state.

## ECC-C — Parameters and budgets before processing

Plan committed and published before new tests and code: `d9545c5`, with remote hash verified.
ECC-C starts from the still-open ECC-B branch, PR #10, without implicit merge.
ECC methods: `python-testing`, `python-patterns`, `security-review`, `verification-loop`.
The diagram was inspected with ECC plugin Chrome DevTools in an isolated context closed after use.

Windows/Python 3.13.6: **564 tests passed, three skipped, 27 warnings**, including **108 new passing tests**.
Skipped cases and IERS/ERFA warnings remain those documented for ECC-B; no warning was hidden.
Initial regressions proved that NaN altitude and magnitude reached updating before validation.
The fix also checks tiny/extreme steps, exact 2,000/20,000 budgets and overruns, windows, and clock changes.
It covers configuration types/priorities and empty fixed-object, small-body, satellite, and Moon APIs.

For invalid settings, tests prohibit updates, weather, and calculation calls.
They verify preservation of IERS settings, existing reports, and synthetic Seestar archives, without creating a cache.
Ruff, links/structure/versions, SVG XML, and whitespace-clean diffs pass.
Wheel/sdist built without downloading and contents checked.
Wheel installed without dependencies in `.wheel-check`, a separate environment without system packages; `pip check` passes.

Outside the sources, the installed version rejects five invalid commands requesting forced updates.
It uses no real network, creates no cache, changes no IERS setting, and preserves witness-file hashes.
A valid command produces TXT/PDF, and all ten combined catalogues work offline.
The tutorial diagram and demonstration PDF page were rendered and inspected.
No real USB storage was read or modified.

Precheck limits and the distinction from scientific data validity are in the [parameter guide](PARAMETRES.en.md).
Further coverage and typing remain for ECC-E.
Remote checks of the PR's latest commit must be verified before any merge, after ECC-B integration.

Fix `3eb2da9` is published in [PR #11](https://github.com/steveprudhomme/gnuastrolist/pull/11), based on the ECC-B branch.
Five checks passed on Windows/Linux Python 3.10/3.13 and for distributions/trials installed outside the sources.
See the [verified run](https://github.com/steveprudhomme/gnuastrolist/actions/runs/44139484042).
These results do not replace base/latest-commit verification once ECC-B is integrated into `main`.

## ECC-B — Weather responses and aligned dew data

Plan committed and published before new tests and code: `af9a639`, with remote hash verified.
ECC methods used: `python-testing`, with initially failing regressions, `python-patterns`, `security-review`, and `verification-loop`.
They were adapted to checks available in the project.

Windows/Python 3.13.6: **456 tests passed, three skipped, 27 warnings**, including **71 new passing tests**.
The three skipped cases remain locally unauthorized symbolic links and the POSIX FIFO.
Warnings are previously documented IERS/ERFA types.
One extra IERS warning comes from the new weather integration test running calculations outside table coverage.
No astronomical warning was hidden to obtain these results.

Regressions cover nulls, booleans, strings, non-finite numbers, domains, units, inconsistent series, dates/timelines/duplicates, and UTC offsets.
They also cover ambiguous/nonexistent civil times, size limits, invalid/duplicate-key JSON, transport failures, and propagation of unexpected errors.
Dew tests check staggered missing values and absence of a complete triplet.
Rendering tests verify a genuine Messier designation in the produced list despite simulated weather failure.
They also verify shared values/warnings in terminal, TXT, and PDF.
All responses are synthetic; global fixtures keep the real network blocked.

Ruff, links/structure/versions, diagram XML, and whitespace-clean diffs pass.
Wheel/sdist built without downloading; contents checked with the project checker redirected in memory to `local/ecc-b-dist/`.
Wheel installed without dependencies or network in `.wheel-check`, a separate environment without system packages; `pip check` passes.

The installation, run outside the sources, produced partial and unavailable reports with simulated HTTP transport and real socket connections forbidden.
The partial PDF's two pages, unavailable PDF's page, and SVG diagram were rendered and visually inspected.
Offline mode and all ten combined catalogues were also exercised.
PDF reading uses development tools already present, without adding a dependency to the installed application.

No real weather provider or USB storage was queried during these tests.
Acceptance limits and fallback periods are in the [weather guide](METEO.en.md).
These checks prove neither current service availability nor field forecast accuracy.
Additional coverage and typing remain for ECC-E.

Fix `3a17ac2` is published in [PR #10](https://github.com/steveprudhomme/gnuastrolist/pull/10).
Five remote checks passed: Windows/Linux Python 3.10/3.13, distributions, and trials installed outside the sources.
See the [verified run](https://github.com/steveprudhomme/gnuastrolist/actions/runs/44062418859).
Before any merge, verify checks on the latest PR commit.
Success on an earlier commit does not replace this verification.

## ECC-A — Protected inputs and atomic exports

The detailed plan was committed and published before new tests and code: `8276bb4`, remote hash verified.
ECC methods `python-testing`, `python-patterns`, `security-review`, and `verification-loop` guided regressions, shared file checks, and final local review.

Windows/Python 3.13.6: **385 tests passed, three skipped, 26 warnings**.
The 35 new passing tests cover seven inputs × two outputs, equivalent paths, hard links, simulated junctions, and refusal before side effects.
They also cover Seestar protection despite `--overwrite`, explicit replacement, TXT/PDF writing/publication failures, and concurrent creation before/during publication.
Skipped cases are two locally unauthorized symbolic-link creations and the POSIX-only FIFO test.
IERS/ERFA warnings concern already documented models/dates, without new suppression.

Ruff, repository checks, whitespace-clean diffs, and diagram XML pass.
Wheel and sdist built without downloading, then checked with the existing checker redirected in memory to `local/ecc-a-dist/`.
Wheel reinstalled without dependencies or network in `.wheel-check`, a separate environment without system packages; `pip check` passes there.
This does not repair the main development environment, the subject of future ECC-D work.

Outside the sources, this installation produces TXT/PDF for three objects.
It refuses implicit replacement, accepts `--overwrite`, protects the configuration file, and runs all ten selections together offline.
The synthetic Seestar acquisition hash remains identical.
The tutorial diagram and two demonstration PDF pages were rendered and visually inspected.
No real USB storage was traversed or modified.

Atomicity applies per file, not to the TXT/PDF pair.
Hardware-failure, abrupt-stop, and malicious-path-change limits are explicit in the [export guide](EXPORTS.en.md).
Further coverage and static typing remain for ECC-E; success is not claimed here.
Fix `f37c3c0` and its documents are published in [PR #9](https://github.com/steveprudhomme/gnuastrolist/pull/9).
For commit `97b7671`, five remote checks passed: Windows/Linux Python 3.10 and 3.13, then distributions/trials installed outside the sources.
See the [verified run](https://github.com/steveprudhomme/gnuastrolist/actions/runs/44057483487).
Before any merge, also verify checks on the latest PR commit.
Success on an earlier commit does not replace this verification.

## GitHub publication — GP epoch compatibility

PR #7's first CI detected three Python 3.10 failures for nine-digit fractions; Python 3.13 and package checks passed.
The calendar is now validated without the fraction in a temporary copy.
Astropy still receives the complete original string.
Tests also cover fractions with 1, 3, 5, and 6 digits.
No source orbital value is modified.
The fix plan was committed before code.

After fix `9cc0d57`, **350 local tests pass, one is skipped**, with 26 documented IERS/ERFA warnings.
Five checks passed for [PR #7](https://github.com/steveprudhomme/gnuastrolist/pull/7).
They cover Windows/Linux Python 3.10/3.13 tests, then distribution building and checking.
See the [GitHub run](https://github.com/steveprudhomme/gnuastrolist/actions/runs/44045350000).
The owner explicitly requested this publication and merge into main.
Local work remains the default for other work packages.

## Artificial satellites, SATCAT, and UN register

Windows/Python 3.13.6 validation: **338 tests passed, one skipped**, with 26 IERS/ERFA warnings already linked to dates in other catalogues.
The 38 satellite-update tests also pass with CSV responses rebuilt only from versioned values.
No private `local/` folder is needed to run them in CI.

Vallado cases shipped with SGP4 check TEME vectors and propagation.
Tests check topocentric range, GP/OMM formats, time/frame conventions, extended NORAD numbers, SGP4 errors, and simultaneous field/illumination/solar-altitude criteria.
They do not provide observational validation of every real object.

The bundled selection is checked: 737 GP, 1,873 SATCAT, consistent NORAD/COSPAR joins, and preserved PAY/R/B/DEB types.
Epochs too far away, reentries, and unselected types are explicitly excluded.
UNOOSA tests are synthetic and cover sources, dates, contradictions, distinct pieces, and unknown status.
Terminal/TXT/PDF reports are checked with a synthetic Seestar inventory, without modifying source files.

Shared updating is tested for HTTP compression, size limits, GP/SATCAT intervals, 3xx/4xx blocking, pause after failure, corrupt cache, and fallback.
It also tests atomic publication and protections before writing.
A global guard in `tests/conftest.py` blocks real connections at socket level.
It therefore also covers HTTP clients that do not use `urlopen`.

Ruff, links, and structure pass.
Wheel and sdist contain the engine, data, notices, tests, and illustration.
SGP4 2.25 was installed from a local wheel in the isolated environment without changing existing dependencies.
Outside the repository, the installed version ran a satellite TXT/PDF report and all ten selections with `--offline --update-catalogs force`.
Dependency checking passes; no offline cache is created.
The two example PDF pages and SVG diagram were rendered and inspected.

Public CelesTrak responses were retrieved into `local/`; their hashes are documented.
No real UNOOSA extract was downloaded or redistributed: the index refused automated access.
No real Seestar storage access or GitHub publication was needed.

## MPC/CBAT comets and startup updates

Windows, Python 3.13.6 / Astropy 7.2 / ReportLab 4.4: **202 tests passed, one skipped**, 26 warnings.
Warnings concern predictive IERS tables and historical-date conversions deliberately present in comet elements.
The skipped test requires Windows symbolic-link creation.
The 55 startup update/option tests also pass after reviewing corrupt-generation reporting.

Conics are checked through Barker's equation, an analytical hyperbola, equivalence with the elliptical engine, and continuity around e=1.
Four independent JPL Horizons positions for 67P and C/2023 A3 are frozen with parameters and hashes: differences below 10″.
MPC/JPL photometry is not forced to agree when source parameters differ.

CBAT tests are synthetic.
They check date/time zone, attribution, band, future observations, duplicates, fragments, and separation from forecasts.
No real CBAT measurement was retrieved: public pages failed through TLS/gateway errors.
The public MPC file was retrieved locally and its hash is documented in COMET_SOURCE.md.

The eight evolving catalogues are covered by the update registry using a simulated network.
Cases include never/if-stale/force modes, per-catalogue/provider ages, configuration/option precedence, invalid intervals, failures, and size limits.
They also include truncated/corrupt generations, integrity, atomic publication, fallback, provenance dates, and memory-cache isolation.
Real generators are exercised on synthetic sources; Seestar protections reject the cache before writing.
`--offline --update-catalogs force` is tested on all eight catalogues without a connection.

An extra trial rebuilds the comet cache with the previously retrieved MPC copy, without a network.
It then produces a three-comet report and rereads it offline.
The two PDF pages and two tutorial SVG diagrams were rendered and visually checked.
Ruff, links/versions, and wheel/sdist contents pass.
Trials do not prove future availability of each network service.
Real Seestar storage and GitHub received no modification from this work.

The final wheel was installed in a separate environment using Astropy 8 and ReportLab 4.5, then run outside the source folder.
It selected eight catalogues with forced updating overridden by offline mode, then produced a three-comet report with TXT/PDF exports.
No cache was created offline.
PDF extraction confirms total magnitude and update status.

## Asteroid work package

Local Windows/Python 3.13.6 validation: **125 tests passed, one skipped**.
The 15 warnings include predictive IERS tables outside coverage and a deliberately old date in the boundary test.
The skipped test concerns Windows symbolic-link creation, unavailable in this environment.

New tests check 1,000 orbits, rejected schemas/elements, duplicates, a synthetic circular orbit, high eccentricity, H-G magnitude, missing H, assumed G, and expiry.
They also check simultaneous filters, mixed selection, immutable local imports, deterministic generation, terminal/TXT/PDF reports, and Seestar identity on a synthetic copy.
No real Seestar storage is consulted.

Six independent JPL Horizons positions for Ceres, Vesta, and Eros are frozen with parameters and hashes.
The maximum angular difference is 13.12″ with Astropy 7.2; magnitude difference stays below 0.001.
See the [protocol](ASTEROIDS.en.md).
These cases do not guarantee every orbit's accuracy.

Ruff and links/version checks pass.
Local build without downloading uses `python -m build --no-isolation`.
Wheel/sdist contents checked, including orbits, notice, fixture, and illustration.
The two example PDF pages and SVG illustration were rendered and visually checked.
Local CI configuration gains an installed-catalogue trial.
Its remote execution and all publication remain deferred.

The wheel, installed in a separate environment, also ran an asteroid/Messier selection and TXT/PDF exports outside the source folder.
It used Astropy 8 and ReportLab 4.5.
Project sources do not participate in this trial.

## Bayer and Flamsteed work package

Local validation: **102 tests passed, one skipped**, thirteen IERS warnings.
Tests check 1,537 Bayer and 2,737 Flamsteed records, their union of 3,321 HYG keys, reference names/coordinates, shared components, and filters.
The generator is tested with synthetic data for reproducibility, missing values, ambiguous names, and incorrect hashes.

Terminal/TXT/PDF reports are tested in Bayer-only, Flamsteed-only, and combined modes with a synthetic Seestar archive.
Recognition accepts explicit letter variants and preserves their indices.
A shared designation does not become certain acquisition of all components.
Both PDF fonts must contain all 24 Greek letters and superscript digits; extraction must retain `α Lyr`.

Ruff, structure, and distribution contents pass.
The wheel installed outside the source folder produced a Bayer/Flamsteed report and PDF using bundled fonts, without depending on Matplotlib.
Real Seestar storage was not consulted during this work; earlier read-only tests remain included.
HYG was downloaded into `local/`; generators/checks then used local copies.
No publication or remote CI for this work.

## Finalizing PR #6

The first CI passed on Linux and for distributions.
Windows Seestar tests revealed that pytest temporary files were on C: while the software was on D:.
Source-volume protection correctly rejected exports to C:, which did not match the tests' intended synthetic scenario.
CI now uses `--basetemp=.pytest_cache/ci-tmp` on the software volume.
Application protection remains unchanged.

An extra Windows test explicitly checks that exports onto a separate source volume remain refused.
A local copy, however, permits a report outside its own folder.
The tutorial begins with an illustrated guide accessible from age 10, separate from the technical journal.
New CI is required on the commit containing these fixes before the authorized merge.
Local finalization checks pass: 90 tests passed, one symbolic-link test skipped for lack of Windows permission, ten IERS warnings.
Ruff and structure checks pass.

On a fresh GitHub copy, the `.pytest_cache` parent does not yet exist.
CI preparation explicitly creates it before using `--basetemp`; pytest then creates its test folder.
This step touches only the working copy, never Seestar archives.
The earlier local test used an existing cache.
A new local trial starts with a newly created dedicated parent.
Its longer path also revealed a line break in extracted PDF text.
The test normalizes whitespace before looking for labels.
Exact terminal/TXT comparison remains unchanged.

## Read-only Seestar S50 work package

Local results: **89 tests passed, one skipped**, ten IERS warnings.
The skipped test needs symbolic-link creation, unauthorized in the current Windows environment.
An independent test simulates Windows junction attributes and checks that traversal does not occur.

Seestar tests use synthetic acquisitions: stacked files, raw files, empty files, thumbnails, unrecognized patterns, aliases, and distinct components.
They check read errors, incomplete statuses, terminal/TXT/PDF outputs, and unchanged source archives.
One test prohibits every file opening and scanner write operation.
Export protections cover relative paths, hard links, and temporary PDF creation.

Ruff and structure/distribution checks pass.
The wheel installed outside the source folder ran the option on a synthetic local archive without downloading.
The checker requires `seestar.py` in packages and the illustration in the source archive.
Remote CI for this work was not run.

An authorized manual trial consulted the real MyWorks folder without opening images or writing to its volume.
Personal TXT/PDF reports remain in `local/`, ignored by Git.
PDF statuses were also checked through text extraction.
These checks are neither a hardware audit of the storage nor scientific validation of images.

## Multiple-selection work package

Local results: **75 tests passed**, eight IERS warnings; Ruff and structure/distribution checks pass.
Tests cover repeated names/options, the `messier_objects` alias, order-independent priority, M31/NGC224, C1/NGC188, distinct components, and missing designations.
They also check priority before filtering, the default GCVS limit, explicit limits, `--all-magnitudes`, and mixed terminal/TXT/PDF outputs.

Wheel and source archive include `selection.py`; the multi-catalogue diagram is required in the source archive.
An installation from the wheel without downloading ran the Messier/Caldwell/NGC command outside the source folder.
This check command, using UTC, latitude 45°, and V=5 threshold, returns 10 entries.
Remote CI for this work was not run; no push occurs.

## NGC work package

The local generator requires the hash of the documented OpenNGC copy.
Tests check 8,098 unique identifiers, 4,592 missing magnitudes, NGC224, NGC1976, NGC61A/B components, magnitude filtering, and numeric order.
They also check exclusions, reproducibility, and rejection of duplicates or altered sources.
Integration tests check offline non-empty and empty TXT/PDF reports.
Distribution checking requires the catalogue, notice, and NGC diagram in the source archive.
Earlier Caldwell CI results do not provide remote validation for the new NGC work.

Local NGC results: 65 tests passed, five IERS warnings; Ruff and links/structure/distribution checks pass.
Build without isolation or downloading uses existing tools.
The wheel installed outside the sources loads 8,098 entries and runs the NGC command offline.
The tutorial records a complete trial without a V filter: 1,975 entries selected for the Laval example.
No new remote CI result is claimed for this work.

## Fix after the first CI

Python 3.10 on Windows/Linux revealed that the Caldwell sorting test depended on IERS configuration left by other tests.
The test now sets parameters in temporary contexts that restore them on exit.
Accuracy warnings remain visible.
Previous CI results must not be described as all passing; a new run is required.
After the fix on Windows/Python 3.13.6, the isolated test, 61 local tests, Ruff, and structure checking passed.

Run from an environment installed with `pip install -e ".[dev]"`:

```text
python -m pytest
python -m ruff check .
python scripts/check_repository.py
python -m build
python scripts/check_distribution.py
```

Tests cover catalogues, filters, field boundaries, civil times, lunar conventions, simulated weather aggregations, the interface, and TXT/PDF exports.
Caldwell tests check C1–C109, reference identifications, missing magnitudes, sorting, provenance, and actual outputs.

Ordinary tests use public catalogues and synthetic cases, without weather requests or IERS updates.
IERS warnings for dates outside bundled-table coverage are distinct from test failures.
They signal potentially degraded astronomical accuracy.

CI defined in `.github/workflows/quality.yml` checks Windows/Linux, Python 3.10/3.13, and builds archives on Linux.
Its remote result cannot be confirmed before GitHub execution.
Archive verification confirms contents and installation.
It does not replace astrometric and photometric comparison against independent references.

## Local verification of the Caldwell work package

Windows, Python 3.13.6: **61 tests passed**; Ruff and structure checking pass.
The test environment uses Astropy 7.2.0 and ReportLab 4.4.7.
Four IERS warnings occur for cases outside predictive coverage.
Pinned OpenNGC sources rebuild the distributed gzip exactly.
Wheel and sdist include three catalogues, the Caldwell notice, and GPL.
They exclude old example reports present at the repository root.

A fresh environment installed the wheel with Astropy 8.0.2 and ReportLab 4.5.1.
The offline Caldwell command worked outside the source folder.
The Laval example finds 35 objects; the first three rows are C28, C13, and C16.
Redirected Windows output is also tested as UTF-8.

Linux and Python 3.10 results await GitHub CI execution.
Dependency locking, SBOM, and auditing old licence notices remain explicit delivery tasks in ROADMAP.md.

## Exclusively local finalization

After planning commit `f737e4d`, 61 tests and Ruff, structure, and distribution checks passed again.
The build uses `--no-isolation` with setuptools 84.2.1 retrieved from local cache, without downloading.
Source archive checking also requires the tutorial's two SVG images.
GitHub operations are deferred under the user's instruction.

Local review confirmed separation of plan (`f737e4d`), feature (`8015cc8`), and framework/documentation (`f308106`), then a clean working tree.
The 31 missing V magnitudes, IERS warnings, and unrun remote CI remain explicit limits.
The weather archive is not implemented.

## ECC-D — Isolated environments and delivery

Plan `a814a49` was published before code.
Windows Python 3.13.6: 566 tests passed, three skipped, 12 ERFA warnings.
Under Python 3.10.16, the initial 564-test suite passes: three skipped, 87 IERS/ERFA warnings.
The two new delivery contracts also pass.
Ruff, structure, hashed lock files, and dependency checking pass.
Wheel and sdist contain data, notices, and four lock files.
The wheel installed in a separate environment runs all ten selections together and produces TXT/PDF outside the sources.
The local inventory records 12 runtime components and hashes of both archives.
See the [reproducible procedure](LIVRAISON_REPRODUCTIBLE.en.md).
These Windows trials do not replace remote Linux checks.

## ECC-G — Service and context

After integration onto ECC-D/E: 600 tests passed, three skipped, and 12 ERFA warnings under Python 3.13.6.
Tests check IERS restoration after success/error, nesting, successive calls, injectable service, and report consistency.
Ruff and links pass; ECC-G diagram inspected.
The work package copy also ran its 597 base tests under Python 3.10.16.

## ECC-H — Independent comparison of transformations

The dedicated copy obtained 604 passing tests and three skipped under Python 3.10 and 3.13.
The 40 new cases check references, integrity, and public output near the horizon.
Skyfield calculations do not replace observations; the SGP4 propagator remains shared.
Measured conditions/budgets are in the [performance guide](PERFORMANCES.en.md).
Provenance is in the [satellite reference notice](SCIENCE_SATELLITE_REFERENCES.en.md).

## ECC-I — Documentation, privacy, and metadata

After ECC-D/E/G/H/I: 643 tests passed, three skipped, 12 ERFA warnings under Python 3.13.6.
Combined coverage 90.45%, separate thresholds checked.
SPDX notices cover 19 original files previously lacking notices; author verified in Git.
The simulated weather request announces the actual version.
The targeted detector finds no recognized secret format in 558 historical text blobs.
This does not certify absence of secrets or personal data.
Old reports remain on the computer and in history, without contents republished in documents.
GitHub settings were read, never changed.
Ruff, links, and ECC-I diagram checked.
The Python 3.10 audit remains separate and failing.

## ECC-F — Cache integration and protection

After all modules were integrated: **691 tests passed, five skipped** under Python 3.13.6 and 3.10.16.
Warnings: 12 under 3.13.6 and 87 under 3.10.16.
Combined coverage 90.32% under 3.13, with separate line/branch thresholds met.
The 48 new tests pass; two are skipped depending on link/fork capabilities.
Independent review led to three corrected regressions: missing GP response, concurrent inventory, and validation before lock creation.
Ruff, typing of two modules, links, wheel/sdist, and six diagrams checked.
Retention targets only recognized generations in an explicit local cache.
No real Seestar archive was traversed.
See the [cache guide](CACHE.en.md).

## Intermediate summary before Python 3.11 — PR #12

After review fixes: **714 tests passed, eight skipped** in isolated Windows Python 3.13.6 and 3.10.16 copies.
Warnings remain visible: 13/88 depending on Astropy and tables.
Combined coverage 90.33%; separate line/branch floors verified; Ruff, progressive typing, and links pass.
New scientific-tool protection cases also pass; 38 regenerated positions remain unchanged.
Six diagrams and PDF pages with objects/synthetic Seestar statuses were inspected.
All ten selections, TXT/PDF, and `gnu-astrolist-cache --help` work from the installed wheel.
Archives include reference notices and guides.
The manifest also uses protected local atomic publication.

The draft's first CI passed four Windows/Linux 3.10/3.13 test jobs.
The distribution job fails at the Python 3.10 audit: 59 advisories on two packages, before building.
This is not a demonstrated archive defect.
The Windows/Linux 3.13 audits find no known advisory. No advisory is ignored.
The PR remains a draft, depending on ECC-C then ECC-B; no merge performed.
A decision to require Python 3.11 minimum is needed to finish ECC-E.
Results of this first CI do not prove those of a later commit.

## ECC-E.6 — Approved minimum version and corrected audit

Adjusted plan published before code: `1f2745c`.
Support: **Python 3.11 minimum**, Windows/Linux 3.11/3.13 matrix.
Isolated Python 3.11.9 and 3.13.6 environments: 714 tests passed, eight skipped, and 13 warnings each.
Combined coverage 90.33%, separate thresholds checked.
Python 3.11 uses Astropy 8.0.2 and NumPy 2.4.6; Python 3.13 uses NumPy 2.5.5.
Pillow 13.0.0/filelock 4.2.11.
All four complete lock files pass pip-audit without known advisories as of 17 November 2026.
The 3.10 locks are removed; no advisory is ignored.
The latest GitHub run then confirms five checks on commit `a3804fe`; see the recorded current state.

## Authorized merge cycle — 17 November 2026

PR #10 is merged after five passing checks; main CI succeeds on commit `7f3b4d0`.
PR #11 is retargeted to main and updated locally without file changes.
Five new passing checks are then verified on `332276c` before merge `b75f5d7`.
PR #12 incorporates this main in a local copy; only additional documentation changes are made.
Five checks on its new head are required before merging, then main checks are verified.
Earlier unmerged summaries remain historical records, not the current cycle's state.
