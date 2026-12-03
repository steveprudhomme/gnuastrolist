# Bayer and Flamsteed selections

[Version française](STELLAR_SOURCE.md)

Bayer and Flamsteed are systems for naming stars. A magnitude describes brightness.
SHA-256 is a fingerprint used to check a file's contents.

Source: [HYG 4.1](https://github.com/astronexus/HYG-Database), David Nash / Astronomy Nexus and contributors.
Source file: `hyg/CURRENT/hygdata_v41.csv`, revision `c7f7f883fe678cc7680169a50ccd7dcc49b060ce`, retrieved on 17 November 2026.
Derived data remain under **CC BY-SA 4.0**.
See the [English licence explanation](HYG_LICENSE.en.md) and [unchanged original notice](HYG_LICENSE.md).
Source file SHA-256 fingerprint:
`d9f69fd86bbf90a4e4d52b4c5c53eacfa6dfc0bfdef85bfd94f095e0bebe4ebd`.

Fields `bayer`, `flam`, and `con` define the selections.
Right ascension is converted from hours to degrees; declination stays in degrees.
These are the two equatorial coordinates locating a star.
The `mag` field supplies the reference visual magnitude.
It is neither a GCVS maximum nor a prediction for the evening. Photometric uniformity is not guaranteed here.
Reference J2000 coordinates remain fixed, without applying the stars' own motions over time.
Common names are kept as supplied. Some HYG component names are practical labels, not official IAU names.

## Transformation results

| Selection | Bundled records |
| --- | --- |
| Bayer | 1 537 |
| Flamsteed | 2 737 |
| Union by HYG identifier | 3 321 |

These selections are not complete inventories of every historical designation.
They cover explicit fields present in this revision. The Bayer designations available here use Greek letters.
A star without the corresponding field is not added to the selection.
This revision has no missing magnitudes in these selections, but the format accepts `None`.

Display names are constructed without inventing designations: `Alp` becomes `α`, and `Alp-1` becomes `α¹`.
The Flamsteed number stays associated with its constellation.
Components sharing a designation keep separate records and a `[HYG numéro]` suffix.
Here, `numéro` represents the HYG number. The French notation is preserved; no translated interface is introduced here.
The HYG identifier is a key within this revision.
It is not universal proof of identity across versions or other catalogues.

When Bayer and Flamsteed are selected together, the same HYG key gives one record.
The Bayer name takes priority, and the Flamsteed name is retained as an alias, an alternative name.
Magnitudes and coordinates are not mixed.
No GCVS/NGC identity is inferred from position.
Shared names are reported to the Seestar engine.
This avoids attributing one acquisition to multiple components without evidence.

## Local reconstruction

Prerequisite: have the development installation and a verified local HYG copy.

1. Run the following command from the project root.

```text
python scripts/build_stellar_catalogs.py --source local/hyg-source/hygdata_v41.csv --output-dir src/gnu_astrolist/data
```

Expected result: the generator creates the stellar catalogue extracts in the output directory.
It checks the fingerprint, coordinates, magnitudes, and repeated keys.
The gzip files are deterministic, with zero timestamps.
The source copy stays in `local/`, ignored by Git. Only extracts and notices are distributed.
An update requires reviewing counts, names, references, and tests.
