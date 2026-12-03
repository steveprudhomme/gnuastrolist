# ECC-H — Calculated satellite references

[Version française](SCIENCE_SATELLITE_REFERENCES.md)

These references are **calculations**, not observations.
They compare complete topocentric transformations: positions expressed relative to the observing site.
They do not measure the actual error of a TLE orbit or a telescope's accuracy.
A TLE is a two-line orbital element record.

![Explanatory synthetic diagram of the two independent calculation chains](images/ecc-h-reference.svg)

The diagram uses French labels. In the reference chain, Skyfield calculates satellite positions and subtracts the observing site.
In the tested chain, SGP4 and Astropy perform coordinate transformations and site subtraction.
Both chains use the same orbital and Earth-orientation inputs. They compare altitude, azimuth, and distance without using observed positions.

## Sources, licences, and acquisition

Local extraction and verification of official pages: **17 November 2026**.
This date identifies our extraction, not the data's first publication.

| Input | Pinned provenance | Terms and attribution |
| --- | --- | --- |
| Four verification TLEs | `sgp4 2.25`, file `sgp4/SGP4-VER.TLE` | MIT, © 2012–2016 Brandon Rhodes; full text [retained](../tests/data/satellite_reference_sgp4_LICENSE.txt) |
| C04 Earth rotation | `astropy-iers-data 0.2025.12.22.0.40.30`, `data/eopc04.1962-now` | BSD-3-Clause distribution, © 2023 Astropy Developers; [complete notice](../tests/data/satellite_reference_iers_LICENSE.txt). Data produced by IERS/EOP Product Centre, Observatoire de Paris; their attribution is retained. No new GPL licence is assigned to source data. |
| Sites | Greenwich 51.4779°/0°/46 m; equatorial grid 0°/0°/0 m; Sydney urban example −33.8688°/151.2093°/0 m | Public example parameters, without a home address or claimed geodetic measurement. The chosen heights define the calculation. |

Selected TLEs are NORAD **5, 6251, 8195, 14128**.
They cover near-Earth, eccentric, resonant, and almost geosynchronous orbits.
Names, times, and TLE numbers are those from the package.
Only the 69 TLE columns are retained, without the verification ranges added by Vallado after line 2.

