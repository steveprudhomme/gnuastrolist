# ADR 0002 — Selecting multiple catalogues

[Version française](0002-selection-multiple.md)

Status: implemented locally, submitted for review.

An ADR records a design decision. Magnitude measures brightness; V denotes the visual photometric band.

## Interface and compatibility

`--objects` accepts one or more names and can be repeated.
Repetitions and the `messier_objects` alias are normalised.
A single-catalogue command retains its previous rules, values, and labels.

## Identity and value selection

Deep-sky records are joined only if they have the same explicit designation after normalising NGC/IC/C leading zeros and letter case.
Suffixes remain distinct.
A missing designation never proves identity; no merge is based on position or common name.

The priority order is fixed: Messier, Caldwell, NGC.
The priority record is retained in full, including coordinates, dimensions, magnitude, and provenance.
Other names become aliases displayed on the same line. Values from different records are never mixed.
This choice precedes magnitude filtering.
A more favourable secondary-record value does not replace the selected value to pass the threshold.
A missing V in the priority record stays missing.

Groups and their components are not treated as identical.
For example, C14 remains distinct from NGC869 and NGC884.
GCVS is not matched to deep-sky objects without an explicit reference system.
The result is not a deduplicated inventory of every physical object in the sky.

## Filters and reports

By default, GCVS retains published maximum V ≤ 8; other catalogues have no limit.
`--max-magnitude` applies the same limit to all; `--all-magnitudes` removes all limits.
A missing V does not pass a numeric filter.

`selection.py` isolates loading, identity, and filtering policy.
`CatalogSelection` passes the catalogues and limits actually used to renderers.
Mixed reports distinguish GCVS maxima from deep-sky reference magnitudes and display aliases.
Visibility and sorting remain shared, without changing the astronomical engine.
