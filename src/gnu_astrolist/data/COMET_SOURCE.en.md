# MPC comets and CBAT/ICQ information

[Version française](COMET_SOURCE.md)

An orbit describes an object's path. Its epoch is the date to which its elements apply.
A magnitude describes brightness. SHA-256 is a fingerprint used to check a file's contents.

Orbital source: **IAU Minor Planet Center**, public file [CometEls.txt](https://minorplanetcenter.net/iau/MPCORB/CometEls.txt), retrieved on **2026-11-17**.
Raw SHA-256:
`25d1886242a6d1761c07a49311195bf1fd1eef066be5d67d9257a815368213f8`.

The data remain attributed to MPC.
The [CBAT/MPC policy](https://tamkin3.eps.harvard.edu/iau/WWWPolicy.html) permits redistribution of freely accessible datasets with clear identification of their source.
It retains their copyright. These data are neither declared public domain nor relicensed under GPL.
CBET/IAUC circulars and subscription datasets do not receive this general permission.
No circular or CBAT page is distributed with this software.

## Bundled copy and transformation

All **973 rows** of the raw file are preserved in `comets.txt.gz`.
The deterministic gzip compression has no internal date or filename.
The loader retains **958 P/C/D/I entries** and excludes 15 **A/** entries, an asteroid category.
It does not claim to contain all known comets.
Fragments and lost or interstellar objects keep their designations.
An orbit's presence does not guarantee current activity or survival.

### Reconstruct the local copy

Prerequisite: have the historical source file and its fingerprint.

1. Run the following command from the project root.

```powershell
python scripts/build_comet_catalog.py --source local/comet-source/CometEls.txt --output src/gnu_astrolist/data/comets.txt.gz
```

Expected result: the generator creates `comets.txt.gz` from the local source.
For a verified new source, supply its actual SHA-256 with `--expected-sha256`.
The original file and fingerprint are needed to reproduce this historical copy; MPC's online file changes.

The [official MPC format](https://docs.minorplanetcenter.net/mpc-ops-docs/orbits/comet-orbit-format/) is “Ephemerides and Orbital Elements”, not ECS format.
Column numbers start at 1.
TT and TDB are distinct astronomical time scales. AU means astronomical unit, a distance unit based on the Earth–Sun distance.
Perihelion is the orbit's closest point to the Sun.

| Fields | Columns and units |
| --- | --- |
| Perihelion | 15–18 year, 20–21 month, 23–29 decimal TT day |
| Perihelion distance, eccentricity | 31–39 AU; 42–49 dimensionless |
| Argument, node, inclination | 52–59, 62–69, 72–79 degrees, J2000 ecliptic |
| Element epoch | 82–89 YYYYMMDD TT, sometimes missing |
| H, k | 92–95 total absolute magnitude; 97–100 comet slope |
| Designation/name, reference | 103–158; 160 onward |

The TT perihelion time is converted to TDB for propagation, the calculation of subsequent positions.
The orbital epoch is still checked in TT. Missing values never become zero.
An invalid row or duplicate designation causes the file to be rejected.

On 17 November 2026, for the local interval in the Laval example, **952 orbits** are usable.
Five fragments lack an epoch, and 1I has an epoch that is too old.
The report announces all six exclusions.
Orbit selection is recalculated for each interval; retrieval date is never used as a substitute for epoch.

## CBAT: supplementary observations, not a fictitious second orbit

CBAT announces and documents discoveries. Its website also links to [ICQ/CBAT magnitudes](https://www.icq.eps.harvard.edu/CometMags.html).
Attempts to read these pages on 2026-11-17 encountered TLS connection or gateway errors.
No real CBAT observation is therefore bundled or described as retrieved.
CBAT examples and tests are synthetic.

`--cbat-file` accepts local observations transcribed into the CSV described in the [comet guide](../../../docs/COMETS.en.md).
Each observation includes its reference and source URL.
This is neither automatic HTML page import nor CBET downloading.
Users must have permission to use their extracts. The program does not automatically publish or redistribute the file.
An observation stays separate from the prediction, and its original band remains displayed.

See [calculations and validation references](../../../docs/COMETS.en.md) and [configurable updates](../../../docs/CATALOG_UPDATES.en.md).
