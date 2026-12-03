# Architecture

[Version française](ARCHITECTURE.md)

Architecture describes how the program's responsibilities are separated.
The package uses a `src/` layout and exposes `gnu-astrolist` and `python -m gnu_astrolist`.
`cli.py` validates arguments and protects destinations. CLI means command-line interface.
`application.py` coordinates components through a testable service:

```text
arguments → application + time_utils + models → catalog → visibility → ReportData
                                                                       ↓
                                                              output / pdf_output
                                       moon and weather → report summaries
```

This synthetic text diagram describes responsibilities, not a screenshot or an astronomical result.
Arguments reach the application, time tools, and models. Catalogue and visibility calculations feed `ReportData`.
Moon and weather summaries join that report. Text and PDF renderers consume it.

`models.py` defines objects independently of providers.
`catalog.py` loads compressed CSV files through Python resources, then filters by magnitude, a measure of brightness.
`visibility.py` calculates positions with Astropy and enriches selected objects.
`moon.py` handles lunar conventions. `weather.py` isolates weather calls and their failures.
Text and PDF renderers use the same values.

Since ECC-B, `weather.py` validates transport and normalises measurements into rows indexed by UTC instant.
UTC is the common time reference used internally.
Period aggregation keeps variables independent; dew assessment requires a complete trio at the same instant.
Expected errors become `WeatherDataError`, partial data produce warnings, and programming errors remain visible.
`WeatherSummary.available` recognises any displayable quantity, not only clouds/seeing.
Renderers share these states without a new report format.
Seeing describes atmospheric effects on image sharpness.
See [checks, units, and fallback periods](METEO.en.md).

`validation.py` provides numeric domains, site and window validation, and integer counting of UTC time grids.
A time grid is a sequence of calculation instants.
The CLI runs preflight checks before IERS configuration and updates; engines reuse these functions before Astropy.
IERS provides Earth-orientation data.
CLI/JSON ages are normalised by `updates.validate_max_ages()` before any update.
Readers retain scientific data validation, separately from this ECC-C preflight check.
See [PARAMETRES.md](PARAMETRES.en.md).

Catalogue generators in `scripts/` are not called at startup.
`build_ngc_catalog.py` requires a local source file and checks its fingerprint.
A fingerprint identifies a file's content through a calculated value.
`load_ngc_catalog()` reuses the deep-sky model and common loader.
`selection.py` normalises requested catalogues, groups identical designations, and defines per-catalogue filters.
Renderers use `CatalogSelection` to describe multiple selection and record aliases.
`seestar.py` inventories acquisition names and metadata in memory, protects source space from exports, and annotates displayed results.
TXT/PDF renderers share statuses.
Without the Seestar option, this inventory is not run and output keeps its previous format.

`report_files.py` centralises ECC-A checks of inputs and destinations before CLI effects and again before each publication.
It also protects the installed package and command cache.
A cache stores reusable local copies.
`staged_report()` prepares a neighbouring file and publishes each report atomically, meaning readers see the completed file in one replacement.
Replacement requires explicit permission (`--overwrite` in the CLI).
TXT and PDF remain independent; PDF rendering reuses this component.
See [export rules and limits](EXPORTS.en.md).

`NamedStar` represents HYG records independently of GCVS maxima and deep-sky objects.
`stellar_names.py` normalises explicit designations.
Multiple selection joins Bayer/Flamsteed by the bundled revision's HYG key; GCVS/NGC identities are not inferred.
The stellar astronomical engine remains shared.

`asteroids.py` separates moving orbits from fixed objects.
It reads a local SBDB response, propagates positions per sample, and estimates H-G magnitudes.
Propagation calculates a position at another time. H-G is the asteroid brightness model used here.
The V filter is applied simultaneously with the field check.
The `AsteroidTarget` record is created afterwards, with its reference instant.
V identifies the visual photometric band.
Renderers share the estimation symbol and that instant.
The fixed engine rejects these records to prevent incorrect seasonal calculations.
See [decision 0003](architecture/decisions/0003-asteroides.en.md) and [scientific limits](ASTEROIDS.en.md).
Tests must not depend on remote services.
A new method or source needs a notice, verifiable examples, and tests.

`moving.py` shares Earth/Sun/site geometry, light time, and simultaneous field/magnitude selection for asteroids and comets.
`comets.py` reads MPC columns and propagates all three conic types using universal variables.
The conic types are ellipse, parabola, and hyperbola.
It keeps total photometry distinct from V.
Local CBAT observations remain dated result enrichment; they are not used for filtering.

`updates.py` describes evolving sources and builds cache generations validated before atomic activation.
A generation is a consistent set of cached files.
`data_builders/` contains installable generators; former scripts remain compatible entry points.
`catalog_resources.py` temporarily activates command copies and clears memory caches on entry and exit.
Distributed resources are not overwritten.
The CLI validates parameters and protects Seestar destinations before any update call.
Offline mode is set before time conversions, weather calls, or catalogue downloads.

See [decision 0004](architecture/decisions/0004-cometes-actualisations.en.md).

`satellites.py` uses SGP4 orbital propagation and the TEME coordinate frame for artificial objects.
It subtracts the site in the Earth-fixed ITRS frame before calculating altitude/azimuth (Alt/Az).
Its step in seconds is separate from slow catalogues.
`satcat.py` joins metadata by NORAD and COSPAR identifiers, then UNOOSA administrative extracts by explicit COSPAR.
`SatelliteTarget` remains without magnitude; solar geometry and registration are not photometry.

`satellite_updates.py` maintains a common GP/SATCAT generation and provider request state.
GP denotes general-perturbations orbital elements; SATCAT supplies catalogue metadata.
CelesTrak rules apply before publication in the protected cache: minimum delays, compression, and stopping on non-200 status.
[Decision 0005](architecture/decisions/0005-satellites-registres.en.md) describes the limits.

ECC-G: see [APPLICATION.md](APPLICATION.en.md) and [ADR 0007](architecture/decisions/0007-service-application-rapport.en.md).
An ADR records the context, choice, and consequences of an architectural decision.

ALTMAX only adds a limit to the shared field.
The CLI and service validate the same bounds in `FieldOfView`.
Engines continue to call `contains()`; renderers read effective bounds, with a common public note about partial inclusion.
No new orbit calculation or hardware driver is introduced.

## Publish the manual in four formats

Each `docs/publication/manual-{lang}.ditamap` map assembles 18 topics: 15 general topics, two commands, and one notice.
Markdown guides feed generated general topics; commands and notices are edited directly in DITA.
`scripts/publish_manual.py` publishes PDF, HTML5, `man`, and GNU Info from this shared assembly without LaTeX.
DITA-OT 4.4.2 uses PDF2 with Apache FOP 2.11 for PDF and HTML5 for the Web.
The internal renderer produces `man` pages; Texinfo conversion and GNU Texinfo 7.1 produce Info.
Output requires a new directory under `local/`; tools use snapshots to preserve inputs.
Incomplete publication returns a non-zero code, without automatic installation or USB access.
The former name `build_manual_tex.py` remains a wrapper, subject to PDF verification.
Astronomical ReportLab reports remain separate and the current version remains `0.11.0`.
See [decision 0009](architecture/decisions/0009-publication-dita.en.md) and the [publication guide](PUBLICATION.en.md).
The [bilingual charter](redaction/README.en.md) remains mandatory; final evidence is recorded separately.
