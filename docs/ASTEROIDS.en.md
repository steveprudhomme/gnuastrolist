# Prepare an asteroid observation

[Version française](ASTEROIDS.md)

`--objects asteroids` uses the first 1,000 numbered asteroids in the bundled JPL copy.
Orbits and names are local. No download is needed during calculation.
Combine this catalogue with `messier`, `caldwell`, `ngc`, `bayer`, `flamsteed`, and `variable_stars`.

1. Create `local` in the project folder.
2. Run this example:

```powershell
.venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects asteroids messier --max-magnitude 10 --offline --limit 20 --output-txt local/asteroides.txt --output-pdf local/asteroides.pdf
```

Expected result: reports remain on the computer.
Optional `--seestar-path "E:\MyWorks"` reads archive names and metadata only, without writing.
An existing archive does not mean an asteroid remains at the same sky position.

## What the program calculates

At each time sample, the engine solves Kepler's equation using Astropy's solar gravitational parameter.
It propagates osculating elements with a two-body model in TDB, a dynamical time scale.
Osculating elements describe an orbit at a specified instant.
The engine converts J2000 ecliptic coordinates to J2000 equatorial coordinates.
It then uses Earth/Sun positions from Astropy's built-in model.
It applies iterative light-time correction and transforms coordinates to the observing site.
Altitudes are topocentric: measured from that site, without atmospheric refraction.
The rotation uses a constant J2000 obliquity of 23.439291111°.

Visual magnitude estimates use Bowell's exponential H-G form (1989).
Magnitude expresses brightness; smaller numbers mean brighter objects.
The model uses heliocentric and observer distances and phase angle:

```text
V ≈ H + 5 log10(r Δ) − 2,5 log10((1−G) Φ1 + G Φ2)
Φ1 = exp(−3,33 tan(α/2)^0,63)
Φ2 = exp(−1,87 tan(α/2)^1,22)
```

This formula retains the French decimal commas of the source document.
The model predicts neither rotation, atmospheric extinction, nor specific physical changes.
When G is missing, it assumes G=0.15. `--details` shows this assumption.
When H is missing, the program invents no magnitude.
Without a V limit, the object remains eligible. With a requested limit, it is excluded.
`--all-magnitudes` disables the filter.

The **≈** symbol distinguishes estimates from published magnitudes in other catalogues.
Sorting uses the brightest magnitude among samples inside the field.
**Instant V estimée (local)** identifies that sample; it means “estimated V time, local”.
With a V limit, position and brightness must both qualify at the same instant.
A passage between samples can be missed.
For a fast object, reduce `--sample-minutes`.
The internal record's RA/Dec coordinates are topocentric GCRS at that instant, not fixed ICRS coordinates.
RA/Dec describes right ascension and declination. GCRS and ICRS are astronomical reference systems.

## Time limits and accuracy

Dates must remain **within ±365 days of each orbital epoch**, and within 1900–2100 for the built-in planetary model.
An epoch is the reference date of orbital elements.
This copy's epoch is **9 June 2026 at 00:00 TDB**.
Its accepted interval therefore runs from 9 June 2025 to 9 June 2027 in TDB.
The command line converts local times: take care near these boundaries.
If an orbit is outdated, calculation explicitly fails before exports.

This boundary is an operating precaution, **not an accuracy guarantee**.
The model ignores planetary perturbations, orbital uncertainties, and non-gravitational effects.
A planetary encounter can invalidate the approximation even near the epoch.
For precise pointing, near-Earth objects, and close approaches, check JPL Horizons.
The software calculates no impact risk.

Asteroid altitude crossings are interpolated only within the requested interval.
An empty cell does not mean “always above”.
Seasonal visibility, maximum solar separation, and opposition dates remain empty.
Fixed-object formulas are not applied to asteroids.

## Update or extend with a local file

1. Prepare a SBDB Query 1.0 JSON response using the fields in the [source notice](../src/gnu_astrolist/data/ASTEROID_SOURCE.md).
2. Add these options:

```text
--objects asteroids --asteroids-file local/orbites-sbdb.json
```

This file **replaces** the bundled selection. The program never modifies it.
It can contain more numbered objects or newer elements.
All orbits must be valid throughout the requested interval.
An error or duplicate causes rejection of the entire file.
Comets, unnumbered objects, open orbits, and other formats are unsupported.
The report shows the count and epochs of the actual file used.
The retrieval date remains unknown if `astrolist_retrieved_on` is absent.

## Reproducible independent comparison

Tests reuse six public JPL Horizons samples: Ceres (1), Vesta (4), and Eros (433).
Their UTC Julian dates are 2461362.583333333 and 2461362.625: 18 November 2026 at 02:00 and 03:00 UTC.
Geodetic site: longitude −73.68°, latitude 45.57°, altitude 0 km; centre `coord@399`; airless elevation `APPARENT=AIRLESS`.
The [reference file](../tests/data/asteroid_horizons.json) retains parameters, extracted values, date, and hashes of raw responses.
`COMMAND='1;'`, `'4;'`, or `'433;'` distinguishes asteroids from planets.
Other settings: `CSV_FORMAT=YES`, `CAL_FORMAT=JD`, quantities `4,9,20`; Horizons API 1.3. These are public JPL data.

With Astropy 7.2, the largest angular difference across the six positions is below **13.2 arcseconds**.
The magnitude difference is below **0.001**.
Regression thresholds are 20″ and 0.01 magnitude, allowing differences in Earth tables and Astropy versions.
These few cases validate neither every orbit nor the whole date interval.
These tests make no network calls.

References: [SBDB Query](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html),
[Horizons](https://ssd-api.jpl.nasa.gov/doc/horizons.html),
[SSD propagation warnings](https://ssd.jpl.nasa.gov/faq.html),
[H-G model and Bowell reference in sbpy](https://sbpy.readthedocs.io/en/latest/api/sbpy.photometry.HG.html),
[Astropy body positions](https://docs.astropy.org/en/stable/api/astropy.coordinates.get_body_barycentric.html).
