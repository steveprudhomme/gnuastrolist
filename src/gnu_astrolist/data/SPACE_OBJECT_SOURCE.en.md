# Artificial satellites and debris: sources and conditions

[Version française](SPACE_OBJECT_SOURCE.md)

GP data describe an orbit for prediction. SATCAT provides descriptive records; it does not replace orbital data.
An epoch is the date to which orbital elements apply. SHA-256 is a fingerprint used to check a file's contents.

Numerical source: **CelesTrak / T. S. Kelso**, public GP elements and SATCAT, retrieved on **2026-11-17**.
The four CSV responses were kept locally. Their provenance and fingerprints also appear in `space_objects.json.gz`.

| CSV response | Rows | SHA-256 |
| --- | --- | --- |
| `GROUP=visual`, GP | 156 | `452b25c37a4c48efc174d5661ba11e422381bd9714087b72db2f734197de8b45` |
| `GROUP=visual`, SATCAT | 158 | `fabeafb5d3edbc44f7c96847054d6e1b0002cca3761d8bb27623af507823aed6` |
| `GROUP=cosmos-2251-debris`, GP | 581 | `51f0f256c4e045084c673723ff292ef9738c94f75837096c0beee5255913bb46` |
| `GROUP=cosmos-2251-debris`, SATCAT | 1 715 | `ae48ddcf56fd6404bdb71aa1d68426e8193f9316c4f904b158740ba182e05068` |

Addresses:

```text
https://celestrak.org/NORAD/elements/gp.php?GROUP=visual&FORMAT=CSV
https://celestrak.org/satcat/records.php?GROUP=visual&FORMAT=CSV
https://celestrak.org/NORAD/elements/gp.php?GROUP=cosmos-2251-debris&FORMAT=CSV
https://celestrak.org/satcat/records.php?GROUP=cosmos-2251-debris&FORMAT=CSV
```

## Scope and transformation

This partial selection contains **737 GP sets** and **1 873 SATCAT records**.
SATCAT records comprise 68 PAY payloads, 90 R/B rocket bodies, and 1 715 DEB debris objects.
They include historical entries without current GP elements.
This is neither the complete SATCAT nor all objects registered with the UN.
The provider selects the `visual` group; no magnitude is inferred from its name.
The 737 epochs range from 29 October to 17 November 2026 UTC.

CSV responses become JSON dictionaries, sorted by NORAD number, without correcting values.
Only strictly identical duplicates between groups can be merged. Any contradiction is rejected.
GP elements, SATCAT metadata, and identities are validated before deterministic gzip compression.
The internal container version is 1. PAY/R/B/DEB types come from SATCAT.

### Reconstruct the local copy

Prerequisite: have the four historical CSV files and their `manifest.json` in the source directory.

1. Run the following command from the project root.

```powershell
python scripts/build_space_catalog.py --source-dir local/satellite-source --output src/gnu_astrolist/data/space_objects.json.gz
```

Expected result: the generator creates `space_objects.json.gz` from verified local files.
For each CSV, `manifest.json` contains `file`, `url`, `sha256`, `count`, and `retrieved_on`.
The generator checks the fingerprints.
Online responses change: keep historical sources to reproduce this copy.
Do not replace retrieval dates with a reconstruction date.

## Conventions and rights

The [GP fields](https://celestrak.org/NORAD/documentation/gp-data-formats.php) use OMM names.
Their conventions are UTC epoch, SGP4 mean elements, TEME reference frame, and EARTH centre.
SGP4 calculates positions from orbital elements. A reference frame defines the coordinate system.
CelesTrak can omit these four conventions; the documented defaults then apply.
An explicitly incompatible value is rejected.
[SATCAT fields](https://celestrak.org/satcat/satcat-format.php) describe international identifiers, types, coded owner, and dates.
Radar cross-section RCS is never converted to optical magnitude, which describes visible brightness.

Producer rights and CelesTrak attribution are preserved.
No CC licence or public-domain declaration is added to these data.
The consulted pages publish a usage policy without a dataset-specific SPDX licence.
The original software remains GPL-3.0-or-later; inclusion does not relicense these data.
The provider's editorial content, logos, and HTML pages are not reproduced.

The [CelesTrak policy](https://celestrak.org/usage-policy.php), updated on 16 November 2026, requests useful, compressed, infrequent queries.
The software uses CSV/gzip, a shared generation, and minimum delays: GP 2 h, SATCAT 24 h.
It does not redirect or retry after an error.
Any non-200 response stops requests to that provider.
A client error or redirect requires inspection. A server failure requires a wait of at least 15 min.
Settings and fallback behaviour are described in the [satellite guide](../../../docs/SATELLITES.en.md).

## UNOOSA register

The [Register of Objects Launched into Outer Space](https://www.unoosa.org/oosa/en/spaceobjectregister/resources/index.html) is an administrative source, not an ephemeris.
An ephemeris predicts positions over time.
Its search index returned HTTP 403 during this work package; no usable export was validated.
The [UNOOSA terms](https://www.unoosa.org/oosa/en/aboutus/terms-of-use.html) distinguish personal consultation from redistribution of content.
No real UNOOSA record or copy of a UN page or document is therefore distributed.

The `--unoosa-file` import accepts a local CSV transcribed according to the [satellite guide](../../../docs/SATELLITES.en.md).
Users supply it according to the rights they hold.
This format is not presented as an official export.
Register tests are synthetic and identified as such.
No local matching row leaves status unknown; it does not prove non-registration.

SGP4 2.25, a dependency by Brandon Rhodes and contributors, retains its MIT licence.
Numerical comparisons use Vallado cases supplied with that dependency.
They are not presented as observations of the sky.
