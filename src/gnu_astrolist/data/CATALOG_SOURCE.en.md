# Provenance of the bundled catalogue

[Version française](CATALOG_SOURCE.md)

This notice describes the variable-star catalogue. A variable star changes brightness.
A magnitude measures brightness; a smaller value means a brighter object.
SHA-256 is a fingerprint used to check a file's contents.

- Catalogue: General Catalogue of Variable Stars, GCVS 5.1
- Authors: N. N. Samus, E. V. Kazarovets, O. V. Durlevich, N. N. Kireeva, and E. N. Pastukhova
- Reference: *Astronomy Reports*, 61, 80 (2017), bibcode `2017ARep...61...80S`
- Distribution: VizieR `B/gcvs`, Strasbourg astronomical data centre
- Source file: `gcvs_cat.dat.gz`
- URL: <https://cdsarc.cds.unistra.fr/ftp/B/gcvs/gcvs_cat.dat.gz>
- Version described by VizieR: GCVS 5.1, October 2020
- SHA-256 fingerprint of the file used:
  `b8e16ea0a5b37b644922c328b4b9b40fa46ea057003db075b5f15fcd74400d31`
- Retrieval date: 2026-07-17

## Transformation

The script `scripts/build_catalog.py` keeps galactic entries that meet all these conditions:

- They have complete J2000 equatorial coordinates, the reference positions used here.
- They have a numeric maximum magnitude.
- They use the GCVS primary `V` band, the brightness measurement range accepted here.
- They are not marked as nonexistent, duplicated, or replaced.

The resulting file contains 21 212 rows.
Retained columns are name, right ascension, declination, variability type, available maximum and minimum magnitudes, any limit symbol, and band.
Right ascension and declination are the two equatorial coordinates locating an object in the sky.

GCVS documentation states that code `V` covers visual, photovisual, or Johnson V magnitudes.
A minimum magnitude can be omitted from the derived file when the GCVS field represents an amplitude or another photometric band.
An amplitude describes the size of a brightness variation.

## Attribution and conditions

These astronomical data are attributed to the GCVS authors and VizieR/CDS.
GNU Astrolist does not place them under GPL.
Redistribution or scientific use must respect source conditions and cite both the catalogue and VizieR:
<https://cdsarc.cds.unistra.fr/viz-bin/cat/B/gcvs>.
