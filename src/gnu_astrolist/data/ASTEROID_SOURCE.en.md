# Asteroid orbital catalogue

[Version française](ASTEROID_SOURCE.md)

An orbit describes an object's path. A magnitude describes brightness: a smaller value means a brighter object.
SHA-256 is a file fingerprint used to check that its contents have not changed.

NASA/JPL Solar System Dynamics, Small-Body Database Query API **1.0**.
Data retrieved on **2026-11-17**. Attribution: NASA/JPL-Caltech.
No affiliation with or endorsement of this software is claimed.

The [SSD FAQ, publication section](https://ssd.jpl.nasa.gov/faq.html) states that site data are in the public domain.
They can be reused without permission; citation and disclosure of changes are recommended.
This status covers factual data, not logos or website code.
The original generator and engine code remains GPL-3.0-or-later.

## Selection and fingerprint

The bundled copy contains **1 000 numbered asteroids**, from (1) Ceres to (1000) Piazzia, sorted by SPK identifier.
It is neither a complete catalogue nor a selection of all the brightest objects.
The source's English names are preserved. A local JSON copy can extend the selection.

Exact query:

```text
https://ssd-api.jpl.nasa.gov/sbdb_query.api?fields=spkid%2Cpdes%2Cname%2Cepoch%2Cequinox%2Ca%2Ce%2Ci%2Com%2Cw%2Cma%2CH%2CG%2Corbit_id&sb-kind=a&sb-ns=n&sort=spkid&limit=1000&full-prec=true
```

SHA-256 of the raw response before transformation:
`5d14ee1a784dfba0e415fd58373a339dbe0ff820f8a0a7be0fdc0c78fa823157`.
Source data change: a new query will not necessarily produce this fingerprint.
Keep the local response to reconstruct the same copy.

Transformation: validate the schema and orbits, add `astrolist_retrieved_on`, serialize canonical UTF-8 JSON, then compress with gzip.
The compressed file has no internal filename or date. No orbital value is corrected.

### Reconstruct from local data

Prerequisite: have the verified local response and the development environment.

1. Run the following command from the project root.

```powershell
python scripts/build_asteroid_catalog.py --source local/asteroid-source/sbdb.json --output src/gnu_astrolist/data/asteroids.json.gz --retrieved-on 2026-11-17
```

Expected result: the generator creates `asteroids.json.gz` from the local response.
By default, it requires the fingerprint above.
For a verified new response, supply its actual fingerprint with `--expected-sha256`.
Update this notice and the affected references and tests.

## Units and conventions

See the [SBDB Query documentation](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html).
An epoch is the date to which orbital elements apply.
AU means astronomical unit, a distance unit based on the Earth–Sun distance.
TDB is the dynamical time scale used here; J2000 identifies the coordinate reference.

| Field | Convention |
| --- | --- |
| `pdes`, `name`, `spkid`, `orbit_id` | Minor-planet number, name, SPK identifier, and orbital solution |
| `epoch` | TDB Julian day; 2461200.5 for all bundled orbits |
| `equinox` | J2000, heliocentric elements in the J2000 ecliptic |
| `a`, `e` | Semimajor axis in AU; dimensionless eccentricity |
| `i`, `om`, `w`, `ma` | Inclination, ascending node, argument of perihelion, mean anomaly, in degrees |
| `H`, `G` | Absolute magnitude and H-G slope; missing values preserved |

Only numbered elliptical orbits with `a > 0`, `0 ≤ e < 1`, and inclination between 0 and 180° are accepted.
Duplicates are errors. The API version is checked.
`H` never replaces apparent magnitude, which describes brightness seen from the observer.
For the **896 missing G values**, the engine explicitly assumes 0.15.
A missing H value leaves apparent magnitude unknown.

## Responsible access

The program, generators, and ordinary tests download no orbits.
To acquire a new response, follow the [JPL access policy](https://ssd-api.jpl.nasa.gov/doc/index.php).
Use sequential requests, a local cache, and a User-Agent header identifying the actual application, version, and contact.
Wait before trying again after an error.
Do not query the API for every asteroid or at every launch.

Scientific limits and independent comparisons are described in the [asteroid guide](../../../docs/ASTEROIDS.en.md).
