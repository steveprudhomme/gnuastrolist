# Provenance of the SIMBAD cache

[Version française](SIMBAD_SOURCE.md)

A cache is a locally stored response. A magnitude describes brightness; V identifies its measurement band.
TAP is a service for querying tables; ADQL is the query language used here.
SHA-256 is a fingerprint used to check a file's contents.

- Service: SIMBAD Astronomical Database, CDS, Strasbourg
- Access: synchronous TAP service
- URL: <https://simbad.cds.unistra.fr/simbad/sim-tap>
- Queried tables: `ident`, `basic`, and `flux`
- Query mode: one ADQL query for identifiers M1 to M110
- Retrieval date: 2026-08-03 UTC
- Object count: 110
- Available dimensions: 104
- Available apparent V magnitudes: 62
- SHA-256 fingerprint of the distributed cache:
  `e1f602e8dac70d754c04ce45cdac45d9f128e252ff6d39d5d392b18106a91754`
- General reference: Wenger et al., 2000, *A&AS*, 143, 9, bibcode `2000A&AS..143....9W`

## Cache and reproducibility

The file `simbad_messier_cache.csv.gz` is a local snapshot of the TAP response.
The script `scripts/update_simbad_cache.py` reproduces the query in one request.
It can also reconstruct the cache from an already downloaded CSV response.
The package never queries SIMBAD during an observation.
The cache limits requests, respects the service, and enables offline use.

### Deliberately update the cache

Prerequisite: have the development environment. The following command requests data from the remote service.
It is not needed for ordinary offline use.

1. Run the following command from the project root.

```bash
python scripts/update_simbad_cache.py \
  --output src/gnu_astrolist/data/simbad_messier_cache.csv.gz
```

2. Rebuild `messier.csv.gz` with `scripts/build_messier_catalog.py`.

Expected result: the Messier catalogue uses the updated local cache after reconstruction.

## Selection rules

For each object, the generator applies these rules separately:

1. Select SIMBAD's major and minor axes when both are numeric, strictly positive, and ordered `major ≥ minor`.
2. Otherwise, retain OpenNGC dimensions when available.
3. Select a numeric SIMBAD V magnitude when available.
4. Otherwise, retain the OpenNGC V magnitude.

The axes describe the object's long and short angular dimensions.
Each distributed value retains its source catalogue, bibliographic code or reference, and retrieval date.
For OpenNGC, the recorded reference is DOI `10.21938/y.1ejWUD_MQ6b_eDFoVbbw`.

## Attribution and conditions

SIMBAD data remain attributed to the Strasbourg astronomical data centre.
They are not relicensed under the software's GPL.
Derived publications or services must cite SIMBAD according to CDS recommendations:
<https://simbad.cds.unistra.fr/simbad/>.
