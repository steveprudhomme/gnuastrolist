# Comets: MPC and CBAT observations

[Version française](COMETS.md)

The `comets` catalogue loads orbits from the Minor Planet Center (MPC).
The bundled file contains 958 comet entries after excluding 15 A/ objects.
The [source notice](../src/gnu_astrolist/data/COMET_SOURCE.md) retains rights, units, date, hash, and reconstruction method.

1. Create `local` in the project folder.
2. Run this example:

```powershell
.venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects comets asteroids --max-magnitude 18 --offline --limit 20 --output-txt local/cometes.txt --output-pdf local/cometes.pdf
```

Comets can be combined with all other catalogues.
The same numeric threshold applies to **estimated total comet magnitude** and V for other objects, using published maxima for GCVS.
Magnitude measures brightness; smaller numbers mean brighter objects. V is a visual photometric band.
This is not a conversion between bands. Report labels and values explain the distinction.
`--all-magnitudes` disables the filter. An unknown magnitude remains unknown.

## Position and brightness

The engine solves Kepler's universal variables from perihelion, the closest point to the Sun.
It uses Stumpff functions and monotonic bracketing for ellipses, parabolas, and hyperbolas: three possible orbit shapes.
Analytical tests include an exact parabola and continuity near eccentricity e=1.
The current MPC copy contains ellipses and hyperbolas.
Sun and Earth positions use Astropy's built-in model.
Light-time correction, site position, and Alt/Az transformations are shared with asteroids.
Alt/Az means altitude above the horizon and azimuth, the horizontal direction.
The calculated record's RA/Dec coordinates use GCRS at the selected instant.
RA/Dec means right ascension and declination; GCRS is their reference system here.

Total magnitude estimates use MPC file parameters:
`m ≈ H + 5 log10(Δ) + 2,5 k log10(r)`, with distances in AU, astronomical units.
The formula keeps the source's decimal comma: `2,5` means 2.5.
Here k is the file's cometary exponent, hence the factor 2.5.
This is neither the asteroid H-G model nor a V measurement.
Missing H or k produces an unknown magnitude.
The model ignores outbursts, fragmentation, the tail, outgassing, extinction, and planetary perturbations.
For precise pointing, check Horizons.
The model does not predict whether a nucleus remains active or intact.

Field and magnitude filters apply to the **same sample**.
The displayed local time corresponds to the brightest accepted value inside the field.
A passage between samples can be missed.
For a fast object, reduce the time step.
Altitude crossings are searched only within the requested interval.
Seasonal and opposition dates are not calculated for comets.

An MPC epoch must lie within ±365 days of the entire interval; the planetary model covers 1900–2100.
An epoch is the reference date of orbital elements.
Orbits with missing or outdated epochs are excluded **with the count reported**. No epoch is invented.
If no orbit is usable, the program refuses calculation.
This boundary does not guarantee accuracy.
Downloading again does not make an old epoch recent.

## Update or use a local orbital file

1. Remove `--offline` to permit a connection.
2. Add `--update-catalogs if-stale --catalog-age comets=24` for a startup check.

See [settings for all catalogues](CATALOG_UPDATES.en.md).
`--comets-file local/CometEls.txt`, or a `.gz` file, replaces the orbital copy with a local MPC file.
This option takes priority over comet cache updates.
The supplied file is never modified.

## Local CBAT/ICQ observations

`--cbat-file local/cbat.csv` adds supplementary observations.
This documented local transcription is **not an official CBAT export format**.
Required header:

```csv
designation,observed_at,magnitude,band,observer,reference,url
```

- `designation`: full identifier, such as `C/2023 A3`, `161P`, or `73P-B`.
- `observed_at`: ISO 8601 date and time with a time zone, preferably UTC ending in `Z`.
- `magnitude`, `band`: finite observed value and original band; no V conversion.
- `observer`, `reference`, `url`: attribution, measurement reference, and public CBAT/ICQ/Harvard URL.
  A supplied URL is not proof of authenticity.
  The program retains it without contacting it or verifying the observation remotely.

All fields are required. Exact duplicates and dates without time zones are rejected.
Each comet shows its latest observation **at or before the start of the interval** in a separate field.
That field includes UTC date, band, and provenance.
It changes neither the filter nor the calculated magnitude.
There is no automatic observation age limit: always read the date.
Fragments remain distinct. Shared names alone, such as ATLAS or PANSTARRS, never merge objects.
Read-only Seestar matching follows the same rule.
`C_2023_A3` and `C/2023 A3` are explicitly matched.

The CBAT/ICQ site could not be read during this work, so the package includes no real CBAT measurement.
No automatic CBAT connection is promised.
Respect rights applying to circular extracts.
Do not publish your CSV without permission.
Tests and the tutorial diagram are synthetic.

## Independent references

[Four fixed JPL Horizons positions](../tests/data/comet_horizons.json) cover 67P and C/2023 A3.
Dates: 18 November 2026, 02:00 and 03:00 UTC; site: Laval, altitude 0.
Queries, hashes, and numeric values are retained; elevation excludes refraction.
With Astropy 7.2, angular differences are below 10″.
The test does not require photometric agreement: MPC/JPL parameters sometimes differ, especially for 67P.
These cases do not validate every comet.
Ordinary tests contact no service.

References: [MPC format](https://docs.minorplanetcenter.net/mpc-ops-docs/orbits/comet-orbit-format/),
[Skyfield two-body orbits and precautions](https://rhodesmill.org/skyfield/kepler-orbits.html),
[Horizons API](https://ssd-api.jpl.nasa.gov/doc/horizons.html).
