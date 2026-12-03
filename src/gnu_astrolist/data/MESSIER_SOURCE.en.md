# Provenance of the bundled Messier catalogue

[Version française](MESSIER_SOURCE.md)

A magnitude describes brightness. The V band identifies the measurement range used here.
SHA-256 is a fingerprint used to check a file's contents.

- Source catalogue: OpenNGC
- Author and maintainer: Mattia Verga and contributors
- Repository: <https://github.com/mattiaverga/OpenNGC>
- Source files: `database_files/NGC.csv` and `database_files/addendum.csv`
- DOI: <https://doi.org/10.21938/y.1ejWUD_MQ6b_eDFoVbbw>
- Data licence: Creative Commons Attribution-ShareAlike 4.0 International (`CC BY-SA 4.0`)
- Retrieval date: 2026-08-03
- SHA-256 fingerprint of `NGC.csv`:
  `be150bdaa1997dacbcb39f303074403edec7a953b589b36d5f1c4522c0cc6fae`
- SHA-256 fingerprint of `addendum.csv`:
  `1d8f0914e643ada325a5a94d88d8fefad6a4937a2f77cc34f21483af22b11983`

## Transformation

The script `scripts/build_messier_catalog.py` selects entries with a Messier number.
It converts sexagesimal ICRS/J2000 coordinates to degrees. Sexagesimal coordinates use hours or degrees, minutes, and seconds.
ICRS/J2000 identifies the reference for these positions.

The script retains the Messier number, OpenNGC designation, type, constellation, available angular dimensions, any common name, and apparent V-band magnitude.
The resulting file contains numbers M1 to M110, in numeric order.

Since version 0.5.0, dimensions and V magnitudes are enriched with a SIMBAD cache, a locally stored response.
A valid SIMBAD value takes priority.
OpenNGC remains the main source for other fields and the offline fallback for missing values.
Provenance is recorded separately for each size and magnitude.
See the [SIMBAD source notice](SIMBAD_SOURCE.en.md) for the query, cache, and selection rules.

Type codes (`G`, `GCl`, `OCl`, `PN`, `Neb`, etc.) come from OpenNGC.
The OpenNGC project guide gives their full meanings.

## Special case: M102

M102's identification remains historically uncertain.
OpenNGC marks its M102 entry as a duplicate of M101 and assigns it no V magnitude.
To provide the modern list of 110 numbers, GNU Astrolist follows the common convention identifying M102 as NGC 5866.
This decision is explicit in the generation script and tests.

## Attribution and conditions

The derived file `messier.csv.gz` remains subject to OpenNGC's `CC BY-SA 4.0` licence.
It is not relicensed under the software's GPL.
Redistribution must preserve attribution to OpenNGC and meet the licence's ShareAlike conditions:
<https://creativecommons.org/licenses/by-sa/4.0/>.
