# GNU Astrolist user guide

[Project home](../README.en.md) · [Version française](GUIDE_UTILISATEUR.md)

This guide preserves the detailed reference previously in the README.
Run commands from the project root on the computer.

Read the [command man pages](man/README.en.md) or the
[structured DITA 1.3 manual](dita/README.en.md).
The [four-format publication process](PUBLICATION.en.md) uses the same DITA topics for PDF, HTML5, man, and GNU Info.
PDF uses DITA Open Toolkit PDF2 and Apache FOP, without LaTeX.
With local tools configured, publish into a new directory:

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

The 18 topics per language contain 15 general guides, two commands, and a rights and limitations notice.
Editorial Markdown is rebuilt into DITA by `scripts/build_dita_manual.py`.
Command topics and DITA notices are edited directly in both languages.
`scripts/manual_sources.py` assembles publication maps; publication never regenerates Markdown.
Consult the publication guide for prerequisites, outputs, and checks.
Expected final evidence will be `docs/publication/validation.json`; no complete validation is claimed here.

[Version française](GUIDE_UTILISATEUR.md)

To start without knowing the program, follow the [illustrated step-by-step tutorial](TUTORIEL.en.md), written for readers from age 10.

GNU Astrolist is a free-software command-line prototype for preparing an astronomical observing session.
It calculates object altitudes at the start and end of a time interval.
It selects objects that cross the field of view, then sorts them by the stated magnitude.
**Magnitude** describes brightness: smaller numbers mean brighter objects.
Stellar and deep-sky catalogues use V-band magnitude, a visible-light measurement band. Comets use estimated total magnitude.
**Altitude** is the angle above the horizon. **Azimuth** is the horizontal direction measured from north towards east.

The [bilingual writing charter](redaction/README.en.md) applies to documentation changes.
The [migration tracker](redaction/MIGRATION.en.md) records remaining work and checks.
The interface currently remains French. English documentation explains the actual French labels.
Accessibility and reading-level rules are targets; no global WCAG, ISO, or STE conformance is claimed.
Beginner trials remain to be recorded where missing.

The prototype already works.
It contains 21,212 visual entries from the General Catalogue of Variable Stars (GCVS), 110 Messier objects, and 109 Caldwell objects.
It also includes 8,098 NGC entries and Bayer/Flamsteed stellar selections.
Astropy calculates altitude/azimuth coordinates, called Alt/Az. Bundled catalogues allow offline use.
It also provides the **first 1,000 numbered asteroids**, recalculating their positions and estimated magnitudes during the evening.
See the [asteroid guide](ASTEROIDS.en.md) for model limits and orbital updates through a local file.

```powershell
gnu-astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects asteroids messier --max-magnitude 10 --offline --limit 20
```

`asteroids` can be used alone.
`--asteroids-file local/orbites-sbdb.json` replaces the bundled copy with a newer or broader local SBDB response.
SBDB is the source database for these small-body orbits.
A magnitude preceded by `≈` is an H-G brightness-model estimate associated with an instant in the field.
The two-body model accepts dates within ±365 days of the elements.
This bound does not guarantee pointing accuracy. Orbital elements are numbers describing an orbit at a reference date.

**MPC comets** are available with `--objects comets`, alone or combined with other catalogues.
MPC is the Minor Planet Center. The bundled copy contains 958 comet entries.
Orbits without a usable epoch, their reference date, are excluded with a reported count.
`--comets-file` accepts a local MPC orbital file.
`--cbat-file` adds dated CBAT/ICQ observations in a documented CSV table, separate from predictions.
CBAT publishes astronomical announcements; ICQ provides comet observation information.
No real CBAT measurement is bundled. See the [comet guide](COMETS.en.md).

