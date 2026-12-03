# ADR 0001 — Deep-sky catalogues and missing magnitudes

[Version française](0001-catalogues.md)

Status: implemented locally, submitted for review.

An ADR records a design decision. Magnitude measures brightness; V denotes the visual photometric band.

NGC extension: the common model and missing-magnitude conventions are reused for 8,098 usable OpenNGC entries.
Components retain their distinct identifiers; IC, declared duplicates, and nonexistent entries are excluded.
The NGC generator works only from a local file whose fingerprint is checked.
A fingerprint is a calculated identifier of file content.
No NGC SIMBAD enrichment is added.

## Context

The Caldwell addition reuses Messier selection and output.
However, several nebulae and clusters have no usable V magnitude in the selected sources.

## Decision

Use a common `DeepSkyObject` model, retaining `MessierObject` as a compatible alias.
Load local catalogues separately, with names, designations, coordinates, and provenance.
A missing magnitude is `None`.
It appears as “non disponible” (not available), sorts after known values, and is excluded by a numeric filter.
Without a filter, the object remains selectable.

Keep OpenNGC as the Caldwell base and query SIMBAD in batches for missing V values.
Reject quality grades D/E from the supplement.
Do not substitute a B-band value, a central-star magnitude, or an estimate without a documented band.

## Consequences

Model consumers must handle missing V.
TXT/PDF output shares the formatting of this absence.
Tests must demonstrate selection, sorting, and export of an object without V.
SIMBAD enrichment remains an explicit data-preparation tool; it adds no connection to offline mode.
