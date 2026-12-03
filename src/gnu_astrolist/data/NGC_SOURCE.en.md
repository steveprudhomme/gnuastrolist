# Bundled NGC catalogue

[Version française](NGC_SOURCE.md)

NGC means New General Catalogue. A magnitude describes brightness; V identifies the measurement band used here.
SHA-256 is a fingerprint used to check a file's contents.

The file `ngc.csv.gz` is derived from `database_files/NGC.csv` in [OpenNGC](https://github.com/mattiaverga/OpenNGC).
The revision is `be3cd6c5498806a2fbb2f7e0452ef802dbb02be0`, already retrieved on 16 November 2026 for Caldwell.
NGC integration uses this local copy, without downloading.

Attribution: Mattia Verga and OpenNGC contributors. Derived data are under **CC BY-SA 4.0**.
Reference: `doi:10.21938/y.1ejWUD_MQ6b_eDFoVbbw`.
Transformations select NGC entries, convert J2000 coordinates to degrees, normalize names, and compress CSV data.
J2000 identifies the coordinate reference. These data are not relicensed under GPL.

## Scope and counts

The source contains 8 373 rows whose identifiers start with NGC.
The distributed catalogue retains **8 098 usable entries**, excluding 274 `Dup` rows and one `NonEx` row.
No other NGC row in this revision lacks coordinates.
The generator explicitly excludes rows without coordinates and counts those exclusions.

This count includes suffixed components, notably NGC61A and NGC61B, and groups named in OpenNGC.
It is neither the historical count of NGC numbers nor a deduplicated inventory of physical objects.
A group and its components can appear together.
Stars, doubles, and `Other` entries retain the type assigned by the source.
IC entries are excluded; the IC catalogue remains a separate future development.

Display identifiers remove only leading zeros: `NGC0224` becomes `NGC224`.
The `catalog_designation` field preserves the original OpenNGC form. Suffixes stay distinct.
Each row's coordinates and dimensions represent that entry, without merging components.

## Photometry and provenance

Photometry measures brightness. The magnitude comes exclusively from OpenNGC's `V-Mag`.
B/J/H/K bands never replace it. Neither does the magnitude of a planetary nebula's central star.
There are **3 506 available V values** and **4 592 missing values**.
Missing values become `None`, appear as “non disponible” (not available), and sort after known values.
Without a filter, entries remain selectable. With `--max-magnitude`, they are excluded.

Available sizes and magnitudes retain their source, OpenNGC reference, and retrieval date.
No NGC-specific SIMBAD supplement is queried in this work package.
NGC1976 has type `Cl+N` in this revision.

## Reconstruction without network access

Prerequisite: have a local `NGC.csv` matching the fingerprint below.

1. Run the following command from the project root.

```text
python scripts/build_ngc_catalog.py --source NGC.csv --retrieved-on 2026-11-16 --output src/gnu_astrolist/data/ngc.csv.gz
```

Expected result: the generator creates `ngc.csv.gz` from the local source.
The local file must have this SHA-256 fingerprint, checked by default:
`54abea0b57b0a103831bfc7a8e3a99a23acfbf4bb581fcf3d8af539cbb826c84`.
The gzip file is deterministic, with a zero timestamp.
For a new revision, inspect the differences first.
Update this notice and the tests before supplying the new fingerprint with `--expected-sha256`.
