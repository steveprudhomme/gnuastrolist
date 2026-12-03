# Bundled Caldwell catalogue

[Version française](CALDWELL_SOURCE.md)

A magnitude describes brightness. The V band identifies the measurement range; another band must not replace it.
ICRS/J2000 identifies the coordinate reference used here.

The 109 entries C1 to C109 use available ICRS/J2000 coordinates, types, constellations, dimensions, and V magnitudes from OpenNGC.
The source is [OpenNGC](https://github.com/mattiaverga/OpenNGC), files `NGC.csv` and `addendum.csv`, retrieved on 16 November 2026.
Attribution: Mattia Verga and OpenNGC contributors. Derived data are under **CC BY-SA 4.0**.
Reference: `doi:10.21938/y.1ejWUD_MQ6b_eDFoVbbw`.
Transformations consist of selection, coordinate conversion to degrees, and CSV normalization.

Number mappings are checked against the [Astronomical League list](https://www.astroleague.org/caldwell-program-object-list/).
That list is used for identification, without copying its descriptions or magnitudes whose band is unspecified.
The generator explicitly preserves all 109 mappings.

Pinned OpenNGC revision: `be3cd6c5498806a2fbb2f7e0452ef802dbb02be0`.

## Composite objects and missing data

- C9 uses OpenNGC entry C009 (Sh 2-155).
- C14 uses the centre of double cluster C014, without arbitrarily adding magnitudes.
- C41 uses C041 (Hyades), and C99 uses C099 (Coalsack).
- C33 (Eastern Veil) uses NGC6992 as a representative position for the NGC6992/6995 complex.
- C49 (Rosette) uses NGC2237 for the NGC2237–2239 complex.

The field and dimensions of those entries do not model each entire complex.
Missing V values remain empty in the CSV, then become `None` in the model.
The French output displays “non disponible” (not available).
Without a magnitude filter, objects remain included and sort after known magnitudes. A magnitude limit excludes them.
Do not substitute a B magnitude or the magnitude of a central star.

## SIMBAD supplement

A batch query for missing V values was made on 16 November 2026.
It used the mirror `https://simbad.harvard.edu/simbad/sim-tap/sync` because the main server was inaccessible from the working environment.
The accepted supplement is **C27 / NGC6888: V = 7.5**, quality C, V system, reference `2002yCat.2237....0D`.
The quality E value for NGC6885 is not accepted.
These sources and this query leave 31 entries without usable V values.
Only SIMBAD qualities A, B, or C and finite values are accepted.

Attribution: SIMBAD, CDS, Strasbourg Astronomical Observatory.
This supplement is not placed under GPL.
The raw response is kept in `caldwell_simbad_response.csv`; fluxes and their references are preserved unchanged.
The final catalogue gives the provenance of every accepted magnitude.

## Reconstruction

Prerequisite: have local source files matching the fingerprints below.
A SHA-256 fingerprint checks a file's contents.

1. Run the following command from the project root.

```text
python scripts/build_caldwell_catalog.py --ngc-source NGC.csv --addendum-source addendum.csv --retrieved-on 2026-11-16 --simbad-response src/gnu_astrolist/data/caldwell_simbad_response.csv --output src/gnu_astrolist/data/caldwell.csv.gz
```

Expected result: the generator creates `caldwell.csv.gz` from the local sources.
Source files must match these SHA-256 fingerprints:

```text
NGC.csv       54abea0b57b0a103831bfc7a8e3a99a23acfbf4bb581fcf3d8af539cbb826c84
addendum.csv  c93f983dda6780b76b7b2e9271a856a892627710148a982ee98101a54c642fdd
```

The gzip file is deterministic: its timestamp is zero.
For a new query, add `--fetch-simbad` and optionally `--simbad-endpoint URL`.
Inspect the response, quality, and notices before replacing published data.
The generator accepts local files for reconstruction without network access.
