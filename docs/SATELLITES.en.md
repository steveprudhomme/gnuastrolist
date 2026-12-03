# Artificial satellites, debris, COSPAR, SATCAT, and UNOOSA

[Version française](SATELLITES.md)

`--objects satellites` selects payloads marked PAY in SATCAT.
`--objects debris` selects debris marked DEB and rocket bodies marked R/B.
These choices can be combined with each other and with other catalogues.
The bundled copy is partial: 737 GP elements and 1,873 SATCAT records from CelesTrak groups `visual` and `cosmos-2251-debris`.
See the [source notice](../src/gnu_astrolist/data/SPACE_OBJECT_SOURCE.md).

**GP elements** are orbital numbers used to calculate motion.
**SATCAT** supplies descriptive satellite records. **COSPAR** is an international object identifier.
**UNOOSA** is the United Nations office associated with the administrative register described below.

1. Create `local` in the project folder on the computer.
2. Run this example:

   ```powershell
   .venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-21:20 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects satellites debris --satellite-step-seconds 5 --offline --limit 5 --output-txt local/satellites.txt --output-pdf local/satellites.pdf
   ```

Expected result: the command searches the selected interval and writes reports if the supplied orbital elements meet the age requirements below.
It does not guarantee a non-empty list. Adapt the example date and site for a real session.

## Three identities, three roles

| Source or identifier | Role in the program |
| --- | --- |
| COSPAR, for example `1998-067A` | International identifier: year, launch, piece. It is not a position catalogue. |
| SATCAT/NORAD, for example `25544` | Stable numeric identifier and descriptive record: type, dates, coded owner. Up to nine digits are retained. |
| United Nations Register of Objects Launched into Outer Space | Administrative registration information, imported locally by COSPAR. No SGP4 elements are inferred from it. |

Full identifiers appear in result names. Pieces and fragments remain distinct.
A debris family or stage name does not merge its different records.
The SATCAT owner code is not treated as the UN state of registry.

## Passage calculations

The loader reads CelesTrak GP CSV or an OMM JSON list, with or without gzip compression.
CSV stores tabular text; JSON stores structured text. OMM describes orbit information.
Required conventions are UTC, TEME, SGP4, and centre EARTH.
UTC identifies the time scale. TEME and ITRS are coordinate reference frames used in this calculation.
SGP4 is the model used to predict orbital motion from these elements.
The loader accepts omitted conventions as documented by CelesTrak and rejects other explicit values.
It validates fields, identities, finite numbers, and duplicates.
This interface does not import older fixed-column TLE records.

The `sgp4` dependency propagates the elements, meaning it calculates their evolution in time.
Astropy transforms TEME to ITRS, subtracts the site's position, then transforms the topocentric ray to Alt/Az.
**Topocentric** means relative to the observer's site. Alt/Az gives altitude above the horizon and azimuth around it.
The method avoids adding geocentric aberration that is inappropriate for the local ray.
Altitudes are geometric, without atmospheric refraction, the bending of light through air.
An SGP4 error is reported with its NORAD number and code. It does not become a valid prediction.

By default, elements must be within **±168 hours** of the whole requested interval.
`--satellite-max-epoch-hours` sets this limit. It does not guarantee accuracy, especially after a manoeuvre or near re-entry.
Elements too far from the interval are excluded with reasons.
Missing records, unrequested types, non-Earth/docked objects, and already reported re-entries are also excluded with reasons.
If no selected elements are recent enough, the program requests an update.

The satellite time step is **5 seconds** by default, adjustable with `--satellite-step-seconds`.
Other catalogues retain `--sample-minutes`.
A 20,000-sample limit protects memory. If needed, shorten the interval or increase the step.
A fast passage between samples can be missed.
For each object, the report keeps the highest accepted sample in the field, its local time, distance, and illumination conditions.
First/last presence times are samples, not guaranteed boundaries of a continuous passage.
Seasonal/opposition dates are not calculated.

## Geometric presence and optical observation

### Coordinates at the retained instant

After `Instant position (local)`, screen, TXT, and PDF outputs show these French labels:

- **Azimut à cet instant**: direction from north towards east; 0° north, 90° east, 180° south, 270° west.
- **Hauteur à cet instant**: angle above the horizon; 0° at the horizon, 90° at the zenith, directly overhead.

Both values come directly from topocentric Alt/Az coordinates calculated by the SGP4/Astropy chain described above.
They use the same sample as the retained maximum.
These are geometric altitudes without refraction, displayed to two decimal places.
That display does not guarantee two-decimal accuracy.
No new catalogue or measurement set is added.
Orbital sources, retrieval dates, licences, and data reconstruction remain those in the [existing notice](../src/gnu_astrolist/data/SPACE_OBJECT_SOURCE.md).

