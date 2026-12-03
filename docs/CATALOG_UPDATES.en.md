# Configurable catalogue updates

[Version française](CATALOG_UPDATES.md)

When enabled, the program checks copies **at the start of a command**.
This is not a background task: without running the software, no check occurs.
Resources shipped in the package remain unchanged.

```text
--update-catalogs never|if-stale|force
--catalog-max-age-hours HEURES
--catalog-age SOURCE=HEURES
--catalog-cache-dir DOSSIER
--catalog-config FICHIER_JSON
```

The placeholders above retain the French help terms: HEURES means hours, DOSSIER means folder, and FICHIER_JSON means JSON file.
The default mode is `never`. It can use an existing valid cache but downloads nothing.
A cache is a local saved copy.
`if-stale` updates a missing or outdated copy. `force` requests a new copy.
**`--offline` prevents every connection** in all three modes.
It also disables weather and IERS updates. IERS supplies Earth orientation tables.
Verified local copies remain usable.
Orbits retain their scientific limits regardless of download freshness.

## Catalogues and intervals

| Catalogue (`--objects`) | Sources used | Default interval |
| --- | --- | --- |
| `variable_stars` | GCVS through VizieR/CDS (`gcvs`) | 720 h, or 30 days |
| `messier`, `caldwell`, `ngc` | OpenNGC (`openngc`), SIMBAD supplements (`simbad`) | 720 h |
| `bayer`, `flamsteed` | HYG 4.1 (`hyg`) | 720 h |
| `asteroids` | JPL SBDB (`jpl`), selection of 1,000 numbers | 24 h |
| `comets` | MPC orbital file (`mpc`) | 24 h |
| `satellites`, `debris` | CelesTrak GP and SATCAT, shared generation (`celestrak`, `gp`, `satcat`) | GP 6 h, SATCAT 24 h |
| CBAT/ICQ observations | `--cbat-file`, documented local import | No validated automatic connection |

These intervals are adjustable suggestions, not update frequencies guaranteed by providers.
HYG remains at version 4.1. A format/version revision would require loader changes.
Each source has a notice in `src/gnu_astrolist/data/`. Its own conditions still apply.

Only selected catalogues are checked.
For a pass over all catalogues, select all ten names.
`--comets-file` and `--asteroids-file` take priority.
The explicit local file is read without a network update for that orbital catalogue.

A `--satellite-elements-file` or `--satcat-file` disables CelesTrak updates for that command.
UNOOSA extracts remain local. No automatic access to its index is validated.
Satellites and debris share their copy.
Provider minimum intervals apply even in forced mode: GP 2 h, SATCAT 24 h.
Shorter intervals are increased.
Any HTTP error stops that provider, with persistent pause or block state.
Before a manual reset, read the [satellite guide](SATELLITES.en.md).

`--catalog-age` can be repeated and accepts a catalogue or provider.
Example: `--catalog-age comets=12 --catalog-age asteroids=48 --catalog-age openngc=720`.
Numbers must be finite and strictly positive. An unknown source is an error.
When catalogue and provider intervals both apply, the shorter one wins.

## Example command

```powershell
.venv\Scripts\python -m gnu_astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45.57 --lon -73.68 --az-min 0 --az-max 360 --min-altitude 10 --objects comets asteroids messier --max-magnitude 16 --update-catalogs if-stale --catalog-age comets=24 --catalog-age asteroids=48 --catalog-age messier=720 --catalog-cache-dir local/catalog-cache --limit 20
```

For use without Internet, add `--offline`.
An optional JSON file avoids repeating settings:

```json
{
  "mode": "if-stale",
  "cache_dir": "local/catalog-cache",
  "max_age_hours": {
    "comets": 24,
    "asteroids": 48,
    "gcvs": 720,
    "openngc": 720,
    "simbad": 720,
    "hyg": 720
  }
}
```

1. Save this JSON as `local/catalogues.json`.
2. Add `--catalog-config local/catalogues.json` to the command.

The program does not search for this file implicitly.
Relative paths refer to the command's current folder.
Explicit mode/cache options override the file.
The global command-line interval replaces catalogue intervals.
Explicit `--catalog-age` settings are applied next.
Provider intervals also remain ceilings: the minimum of applicable intervals is used.

## Validation, history, and failures

The default cache is `local/catalog-cache` on the computer, ignored by Git.
Do not place it on Seestar storage.
With `--seestar-path`, destinations are protected before creation. Links and junctions are rejected.

Downloads run sequentially, with size and duration limits.
A response is retained with its URL, date, and SHA-256 integrity hash.
Installed generators rebuild catalogues.
They check coordinates, bands, finite values, identifiers, counts, and schemas, which define the expected data structure.
A count change greater than 20% of the bundled copy is automatically rejected to prevent activating a truncated response.
A legitimate large change then requires revision of the reference copy.
Messier and Caldwell must remain complete: 110 and 109 objects.

Each validated generation receives metadata and is published atomically in the cache: its activation does not expose a partial copy.
Older generations remain stored. This history has no automatic purge.
Calls reuse shared OpenNGC/HYG responses when several catalogues need them during one command.
A failed source is not retried in a loop.

For a network failure, invalid schema, or corrupt copy, the program reports the problem.
It retains the last validated cache, or otherwise the bundled copy.
This does not remove orbital age limits.
Calculation can still be refused if no orbit is usable.
Cache age concerns retrieval, not forecast accuracy or the measurement date of every value.

Modes and failures are tested with a simulated network.
Checks for this work do not constitute live tests of every external service in its future state.
New generations remain local until explicitly included in a future project version.
