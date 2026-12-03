# Changelog

[Version française](CHANGELOG.md)

This project follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and [semantic versioning](https://semver.org/).
This is a complete translation of the historical journal, including entries recorded beneath older release headings.
Historical checks and publication states describe their own stage, not necessarily the current state.
The versioning tool uses `CHANGELOG.md` and its exact **Non publié** heading, not this English translation.

## [Unreleased]

### Added — Complete reference PDFs accessible from the README (DOC-PDF)

- Direct links to French and English PDF manuals at the start of the README reference section.
- Public documentation copies under `docs/manual/`, separate from full local outputs and personal application reports.
- Bilingual guide to DITA/FOP reconstruction, checking, copying both PDFs, and identifying them through manifest hashes.
- Download and reading path in the tutorial, without a new illustration or software change.
- Local reconstruction and copying do not constitute automatic remote publication.

### Added — Direct manual access from the README (DOC-REF)

- Reference section near the French and English README introductions, linking to the guide, tutorial, and publication workflow.
- Three-step beginner path in the tutorial, using the existing help diagram without duplicating an image.
- Guide readable on GitHub and PDFs generated locally, without a link to a private local file.
- Documentation-only change: no software behaviour or astronomical result changed.

### Changed — Four-format DITA publication without LaTeX (DOC-PUB)

- Shared DITA sources for PDF2/FOP, HTML5, man pages, and GNU Info, in French and English.
- Maps assembling 18 topics per language, including a `NOTICE` topic, without copying text between formats.
- Former `build_manual_tex.py` retained as a compatibility wrapper; current publication no longer uses LaTeX.
- Local portable tools prepared with explicit authorisation, without automatic installation by the publication command.
- Reconstruction guide and output checks kept separate from official grammar validation of the 42 XML documents.
- Record dated 3 December 2026: trials of all four formats in both languages; PDF, Info, and man opened during these trials.
- Publication evidence and XML checks are distinguished in the [validation record](docs/publication/validation.json).
  Final generation after content freeze has its own record; no final result is inferred from the trials.
- DOC-P notes below retain the history of the former LaTeX workflow, now replaced.

### Added — PDF manual from DITA and LaTeX (DOC-P)

- LaTeX generated from DITA maps, then French and English PDF manuals produced.
- Versioned diagrams reused, without maintaining a second independent manual text.
- Offline local reconstruction instructions and limits of checks documented.
- Successful compilation constitutes neither an accessibility audit nor scientific validation.

### Changed — Progressive README presentation (DOC-V)

- Shorter French and English README files: mission, licence, available features, requirements, and quick start.
- Authentic text excerpt from a local report, with its context and a reproducible command.
- Previous detailed content fully preserved in bilingual user guides, with adapted navigation and relative links.
- Planned features distinguished from delivered features; maturity, limits, and historical results made explicit.

### Added — DITA manual and man pages (DOC-D/DOC-U)

- Bilingual DITA 1.3 Base manual, reconstructed from the Markdown guides.
- Canonical DITA sources for both commands and their generated man pages.
- Offline checks of language pairs, sources, links, and reconstruction.
- OASIS grammar validation kept separate from accessibility reviews and beginner trials.

### Added — Bilingual writing charter and documentation migration (DOC-R/DOC-M)

- Bilingual charter for user and contributor documentation, including help, errors, and reports.
- French revision and complete English translation of existing documentation, with paired links, consistent examples, and preserved history.
- Plain-language targets: 20 words per procedural sentence and 25 per explanatory sentence; numbered steps, defined terms, and described illustrations.
- Accessibility targets: WCAG 2.2 AA and reading-level criterion 3.1.5; CAN-ASC-3.1:2025, Diátaxis, and English guidance from ASD-STE100 Issue 9.
- Criteria and evidence remain separate. Formal ISO/IEC/IEEE 26514:2022 review remains open without the full standard.
- No overall WCAG, ISO, or STE certification claimed; beginner trials and format-specific checks remain to be documented.
- These documentation changes do not deliver an English application interface.

### Added — Coordinates of the selected satellite maximum (SATPOS)

- Azimuth and altitude at **Instant position (local)** in screen, TXT, and PDF output, with two decimals and no invented missing values.
- Topocentric coordinates from the same sample as the maximum accepted after field and optical filters; start/end positions retained.
- Guide, illustrated tutorial, and synthetic offline tests. No telescope control or automatic tracking added.

### Added — Versioning by change type

- Approved SemVer policy: bugs use PATCH, compatible improvements/features use MINOR, explicit compatibility breaks use MAJOR.
- Public TOML fragments, next-number preview, and local preparation synchronizing metadata, module, CHANGELOG, and processed fragments.
- CI checks for PR fragments and release preparations, with file protections, restoration, and backups on interruption.
- Guide, PR template, and illustrated tutorial; installing the system creates no automatic version or Release.

### Added — Configurable altitude ceiling (ALTMAX)

- `--max-altitude` limits the field, for example 20° to 80°, without moving the minimum; effective default ceiling 90°, inclusive bounds.
- Prevalidation of finite values, bound ordering, and conflict with `--alt-center`; old calls and the `--fov-v` alias retained.
- Shared field for fixed objects, small bodies, and satellites/debris; ceiling and partial-inclusion limit stated in screen/TXT/PDF reports.
- Tutorial with a synthetic diagram and offline tests; local development.

### Added — ECC-D, reproducible delivery

- NumPy declared directly; four Windows/Linux Python 3.10/3.13 lock files with versions and hashes; pinned uv reconstruction tool.
- Local environments without system packages, dependency checks, and delivery inventory with declared licences and hashes, without a false SBOM.
- Guide and illustrated tutorial; trial versions and limits recorded.

### Fixed — ECC-C, parameter prechecks

- Shared validation of finite numbers, Earth site, field, magnitudes, steps, and update settings before side-effecting operations.
- Controlled rejection of NaN/infinity, tiny or excessive steps, JSON booleans used as ages, and empty cache paths, without changing IERS settings.
- Exact UTC time counting before allocation, inclusive bounds, limited to 2,000 for fixed objects/small bodies and 20,000 for satellites.
  Fixed the previously overrestrictive exact boundary of 2,000 instants.
- Checks reused by APIs even with no object; models, calculations, and ECC-A/ECC-B protections preserved.
  Guide and illustrated tutorial understandable from age 10.
- ECC-C plan published before code on a branch depending on still-open ECC-B.

### Fixed — ECC-B, partial weather and dew calculation

- Dew calculated from temperature/dew-point/humidity triplets at the same instant.
  Missing values remain unknown, without shifting lists.
- Open-Meteo/7Timer response validation: structures, timelines, units, finite numbers and domains, sizes, and series lengths.
  Unexpected programming errors are not hidden.
- Zero seeing and provider errors handled without interrupting the astronomical list.
  Valid variables and periods retained even without cloud or seeing data; terminal/TXT/PDF share warnings.
- Fallback periods announced when solar times are missing; UTC offsets respected; ambiguous/nonexistent civil times rejected.
- Responses limited to 2 MiB, series to 1,000 samples, strict JSON, and no implicit decompression.
  Illustrated tutorial and entirely synthetic tests.
- ECC-B plan committed and published before new tests and the fix.

### Fixed — ECC-A, protected inputs and exports

- Before processing, reject collisions between seven input files and TXT/PDF outputs, identical outputs, links/junctions, and protected destinations.
  Protected destinations include resources, cache, and Seestar archives.
- Existing reports retained by default; `--overwrite` explicitly permits replacement without bypassing other protections.
- TXT and PDF published atomically per file, with revalidation before publication.
  Concurrent creation is rejected without replacement permission; temporary files are cleaned on error.
  Exports remain independent.
- Offline regression tests, export guide, and illustrated tutorial from age 10.
  The ECC-A plan was committed and published before new tests and code.

### Planned — Improvements approved with ECC

- ECC-A through ECC-I added to the roadmap after owner approval, with priorities, substeps, and validation criteria before implementation.
- Persistent instruction: explicitly announce ECC use and the first incomplete work package when asked for the next step.
- ECC development guide and illustrated tutorial explanation; no application fix or GitHub change in this planning work.

### Fixed — Python 3.10 compatibility

- GP epoch validation independent of `datetime` restrictions on fractional seconds; Astropy still receives the full string.

### Added — Artificial satellites and debris

- `satellites` and `debris` selections, GP/OMM elements, SGP4 TEME propagation, and topocentric geometry.
  Time step in seconds, epoch boundary, and optional simultaneous optical filter, without invented magnitude or guaranteed visibility.
- COSPAR and SATCAT/NORAD identities up to nine digits; partial copy of 737 GP sets and 1,873 SATCAT records, with PAY/R/B/DEB types and provenance.
- Local GP/SATCAT imports and UNOOSA extracts transcribed into documented CSV.
  Administrative status remains unknown without data; no download of the inaccessible index.
- Screen/TXT/PDF reports and explicit read-only Seestar identities.
- CelesTrak updates shared between selections: CSV/gzip, GP/SATCAT intervals, stop on any non-200 response, persistent pause/block, and atomic cache.
- Vallado reference cases; metadata/report/failure tests; global test-network protection; Markdown and illustrated tutorial accessible from age 10.

### Added — Comets and configurable updates

- `comets` selection, local MPC copy with 958 comet entries from 973 lines, and `--comets-file` import.
  Elliptical/parabolic/hyperbolic conics and estimated total magnitude distinct from V; epoch exclusions reported.
- `--cbat-file` import of dated observations transcribed into documented CSV, without replacing forecasts.
  No real CBAT observation downloaded or automatic CBAT connection announced: the site was inaccessible during this work.
- Mixed selections, TXT/PDF reports, full Seestar identifiers, distinct fragments, and a geometry engine shared with asteroids.
- Configurable startup updates for GCVS, OpenNGC/SIMBAD, HYG, JPL, and MPC.
  Modes never/if-stale/force, global/per-source intervals, atomically validated local cache, and optional JSON file; `--offline` has absolute priority.
- Reusable generators in the installed package, failure/read-only tests, fixed JPL comparisons, and illustrated tutorial accessible from age 10.

### Added — Asteroids

- Local JPL orbital catalogue of the first 1,000 numbered asteroids.
  `--objects asteroids`, multiple selection, and replacement using `--asteroids-file`.
- Topocentric positions per sample, two-body propagation, and light-time correction.
  Estimated H-G magnitude, reference time, and simultaneous field/V filter.
- Estimates distinguished in screen/TXT/PDF reports; assumptions documented; refusal beyond ±365 days of the epoch.
  No fixed seasonal dates applied.
- Seestar `MPC` identifiers distinct from Messier/Caldwell, always read-only.
- Fixed JPL Horizons comparisons, offline tests, reproducible generation, notices, and illustrated tutorial accessible from age 10.

### Added — Bayer and Flamsteed

- `bayer` and `flamsteed` selections from HYG 4.1, alone or combined, grouped by HYG key while preserving components.
- Deterministic local generation, provenance/licence notices, and illustrated tutorial.
- Seestar recognition of explicit variants and reporting of shared names.

### Fixed — Greek alphabet in PDF

- Embedded regular and bold DejaVu Sans fonts, with notices, to preserve Greek letters and Bayer component indices in PDFs.

### Fixed — Windows validation

- Temporary CI test files placed on the software volume to distinguish synthetic local copies from protected external source storage.
  Seestar read-only protections remain unchanged.
- Illustrated startup guide accessible from age 10, separate from the technical journal.

### Added — Seestar archives

- `--seestar-path DOSSIER` option; read-only inventory of names and metadata; matching by identifiers and known aliases, without opening images.
- Stacked, raw-only, not-found, and indeterminate statuses in terminal/TXT/PDF output, with incomplete reads reported.
- Protection of export destinations, links, and junctions; synthetic archive tests and illustrated tutorial, without publishing personal data.

### Added — Multiple selection

- `--objects` accepts several catalogues and can be repeated; single-catalogue commands remain compatible.
- Grouping by explicit designation with Messier/Caldwell/NGC priority.
  Record provenance retained and aliases displayed in TXT/PDF.
- Consistent per-catalogue filters, without confusing GCVS maxima with deep-sky values.
- Overlap, filter, and export tests; illustrated tutorial and design decision.

### Added — NGC

- Local NGC catalogue with 8,098 OpenNGC entries: `--objects ngc`, terminal/TXT/PDF reports, provenance, and deterministic offline reconstruction.
- Distinctly identified components and missing V magnitudes preserved; duplicates, nonexistent entries, and IC entries excluded.
- Generator tests, reference identifications and exports, distribution checks, and illustrated tutorial for the NGC scope.

### Fixed

- Temporary, explicit IERS configuration for the Caldwell sorting test, making it independent of execution order, especially under Python 3.10.

### Added

- Tutorial illustrated with versioned SVG diagrams included in the source archive.
- Exclusively local finalization procedure with a planning commit.
- Complete Caldwell catalogue, 109 objects, with `--objects caldwell`, local OpenNGC data, verified SIMBAD V supplement, and provenance notice.
- Reproducible generator and catalogue, filter, and export tests.
- Contribution framework: AGENTS, DCO, governance, privacy, security, licence notices, installation, architecture, tutorial, and release preparation.
- GitHub templates, Windows/Linux CI, Dependabot updates, and repository/distribution-content checks.

### Changed

- UTF-8 terminal output on Windows, including redirection.
- Shared deep-sky model, with compatible MessierObject alias.
- Missing V magnitudes are explicit: retained without a filter, excluded with a numeric limit, and sorted after known magnitudes.

## [0.11.0] - 2026-08-03

### Added

- `--output-pdf FICHIER` option producing a letter-size report, 8.5 × 11 inches.
- Structured PDF layout with general information, weather panels, lunar summary, object records, methodological notes, and pagination.
- Unicode fonts embedded in ReportLab to preserve accents and astronomical symbols across platforms.
- Atomic PDF writing to avoid leaving an incomplete report when generation fails.
- Tests of PDF text content and physical page dimensions.

### Changed

- ReportLab added to runtime dependencies and pypdf to development dependencies.
- The roadmap now marks PDF export complete.

## [0.10.0] - 2026-08-03

### Added

- `--output-txt FICHIER` option saving the complete observing-session report as UTF-8 text.
- Test confirming the exported file matches terminal output and preserves French characters correctly.

### Changed

- The roadmap now marks TXT export complete.

## [0.9.0] - 2026-08-03

### Added

- Two weather summaries at the start of the report: three hours after sunset and three hours before the next sunrise.
- Cloud cover, temperature, humidity, wind, precipitation probability, and estimated dew risk from Open-Meteo forecasts.
- Normalized quality indices for seeing, transparency, and atmospheric stability from 7Timer! ASTRO.
- Tolerance of partial provider failures: still-available data retained with a warning.
- Deterministic tests of periods, aggregation, index conversions, and offline operation.

### Changed

- `--offline` also disables weather requests without interrupting the report.

### Documented

- Sources, aggregation periods, quality-index convention, dew-estimation method, and forecast limits.

## [0.8.0] - 2026-08-03

### Added

- Daily illumination at local noon on the session date, alongside illumination calculated at the start of observation.
- Lunar rise/set comparison tests using Griffith Observatory's 2026 ephemerides prepared from US Naval Observatory data.
- Test confirming that apparent semidiameter varies with Moon distance.

### Changed

- Rise/set calculation uses the apparent upper limb of the lunar disc, with standard horizontal refraction of 34 arcminutes.
- Variable semidiameter uses a reference lunar radius of 1,737.4 km and instantaneous topocentric distance.
- Each illumination value explicitly shows its reference date and time.

### Documented

- Astronomical Almanac convention, calculation method, references, and limits related to atmospheric conditions and the local horizon.

## [0.7.0] - 2026-08-03

### Added

- Moon summary before the observing list, with French phase name, illumination, rise, and set in the requested time zone.
- Explicit handling of local dates without a rise or set, including days when the Moon stays above or below the horizon.
- Tests of all eight lunar phases and a complete calculation for Laval.

### Documented

- Reference instant for phase and illumination, geometric horizon-crossing method, and limits related to refraction and terrain.

## [0.6.0] - 2026-08-03

### Added

- **Meilleure visibilité saisonnière** column: best seasonal visibility, calculated from the date when upper culmination is closest to local civil midnight.
- Tests covering an object far from the ecliptic whose two seasonal dates differ by several weeks.

### Changed

- Old **Opposition** column renamed **Séparation solaire maximale**, meaning maximum solar separation, without merging it with the best observing period.
- **Opposition** reserved for Solar System bodies to which that physical configuration applies.
- Definitions, calculation methods, and limits of both dates documented.

## [0.5.0] - 2026-08-03

### Added

- Reproducible local cache of 110 Messier objects obtained through one TAP query to SIMBAD.
- Valid SIMBAD dimensions and V magnitudes take priority, with automatic per-value fallback to OpenNGC.
- Independent size/magnitude provenance: catalogue, bibcode or reference, and retrieval date.
- `--details` option showing full provenance of each value.
- Explicit comparison tests for M39, M15, and M52.

### Changed

- Source displayed directly beside sizes and magnitudes in the main table.

## [0.4.0] - 2026-08-03

### Added

- Apparent size, apparent magnitude, constellation, and annual opposition date columns in results.
- Estimated times of rising above and falling below the selected minimum elevation, in the observation time zone.
- OpenNGC angular dimensions and constellations in the bundled Messier catalogue.

### Fixed

- `--offline` now accepts bundled predictive IERS data older than 30 days instead of stopping calculation.

## [0.3.0] - 2026-07-17

### Added

- Bundled catalogue of 110 Messier objects with ICRS/J2000 coordinates, type, and apparent V magnitude from OpenNGC.
- Catalogue selection with `--objects messier`; `messier_objects` is also accepted as an alias.
- Reproducible generation script, provenance, `CC BY-SA 4.0` attribution, and explicit M102 = NGC 5866 convention.

### Changed

- Visibility engine, photometric filter, and report adapted to both variable stars and Messier objects.
- No default magnitude limit for Messier; the default value of 8 remains for variable stars.

## [0.2.0] - 2026-07-17

### Changed

- Single horizontal width replaced by two required azimuth bounds: `--az-min` and `--az-max`.
- Horizontal centre calculated automatically between selected bounds, including fields crossing north.
- Vertical height replaced by minimum elevation; the field automatically extends to 90° and its centre is calculated.
- `--fov-v` retained as a temporary alias for `--min-altitude`.
- `--alt-center` retained as an optional advanced vertical override.
- Bounds, dimensions, and calculated centre displayed in the report.

## [0.1.0] - 2026-07-17

### Added

- Installable `gnu-astrolist` command-line interface (CLI) and execution as a Python module.
- Parsing of dates, intervals crossing midnight, and IANA time zones.
- Bundled catalogue of 21,212 V-band variable stars from GCVS.
- Vectorized ICRS-to-Alt/Az transformation with Astropy.
- Centred field of view, selection during the interval, and magnitude sorting.
- Input validation, offline mode, display limit, and tests.

### ECC-E — Quality checks

- Measured coverage and global/critical-path floors; initial strict validation typing and extra Ruff rules.
- Targeted secret search without contents in diagnostics; CI with lock files, pinned actions, and bounded duration; audit of every lock file.
- Python 3.11 minimum, with Pillow/filelock fixes and audited lock files; no ignored advisory.

### ECC-G — Shared service and report

- Testable preparation service, `ReportData` object, and public formats shared by renderers; CLI/TXT/PDF preserved.
- Temporary IERS context restored after success, error, and nested calls.
  ADR 0007 decision, successive-call regressions, and illustrated guide.

### ECC-H — Scientific references and performance

- 38 frozen Skyfield topocentric references, three sites, and four public TLEs.
  Generator, versions, hashes, licences, and tolerances documented.
- Horizon-crossing checks; time/memory measurements for catalogues, satellites, reports, and 10,000 synthetic Seestar files.
- SGP4 remains common to both chains; no real observation claimed.

### ECC-I — Documentation and open-source practices

- Provider/cache privacy, User-Agent from the version, 19 SPDX notices attributed to the verified author, and reference notices retained.
- Old reports removed from current tracking but retained on the computer and in history.
  Synthetic examples and targeted audit without disclosing contents.
- Ten-selection checklist and read-only GitHub survey: unprotected `main` and disabled private reporting, without changing settings.

### ECC-F — Cache concurrency and retention

- Reentrant OS lock over the entire provider transaction, released after termination.
  Validation before creation; never/offline modes do not write a lock.
- Separate `gnu-astrolist-cache` command, simulation by default, explicit removal, retention of genuinely reconstructible generations and CelesTrak state.
- Concurrent, interruption, and refusal tests for links, unknown paths, and source archives.
  ADR 0008 and illustrated tutorial; no automatic purge.

ECC-G review: shared context lock, strict direct-service prechecks for limit/GP age, and readable CLI error on cache timeout.

Final ECC-H/D review: local, atomic, protected scientific-tool and manifest outputs; IERS context corrected for the Python 3.10 benchmark.

### ECC-E.6 — Python 3.11 minimum (compatibility change)

- After owner approval, minimum Python raised from 3.10 to 3.11, with Windows/Linux 3.11/3.13 matrix; vulnerable 3.10 locks removed.
- Corrected minimum versions Pillow 13 and filelock 4.2.1; four locks regenerated with hashes. No vulnerability advisory ignored.

ECC-F/G cross-review: shared context → cache order for direct updates and retention; two additional concurrent regression tests.

ECC-D through ECC-I closure: 716 local tests passed on Python 3.11/3.13, 90.34% coverage, four audits without known advisories.
Five GitHub checks passed on `a3804fe`.
PR #12 proposed for review; no merge performed.

### Integration of PRs #10, #11, and #12

- Merges authorized in that order, preserving history.
  Dependent PRs retargeted to main and updated in local copies.
- Five checks verified before each merge; final main check.
- Documentation and tutorial reconciled.
  No code, GitHub settings, or real Seestar archive changes during integration.