The retained point meets the field constraint and, if requested, the optical filter.
It can therefore differ from the full passage's highest point.
It is neither the start position nor the end position of the interval.
Missing coordinates remain dashes. Fixed objects in mixed selections receive no invented value.

These coordinates help choose a photographic direction at the stated time.
The satellite moves: one passage point provides no tracking trajectory, exposure duration, or Seestar command.
For a real session, use recent elements and check your equipment's tracking capabilities.
First/last field samples can surround several passages. They do not guarantee a continuous window.

By default, being in the field is enough. A satellite can be in shadow and invisible.
Add `--satellite-optical-only` to require field presence, sunlight, and a Sun below −6° at the site at the same sample.
`--satellite-max-sun-altitude` sets the last threshold.

Earth's shadow is an approximate cylinder, without penumbra, the partially shaded region.
These conditions predict neither brightness, orientation, specular flashes, weather, nor detection.
No optical magnitude is provided: an explicit `--max-magnitude` therefore excludes these objects.
In a mixed selection, remove this threshold or use `--all-magnitudes` to retain them.
Radar cross-section RCS is not converted to V-band brightness.
These calculations are not for collision assessment or navigation.

## Local files and UN register

Optional settings are:

```text
--satellite-elements-file local/gp.csv
--satcat-file local/satcat.csv
--unoosa-file local/registre-onu.csv
```

A GP file can also be an OMM JSON list or a `.gz` copy.
SATCAT accepts its official CSV, a JSON list, or the documented local container.
An explicit orbital or SATCAT file disables CelesTrak updates for that command, preserving the supplied copy's use.
NORAD identities must match. COSPAR identifiers present on both sides must agree.
Files are never changed. Supplying GP and SATCAT together allows broader coverage.

UNOOSA import is a local transcription, **with no claim of an official export format**.
Required columns:

```csv
cospar_id,state_of_registry,registration_document,source_url,retrieved_on
```

Optional columns: `object_name`, `registration_date`, `norad_id`.
Dates use ISO 8601; `retrieved_on` uses YYYY-MM-DD.
An official UNOOSA/UN URL and a document reference are required.
They are retained without remote retrieval or authentication of the excerpt.
NORAD/COSPAR contradictions and duplicates are rejected.
Several distinct documents can describe one object.
A designation shared by several SATCAT records leaves the join undetermined.
A **join** connects records through a shared identifier.

Administrative excerpts replace neither orbital elements nor SATCAT records.
An absent register or missing match means **unknown status**.
No real UNOOSA record is bundled because its index refused automated access.
Test examples are synthetic.
Respect the conditions of the data you supply. The software does not publish these excerpts.

Seestar uses `NORAD25544`, `SATCAT25544`, or `1998-067A`, possibly preceded by COSPAR, as an explicit identity.
A bare number and a shared common name are not treated as a target identity.
Acquisitions remain read-only.

## Updates and CelesTrak policy

Add `--update-catalogs if-stale --catalog-age satellites=6` for a startup check.
To allow connections, remove `--offline`.
The two selections share a GP/SATCAT generation and their shortest applicable delays.
`--catalog-age debris=6`, `gp=6`, and `celestrak=6` are also recognised.
`--catalog-age satcat=24` controls administrative SATCAT freshness.

The provider restricts use.
The program enforces **at least 2 hours between GP requests** and **24 hours for SATCAT**, even with `force`.
Shorter requests are raised to these minimums, which appear in notes.
CSV downloads are compressed, sequential, and without redirects.
SATCAT is reused when only GP needs renewal.

Any HTTP status other than 200 immediately stops use of the provider.
A 4xx block or redirect is saved in the cache's `celestrak-state.json`.
Before manually deleting this file to reset the state, examine the cause.
Other failures impose at least a 15-minute pause.
Do not delete this state to retry in a loop.
The previous valid copy remains available. `--offline` and `never` create neither state nor connection.
The cache stays on the computer. Seestar protections apply before any write.

See the [shared settings](CATALOG_UPDATES.en.md) and [CelesTrak policy](https://celestrak.org/usage-policy.php).

## Scientific checks

Tests compare TEME vectors with published Vallado cases distributed with SGP4.
They check topocentric geometry, extended identifiers, boundaries, SGP4 errors, and simultaneous filters.
They do not constitute observational validation of the entire selection.
Network tests simulate responses. A global safeguard now forbids real connections in pytest.

References: [SGP4](https://pypi.org/project/sgp4/),
[Astropy satellite example](https://docs.astropy.org/en/stable/coordinates/satellites.html),
[SATCAT formats](https://celestrak.org/satcat/satcat-format.php),
[UNOOSA register](https://www.unoosa.org/oosa/en/spaceobjectregister/resources/index.html).