**Artificial satellites and debris** are available with `--objects satellites debris`.
COSPAR and SATCAT/NORAD identifiers link descriptions to GP orbital elements propagated by SGP4.
SGP4 is a model for predicting satellite motion from these elements.
The partial copy contains 737 GP sets and 1,873 SATCAT records.
The administrative UNOOSA register can be supplemented with a local excerpt. No real UN record is bundled.

```powershell
gnu-astrolist --date 2026-11-17 --time-range 21:00-21:20 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects satellites debris --satellite-step-seconds 5 --offline --limit 5
```

Magnitude remains unknown. To retain these objects, remove any `--max-magnitude` threshold.
`--satellite-optical-only` requires field presence, sunlight, and a sufficiently dark sky at the same instant.
It does not guarantee detection. See the [satellite, SATCAT, and UNOOSA guide](SATELLITES.en.md).

Screen, TXT, and PDF reports show satellite **azimuth** and **altitude** at `Instant position (local)`.
This is the highest sampled point retained after filtering.
Coordinates identify a direction at that time; they do not control telescope tracking.
See [how to read these coordinates](SATELLITES.en.md#coordinates-at-the-retained-instant).

### Keep catalogues current at startup

All evolving catalogues have a configurable policy. For example, add this to your command:

```text
--update-catalogs if-stale --catalog-age comets=24 --catalog-age asteroids=48 --catalog-age openngc=720
```

This checks only selected catalogues, at startup. Delays are in hours.
A [local configuration file](CATALOG_UPDATES.en.md) can retain these settings.
The default `never` mode downloads nothing.
`--offline` always forbids connections, even with `force`.
The cache, a folder of stored copies, stays on the computer.
It keeps the last validated copy if an update fails.
CBAT observations remain local imports until reliable automatic access is validated.

## Installation

Python 3.11 or newer is required.
Prerequisite: work in the project folder on the computer, outside Seestar storage.
Each command below performs one installation step.

### Windows PowerShell

1. Create an isolated environment:

   ```powershell
   py -m venv .venv
   ```

2. Activate it:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Update the package installer:

   ```powershell
   python -m pip install --upgrade pip
   ```

4. Install the project:

   ```powershell
   python -m pip install -e .
   ```

### Linux or macOS

1. Create an isolated environment:

   ```bash
   python3 -m venv .venv
   ```

2. Activate it:

   ```bash
   source .venv/bin/activate
   ```

3. Update the package installer:

   ```bash
   python -m pip install --upgrade pip
   ```

4. Install the project:

   ```bash
   python -m pip install -e .
   ```

Expected result: installation creates the `gnu-astrolist` command.
You can also use `python -m gnu_astrolist`.
An isolated environment keeps this project's Python tools separate from other software.

## Examples for Laval

### Variable stars

```bash
gnu-astrolist \
  --date 2026-08-15 \
  --time-range 21:00-02:00 \
  --timezone America/Toronto \
  --lat 45.57 \
  --lon -73.68 \
  --az-min 15 \
  --az-max 180 \
  --min-altitude 20 \
  --objects variable_stars \
  --max-magnitude 8 \
  --limit 50
```

The end `02:00`, earlier than the start `21:00`, is automatically assigned to the next day.
The IANA time-zone identifier is essential for correct civil-time conversion, including clock changes.
IANA names zones such as `America/Toronto`.

### Messier objects

```bash
gnu-astrolist \
  --date 2026-08-15 \
  --time-range 21:00-02:00 \
  --timezone America/Toronto \
  --lat 45.57 \
  --lon -73.68 \
  --az-min 15 \
  --az-max 180 \
  --min-altitude 20 \
  --objects messier
```

All 110 Messier objects are considered by default.
For example, add `--max-magnitude 8` to retain only apparent V magnitudes at most 8.
The chosen convention for historically ambiguous M102 is NGC 5866.

Messier sizes and magnitudes prefer valid SIMBAD values, with OpenNGC as an offline fallback.
These are astronomical data sources. The selected source appears in brackets beside each value.
Add `--details` to display the bibliographic code or reference and retrieval date.

## Bayer and Flamsteed designations

Use `--objects bayer`, `--objects flamsteed`, or both together:

```powershell
gnu-astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 20 --objects bayer flamsteed --offline --limit 20
```

The bundled HYG extracts contain 1,537 Bayer records and 2,737 Flamsteed records.
Together, they contain 3,321 distinct HYG records, some with several names: `α Lyr / 3 Lyr` for Vega.
Components sharing a name are not merged.
Both choices also work with `messier`, `caldwell`, `ngc`, and `variable_stars`.

No magnitude limit applies to these selections by default.
`--max-magnitude`, `--all-magnitudes`, TXT/PDF reports, and the Seestar option are supported.
Embedded free fonts preserve Greek letters in PDFs.
See the [data notice](../src/gnu_astrolist/data/STELLAR_SOURCE.md) and [illustrated tutorial](TUTORIEL.en.md).
These extracts do not cover all historical designations. Coordinates remain fixed at their J2000 reference.
J2000 identifies the catalogue's reference epoch.

## Check Seestar S50 acquisitions

Add `--seestar-path "E:\MyWorks"` to display a **Seestar** column on screen, in TXT, and in PDF object cards.
The path can change each time.

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects messier caldwell ngc --offline --max-magnitude 8 --limit 20 --seestar-path "E:\MyWorks"
```

Statuses distinguish a found stack, raw frames only, no recognised acquisition, and an incomplete check.
A stack combines exposures; raw frames are individual exposures.
The scanner reads names and metadata only. It writes no data, creates no cache, and changes no archives.
Exports in protected source storage are rejected.
Write reports elsewhere, for example in `local/` on the project disk.

An empty folder does not count.
`Non trouvé` (“not found”) does not mean “never photographed”.
See [Seestar recognition rules](SEESTAR.en.md) and the [illustrated tutorial](TUTORIEL.en.md) for statuses and limits.

## Use several catalogues

Supply several names after `--objects`, or repeat the option:

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects messier caldwell ngc --offline --max-magnitude 8 --limit 20
```

`--objects messier --objects ngc` is also accepted.
Repeated names and `messier_objects` add no duplicates.
Deep-sky objects with the same explicit designation are merged: `M31 / NGC224` occupies one row.
The Messier record takes priority over Caldwell, then NGC, regardless of requested order. Its provenance is retained.
Distinct components remain separate.

You can add `variable_stars`.
By default, variable stars retain their published maximum-brightness V limit of 8. Deep-sky objects have no default limit.
`--max-magnitude` sets a shared limit. `--all-magnitudes` removes all limits.
The [tutorial](TUTORIEL.en.md) and [design decision](architecture/decisions/0002-selection-multiple.en.md) explain aliases, missing values, and grouping limits.

## New General Catalogue (NGC)

`--objects ngc` loads **8,098 NGC entries** from the local OpenNGC copy, including separately identified components.
Duplicates and entries marked nonexistent are excluded. This option does not include IC.

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects ngc --offline --max-magnitude 8 --limit 20
```

Without `--max-magnitude`, no limit applies.
The 4,592 entries without V remain available and display `non disponible` (“unavailable”). A numeric limit excludes them.
`--limit` truncates display after selection and sorting. It does not reduce calculations.
TXT/PDF exports and `--details` are supported.
See the [NGC notice](../src/gnu_astrolist/data/NGC_SOURCE.md) and [illustrated tutorial](TUTORIEL.en.md) for conventions and limits.

## Caldwell objects

All **109 Caldwell objects** are available offline with `--objects caldwell`.
They use OpenNGC, supplemented with usable SIMBAD V magnitudes.
The [data notice](../src/gnu_astrolist/data/CALDWELL_SOURCE.md) describes sources, licences, composite objects, and limits.

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects caldwell --offline
```

No magnitude limit applies by default.
Objects without a published V magnitude stay included, sort after known magnitudes, and display `non disponible` (“unavailable”).
`--max-magnitude 8` excludes them and retains V ≤ 8.
`--details`, `--output-txt`, and `--output-pdf` also work.

## Export a text report

Add `--output-txt` and the desired path to save a UTF-8 copy of the complete report.
UTF-8 is a text encoding that preserves accents and symbols.
The report also remains visible in the terminal. The parent folder must already exist.

By default, an existing file is rejected.
Choose a new name, or add `--overwrite` to replace reports deliberately.
Inputs, cache, software resources, and protected Seestar archives remain forbidden destinations, even with this option.
TXT and PDF paths must differ.
Each report is published atomically: a completed file becomes available in one filesystem operation.
The two exports are not one shared transaction.
See the [protected export guide](EXPORTS.en.md).

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects messier --output-txt soiree-2026-08-15.txt
```

## Export a PDF report

`--output-pdf` produces a North American Letter document, 8.5 × 11 inches.
Its layout includes observation settings, two weather summaries, the Moon summary, one readable card per object, methodological notes, and numbered footers.
Embedded fonts preserve accents and astronomical symbols.

```powershell
gnu-astrolist --date 2026-08-15 --time-range 21:00-02:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 15 --az-max 180 --min-altitude 20 --objects messier --output-pdf soiree-2026-08-15.pdf
```

The report remains visible in the terminal.
`--output-txt` and `--output-pdf` can be used together.
For very long lists, use `--limit` to control the number of object cards in both outputs.
Each file's parent folder must already exist.

## Weather conditions

At the start of the report, GNU Astrolist displays two forecast summaries:

- **Soirée** (“evening”): the first three hours after sunset.
- **Avant l'aube** (“before dawn”): the last three hours before the following sunrise.

General weather values come from [Open-Meteo](https://open-meteo.com/en/docs).
Cloud cover, temperature, humidity, and wind are averaged over each period.
Precipitation risk is the highest forecast percentage during that period.
Dew risk is a four-level estimate based on minimum temperature/dew-point difference and maximum humidity:

- Low: difference above 4 °C and humidity below 80%.
- Moderate: difference at most 4 °C or humidity at least 80%.
- High: difference at most 2 °C or humidity at least 90%.
- Very high: difference at most 1 °C or humidity at least 95%.

Since ECC-B, these comparisons use temperature, dew point, and humidity from the **same instant**.
Missing or invalid values are reported. They are never shifted to another hour or replaced with zero.
Without a complete set of three, risk remains unknown.
Other valid variables and the astronomical list remain available if a weather source fails.
If solar times are missing, the report announces fallback periods of 20:00–23:00 and 03:00–06:00 local time.
See the [weather guide](METEO.en.md) and [illustrated tutorial](TUTORIEL.en.md).

Seeing and transparency come from [7Timer! ASTRO](https://www.7timer.info/doc.php?lang=en), derived from the GFS weather model.
Seeing describes atmospheric image blur. Transparency describes how well air lets light through.
Categories 1 to 8 become a **quality index** from 100 to 0%; higher values are favourable.
Atmospheric stability is converted similarly from Lifted Index categories.
These three percentages are normalised reading aids, neither probabilities nor on-site measurements.

Availability depends on service forecast horizons, including about three days for 7Timer! ASTRO.
Either source can be independently unavailable. The report displays remaining values with a warning.
Forecasts can change between runs.
`--offline` disables all weather access and clearly reports unavailability without preventing astronomical calculations.

## Moon summary

Before the observing list, the report gives:

- The Moon's phase at the requested interval's start.
- Its illuminated percentage at that same instant.
- Its daily illumination at local noon on the evening date.
- Its local rise time during the selected civil date.
- Its local set time during that date.

The eight phase names are new Moon, waxing crescent, first quarter, waxing gibbous, full Moon, waning gibbous, last quarter, and waning crescent.
Phase and illumination use Astropy's built-in lunar and solar ephemerides, which calculate celestial positions over time.
Each percentage states its reference instant.
The local-noon daily convention follows the [US Naval Observatory](https://aa.usno.navy.mil/data/api).
GNU Astrolist associates it with the evening date.
If observation starts before noon, the preceding day's noon is used.
An observation starting on 3 August at 00:00 therefore also shows the daily value for 2 August at 12:00.

Rise and set times follow the [Astronomical Almanac](https://aa.usno.navy.mil/faq/asa_glossary) convention.
The Moon's apparent upper limb touches the astronomical horizon.
The calculation adds these terms to the geometric topocentric altitude of the centre:

- Fixed standard horizontal refraction of 34 arcminutes.
- Instantaneous lunar semidiameter, calculated from a 1,737.4 km reference radius and Astropy's topocentric distance.

An **arcminute** is one sixtieth of a degree. The **semidiameter** is half the apparent diameter.
The radius comes from [NASA's lunar reference model](https://svs.gsfc.nasa.gov/4720).
Refraction is a fixed almanac correction instead of Astropy's `AltAz` refraction model.
[Astropy's documentation](https://docs.astropy.org/en/stable/api/astropy.coordinates.AltAz.html) warns that its model becomes inaccurate below about 5° and potentially nonphysical near the horizon.

This standard convention ignores actual temperature, pressure, humidity, terrain, observer-height horizon dip, and local obstructions.
Times can therefore still differ by a few minutes between published services.
If no crossing occurs during the local date, the report says so.
It also states whether the Moon stays above or below the horizon all day.

## Information in the table

For each retained object, the table gives:

- Type and constellation.
- Apparent size in arcminutes, when published.
- Reference V magnitude.
- Date of maximum solar separation and, separately, best seasonal visibility.
- Time it rises above `--min-altitude` and falls below that threshold.
- Altitude at the start and end of the requested interval.

Threshold-crossing times are estimated to the minute from five-minute samples, in the time zone supplied by `--timezone`.
If a crossing falls on another day than the start date, the table adds its date as `MM-DD`.
`Toujours` (“always”) means the object stays above the threshold throughout the 60-hour search around the start.

### Seasonal dates

**Séparation solaire maximale** (“maximum solar separation”) is the day of greatest geometric angular separation between object and Sun.
GNU Astrolist estimates it from daily samples at 12:00 UTC.
UTC is the reference time used here.
This date is independent of the observing site. It is not a physical opposition for a deep-sky object.

**Meilleure visibilité saisonnière** (“best seasonal visibility”) is when the object's upper culmination is closest to local civil midnight.
Upper culmination is its highest daily crossing of the local meridian.
The calculation compares local sidereal time with object right ascension at each midnight of the year.
These quantities describe Earth's rotation relative to the stars and an object's celestial longitude.
The result therefore depends on the supplied longitude and time zone.
It is a seasonal indication, not a complete forecast.
It does not yet consider twilight, Moon, weather, refraction, or local horizon.
Civil time and its seasonal changes can also shift the result by about one day.

These two dates are never merged.
They can differ by several weeks for an object far from the ecliptic, the apparent path of the Sun.
**Opposition** is reserved for Solar System bodies where that physical configuration applies.
No Messier object or variable star currently receives an opposition date.

## Meaning of the field of view

Users choose both horizontal boundaries, without having to calculate or supply the centre.
GNU Astrolist calculates it as follows:

- Horizontal width: distance from `--az-min` to `--az-max`, from north towards east.
- Horizontal centre: exact midpoint between those boundaries.
- Vertical centre: `(minimum altitude + maximum altitude) ÷ 2`.
- Vertical field height: `maximum altitude - minimum altitude`.

The vertical field starts at `--min-altitude` and ends at `--max-altitude`, **90° by default**.
With `--az-min 15 --az-max 180 --min-altitude 20`, the centre is at azimuth `97.5°`, altitude `55°`.
Horizontal width is `165°`; vertical height is `70°`.

Boundaries can cross north: `--az-min 350 --az-max 15` gives a `25°` field centred on `2.5°`.
For the whole horizon, use `--az-min 0 --az-max 360`.

Both chosen boundaries always determine the horizontal centre.
To move the vertical centre, use advanced option `--alt-center`, only without an explicit `--max-altitude`.
The old name `--fov-v` remains an alias for `--min-altitude`, preserving early prototype commands.

For a telescope that avoids the zenith, choose, for example, a **20° to 80°** zone:

```powershell
gnu-astrolist --date 2026-11-17 --time-range 21:00-22:00 --lat 45 --lon 0 --az-min 0 --az-max 360 --min-altitude 20 --max-altitude 80 --objects messier --offline --limit 20
```

The centre is then 50°, without moving the lower boundary of 20°.
Both boundaries are inclusive and must satisfy `0 ≤ minimum ≤ maximum ≤ 90`.
Non-finite values and an explicit `--max-altitude`/`--alt-center` combination are rejected before network access, cache use, or export.
Without a new ceiling, the old advanced centre keeps its behaviour.

An object is retained if it is in the Alt/Az field at at least one sampled instant.
`--sample-minutes` adjusts the step.
An object can therefore exceed the ceiling at other times, including displayed start/end times.
This filter guarantees neither an entire exposure nor telescope control. The satellite step remains separate.
See the [illustrated ceiling tutorial](TUTORIEL.en.md#choose-a-maximum-altitude).

## Main options

This translated reference explains the options. Actual command names and French interface output remain unchanged.

```text
--date YYYY-MM-DD            Local start date
--time-range HH:MM-HH:MM      Local time interval
--timezone ZONE              IANA time zone (default: UTC)
--lat / --lon                Geographic coordinates in degrees
--elevation-m M              Site elevation
--az-min DEG                 Starting azimuth boundary
--az-max DEG                 Ending azimuth boundary
--min-altitude DEG           Minimum altitude; --fov-v is an alias
--max-altitude DEG           Maximum altitude (default: 90°)
--alt-center DEG             Optional advanced vertical centre override
--objects CATALOGUE [...]    variable_stars, messier, caldwell, ngc, bayer, flamsteed, asteroids, comets
                            satellites, debris
--asteroids-file JSON        Replace bundled orbits with a local SBDB response
--comets-file FILE           Replace comet orbits with a local MPC file
--cbat-file CSV              Add locally transcribed, dated CBAT/ICQ observations
--satellite-elements-file F  Local GP CSV/JSON elements, optionally gzip
--satcat-file F              Local SATCAT metadata
--unoosa-file CSV            Local UN register excerpts in the documented format
--satellite-step-seconds S   Satellite step in seconds (default: 5)
--satellite-max-epoch-hours H Maximum EPOCH difference (default: 168 hours)
--satellite-optical-only     Simultaneous field + illumination + solar-altitude filter
--satellite-max-sun-altitude DEG  Solar ceiling for the optical filter (default: -6)
--update-catalogs MODE       never (default), if-stale, or force; --offline takes priority
--catalog-age SOURCE=HOURS   Delay per catalogue or provider; repeatable
--catalog-max-age-hours H    Shared delay for all catalogues
--catalog-cache-dir FOLDER   Cache of validated copies on the computer
--catalog-config JSON       Optional local update configuration
--max-magnitude MAG         V or total comet threshold; default 8 for GCVS, none otherwise
--all-magnitudes             Disable the selected catalogue's limit
--sample-minutes MIN         Search step (default: 10)
--limit N                    Truncate display only, after sorting
--offline                    Disable weather and network IERS updates
--details                    Show full size and magnitude provenance
--output-txt FILE            Save the complete report as UTF-8 text
--output-pdf FILE            Create a formatted 8.5 × 11 inch Letter PDF
--seestar-path FOLDER        Check Seestar acquisitions read-only
```

`gnu-astrolist --help` gives the current list.
The engine processes catalogues in blocks to control memory.
It rejects configurations exceeding 2,000 sampled instants for fixed objects and small bodies; satellites have the separate limit described below.

## What supports the architecture?

The architecture deliberately separates five responsibilities: argument parsing, civil time, catalogue loading, astronomical calculation, and rendering.
Rendering means presenting calculated results.
This separation makes each part testable. It allows new catalogues or output formats without rewriting the engine.

Fixed positions use catalogue ICRS/J2000 coordinates, a celestial reference frame and epoch.
Astropy performs the [transformation to horizontal `AltAz` coordinates](https://docs.astropy.org/en/stable/coordinates/index.html) for a specific site and instant.
The calculation is vectorised: all preselected stars are transformed for all sampled instants in one operation.

Asteroids use a separate orbital engine, described in the [asteroid guide](ASTEROIDS.en.md), then share the same output renderers.

The package uses a `src/` layout, `pyproject.toml`, and a `console_scripts` entry point.
These follow the [Python Packaging Authority guide](https://packaging.python.org/en/latest/guides/creating-command-line-tools/).
An entry point makes the program available as a terminal command.

## Known prototype limits

- For variable stars, displayed magnitude is the GCVS **published historical maximum brightness**, not predicted brightness for the selected date.
- Messier objects prefer valid SIMBAD dimensions and V magnitudes, then OpenNGC fallback values. Some dimensions exist in neither source. M102 is identified as NGC 5866.
- Only entries whose primary band is `V` are included in the GCVS selection. GCVS groups visual, photovisual, and Johnson V measurements under this code.
- Selection uses discrete samples. An object crossing a small field quickly between samples can be missed. To reduce the step, lower `--sample-minutes`.
- Object selection applies no atmospheric refraction, obstacles, twilight, light pollution, or real instrument limits. Weather summaries are informative and do not change selection.
- The Moon summary applies only the fixed standard refraction described above. It does not model local atmospheric conditions.
- Stars are treated as fixed ICRS positions from J2000 coordinates. The prototype does not apply proper motion, the slow change in stellar position.
- Bundled GCVS data come from the version published by VizieR. VSX is a more current live database, but network integration is outside this first version's scope.

## Tests and quality

To reproduce development/release versions, use the [four hashed lock files](../requirements/README.en.md) in an environment without system packages.
A lock file records exact tool versions and integrity hashes.
See [ECC-D](LIVRAISON_REPRODUCTIBLE.en.md) for tested versions, reconstruction, and the release inventory.

Settings are checked before updates, weather requests, and exports.
NaN/infinity, unrepresentable steps, and exceeded budgets produce a command error.
Limits are 2,000 instants for fixed objects/small bodies and 20,000 for satellites. `--limit` does not reduce them.
Ground-site elevation must be between −1,000 and 10,000 m.
See the [ECC-C parameter guide](PARAMETRES.en.md) and illustrated tutorial.

1. Install development dependencies:

   ```bash
   python -m pip install -e .[dev]
   ```

2. Run the tests:

   ```bash
   pytest
   ```

3. Run the code checker:

   ```bash
   ruff check .
   ```

Expected result: passing checks or explicit failures to investigate.
These instructions are not evidence of a new test run during documentation migration.

## Data and licences

Code is distributed under GNU GPL version 3 or later.
GCVS data remain attributed to their authors and the VizieR service.
The OpenNGC-derived Messier catalogue remains under `CC BY-SA 4.0`.
These data are not relicensed under the software's GPL.
The SIMBAD cache remains attributed to CDS and is not placed under GPL.
See [`CATALOG_SOURCE.md`](../src/gnu_astrolist/data/CATALOG_SOURCE.md), [`MESSIER_SOURCE.md`](../src/gnu_astrolist/data/MESSIER_SOURCE.md), and [`SIMBAD_SOURCE.md`](../src/gnu_astrolist/data/SIMBAD_SOURCE.md).
Online forecasts remain attributed to Open-Meteo and 7Timer!.
Their documentation linked above describes sources and terms of use.
Original legal texts and data notices remain unchanged.

## Contribute

Contributions are welcome.
See the [contribution guide](../CONTRIBUTING.en.md), [roadmap](../ROADMAP.en.md), and [code of conduct](../CODE_OF_CONDUCT.en.md).

Approved post-audit improvements are labelled **ECC-A to ECC-I** in the roadmap and use ECC methods.
They were completed in the branch described in this history. Review and merges remain separate operations.
See the [ECC method](DEVELOPPEMENT_ECC.en.md).

The development framework is described in [AGENTS.md](../AGENTS.en.md), [installation](../INSTALL.en.md), and the [documentation index](README.en.md).
Also see [governance](../GOVERNANCE.en.md), [DCO](../DCO.md), [privacy](../PRIVACY.en.md), [security](../SECURITY.en.md), and [licence notice](../LICENSE-NOTICE.en.md).

The [illustrated tutorial](TUTORIEL.en.md) describes the Caldwell path and local checks.
The owner authorised publication of the plan and ECC-D to ECC-I work on their branch.
Code work stayed in local copies.
Merges nº 10 → nº 11 → nº 12 were subsequently explicitly authorised, with green checks before each merge.
No GitHub setting changed.

[ECC-E checks](QUALITE.en.md) measure line and branch coverage, progressively check types, and scan for secrets and vulnerable dependencies.
Coverage shows which code the tests execute; it does not prove scientific correctness.

ECC-G separates the [application service and reports](APPLICATION.en.md).
It restores IERS settings on exit and preserves existing commands.
IERS provides Earth-orientation information used in calculations.

ECC-H adds [frozen satellite references](SCIENCE_SATELLITE_REFERENCES.en.md) and [reproducible time/memory measurements](PERFORMANCES.en.md).

ECC-I specifies [privacy](../PRIVACY.en.md), attribution, [release procedure](RELEASE.en.md), and [observed governance](GOUVERNANCE_VERIFIEE.en.md).

ECC-F coordinates updates through a lock, which prevents competing operations from running together.
[Cache retention](CACHE.en.md) can be simulated with `gnu-astrolist-cache --cache-dir local/catalog-cache --keep 2`.
`--apply` explicitly performs removal. Seestar archives are protected.

Historical ECC-D to ECC-I validation: 716 passing local tests, 90.34% coverage, and five green GitHub checks on `a3804fe`.
See [PR nº 12](https://github.com/steveprudhomme/gnuastrolist/pull/12).
Python 3.11 minimum, four audited lock files, and no real Seestar archive used.

The integration path into `main` followed PR nº 9 (ECC-A), nº 10 (ECC-B), nº 11 (ECC-C), then nº 12 (ECC-D to ECC-I).
Checks were verified on each new base and on `main` after integration.
See the [roadmap](../ROADMAP.en.md).
These are historical records, not new executions or current remote checks during this documentary work.

## Release versioning

The project uses SemVer, a three-part version numbering system:

- Fixed bug → patch release.
- Compatible improvement or new feature → minor release.
- Compatibility break → major release.

[Change fragments](../changes/README.en.md) retain categories and feed release notes.
The highest level applies once per release.

```powershell
python -B scripts/versioning.py check
python -B scripts/versioning.py preview
```

Run these commands from the source tree.
The documented preview proposes 0.12.0 for pending changes without changing the current version, 0.11.0.
Synchronised preparation is explicit. Creating a tag or GitHub Release remains a separate action.
See the [versioning guide](VERSIONNAGE.en.md).
