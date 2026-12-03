# 0004 — Moving comets and catalogue generations at startup

[Version française](0004-cometes-actualisations.md)

Status: accepted locally, 2026-11-17.

Comets have open or highly eccentric orbits. Eccentricity describes how far an orbit differs from a circle.
Their total brightness must not be labelled V, the visual photometric band.
The MPC provides a public orbital file.
CBAT/ICQ measurements are dated observations, not a second orbital model.

The engine shares geometry with asteroids and retains a universal comet solver for ellipses, parabolas, and hyperbolas.
These are the three orbit shapes handled here.
Validity requires a known epoch near the requested time range; exclusions are reported.
An epoch is the reference time associated with orbital data.
Authorised CBAT observations are imported through a documented local CSV and remain separate.
There is no subscription download or invented official format.

Updates are explicit at startup for all evolving catalogues.
Never updating is the default; `--offline` prohibits every connection.
Shared sources are reused within a command, with adjustable delays per catalogue or provider.
Generators must work in a wheel installation, Python's installable package format.
Therefore, they move into `data_builders/`, retaining compatible scripts.

A cache generation contains rebuilt data, source responses, and integrity/provenance metadata.
A cache stores reusable local copies; a generation is a consistent set of those copies.
The generation is validated before atomic publication, which activates it in one replacement.
Old caches remain available and bundled resources stay intact.
A network failure is explicit and does not destroy a valid copy.
Memory caches are isolated between commands to prevent silent reuse of another generation.
Seestar protections precede every write.

Consequences: no update while the software is closed; local history needs manual management.
Schema versions are checked and major changes require review before integration.
Retrieval age proves neither measurement age nor orbital accuracy.
CBAT remains local because no interface has been validated.

See [comets](../../COMETS.en.md) and [settings](../../CATALOG_UPDATES.en.md).