Primary sources consulted:
[SGP4 2.25 and Vallado origin](https://pypi.org/project/sgp4/2.25/),
[Skyfield satellite guide](https://rhodesmill.org/skyfield/earth-satellites.html),
[Skyfield time](https://rhodesmill.org/skyfield/time.html),
[Skyfield polar motion](https://rhodesmill.org/skyfield/accuracy-efficiency.html),
[official C04 format](https://hpiers.obspm.fr/eoppc/eop/eopc04/readme),
[IERS package licence](https://github.com/astropy/astropy-iers-data/blob/main/LICENSE.rst),
[Astropy satellite transformation](https://docs.astropy.org/en/stable/coordinates/satellites.html).
The current C04 page may describe a later revision.
Reconstruction uses only the package version and fingerprints below.

Source SHA-256 values **byte for byte**, checked by the generator:
SHA-256 is a calculated fingerprint used to check file content.

```text
SGP4-VER.TLE
d246d1d9d768ace445a38a965713fa9ba52d80fd8a41a0502ff83d7acffe2881
eopc04.1962-now
d7c84f0357d6b60f99884ccb8bb6efd8ca1c6415d684383bf2dc58951dee14c0
satellite_reference.json (sortie LF UTF-8)
68c9739fc51dd19e3a880cc1646dcf8f99f770bb320d99405557870ede00046a
```

The retained French label “sortie LF UTF-8” identifies output using LF line endings and UTF-8 encoding.

## Independence and conventions

The generator imports neither Astropy nor GNU Astrolist.
Skyfield 1.54 performs SGP4 → celestial frame → WGS84 site subtraction → Alt/Az.
Alt/Az means altitude above the horizon and azimuth, the horizontal direction.
The tested engine performs SGP4 → TEME → Astropy ITRS → site subtraction → Astropy AltAz.
TEME and ITRS are coordinate frames; ITRS rotates with Earth.
SGP4 2.25 remains shared; its vectors are already compared with `tcppver.out` in `tests/test_satellites.py`.
This new comparison therefore does not constitute a second independent SGP4 propagator, which calculates orbital motion.

Earth-rotation inputs are shared; their transformations are not.
The generator directly reads four C04 columns: UTC MJD, xp and yp in arcseconds, and UT1−UTC in seconds.
MJD is a day-count time representation; xp/yp describe polar motion. UT1 describes Earth's rotation; UTC is the civil time reference.
It retains rows around the epochs in the fixture, the fixed test-data file.
An epoch is an orbital reference time.
Skyfield linearly interpolates these values and receives ΔT = TT−UTC−(UT1−UTC).
TT is terrestrial time, another astronomical time scale.
The test temporarily builds an IERS table from these same numbers, then restores the context on exit.
This avoids confusing a bundled-table difference with a transformation error.
Disjoint intervals between years are never queried.

UTC defines instants; Skyfield's leap seconds are bundled.
Leap seconds keep civil time aligned with Earth's rotation.
SGP4 uses its default WGS72 constants; the site uses its WGS84 ellipsoid, a model of Earth's shape.
Longitude is positive eastwards; latitude is geodetic; ellipsoidal height is in metres.
Azimuth runs north through east, modulo 360°; altitude is geometric; topocentric distance is in kilometres.
No refraction, light-travel time, terrain, or weather correction is applied.
The celestial offsets dX/dY are not used by these TEME transformations. Magnitude, a brightness measure, remains unknown.

The fixture contains 36 positions: four TLEs × three sites × three instants.
Instants are the Skyfield epoch converted to UTC datetime at microsecond precision, +30 min, and +90 min.
Two additional positions bracket a geometric rise of NORAD 6251 at Greenwich.
The independent search uses one-minute steps over 24 h, then 30 bisections, with instants at −2/+2 s.
A bisection repeatedly halves the search interval.
These are not observed pass boundaries.

## Criteria and results

Criteria set before the first numeric comparison: **1 arcsecond of spherical separation and 0.01 km of distance**.
Spherical separation measures the angle between directions on the sky.
These are acceptance thresholds for offline geometric conversion, not scientific uncertainty of the orbit.
One arcsecond represents about 11 m at 2,250 km; 10 m is the corresponding radial budget.
These budgets are much smaller than possible kilometre-scale TLE errors.
They still allow margin for TEME/rotation conventions and time rounding between versions.
The same EOP inputs allow a much more precise check here than this requirement.
EOP means Earth-orientation parameters.
Spherical separation correctly handles 0/360° and the zenith, directly overhead; a simple azimuth difference would not.

Under Python 3.13.6, Astropy 7.2.0 / NumPy 2.4.0: maximum separation **0.0000776″**, maximum distance difference **0.000000945 km**.
Thresholds were not widened.
The bracketed rise gives −0.07197257° at `2006-06-25T20:16:35.878096Z`, then +0.07168490° four seconds later.
A public-API test checks inclusion after crossing, the selected instant, and missing magnitude.
An API is a programming interface.
A window entirely before that crossing is not selected.

This does not validate shadows, illumination, photometry, every real orbit, or all passes between samples.
Photometry concerns brightness measurements.
A step of several seconds can miss a brief pass.
The frozen historical table does not certify future forecast accuracy when offline EOP data are outdated.
An expired-leap-second warning can appear in the isolated test; it stays visible and no alert is hidden.

## Reconstruction without network during calculations

Only optional venv preparation downloads packages from PyPI. A venv is an isolated Python environment.
Do not install Skyfield as an application or ordinary-test dependency.
The following is a documented reconstruction procedure, not authorisation to install packages.
In a dedicated local venv:

1. Create the environment with the first command.
2. Install the generator versions with the second command.
3. Run the generator with the third command.

```powershell
python -m venv local/reference-venv
local/reference-venv/Scripts/python.exe -m pip install --index-url https://pypi.org/simple skyfield==1.54 sgp4==2.25 numpy==2.5.5 jplephem==2.24 astropy-iers-data==0.2025.12.22.0.40.30
local/reference-venv/Scripts/python.exe scripts/generate_satellite_reference.py --iers-file local/reference-venv/Lib/site-packages/astropy_iers_data/data/eopc04.1962-now --output local/satellite-reference-rebuilt.json
```

Expected result: a rebuilt JSON under `local/`, with source fingerprints checked by the generator.
Compare the rebuilt JSON with [the fixture](../tests/data/satellite_reference.json).
The script rejects a different source fingerprint.
The generator's SHA-256, with line endings normalised to LF, is also embedded in JSON.
So are its standard-library helper's fingerprint (`scripts/_local_output.py`) and the versions.
Initial generation uses Python 3.13.6, Skyfield 1.54, SGP4 2.25, NumPy 2.5.5, and jplephem 2.24.
Two consecutive generations produced the same output fingerprint.
Calculations require no downloaded ephemeris, a table of astronomical positions.
Initial generation read the IERS copy already installed with Astropy.
The command above shows how to locate it in the dedicated venv.
Full licences for both inputs are retained beside the fixture.

Generator output must stay under the project's `local/`, and its parent directory must already exist.
Any collision with `--iers-file` or the source TLE, including an alias, is rejected before calculation.
Symbolic links, junctions, and files with multiple hard links are rejected for sources and destinations.
These links can give files or directories another path.
An existing file requires `--overwrite`.
JSON publication is atomic and preserves a destination created in the meantime when that option is absent.
To update the versioned fixture:

1. Generate the result under `local/`.
2. Check the values and fingerprint.
3. Explicitly copy the result to `tests/data/` as part of development work.

Ordinary tests read only the JSON, without Skyfield installed, with global network blocking from `tests/conftest.py`.
The separate performance scenario is described in [PERFORMANCES.md](PERFORMANCES.en.md).
