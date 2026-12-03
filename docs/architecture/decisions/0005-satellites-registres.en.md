# 0005 — Separate SGP4 passes from identities and registers

[Version française](0005-satellites-registres.md)

Status: accepted locally, 2026-11-17.

Artificial satellites' mean elements require SGP4 propagation and the TEME coordinate frame.
Mean elements describe an orbit for this calculation model. A coordinate frame defines how positions are expressed.
The small-body heliocentric engine, centred on the Sun, is not suited to this calculation.
A COSPAR identifier, SATCAT record, or UN registration alone provides neither a current position nor optical brightness.

`satellites.py` owns its GP/OMM parser, epoch check, and rapid sampling.
GP/OMM describes orbital data; an epoch is its reference time. Sampling calculates positions at successive instants.
It shares the result model and renderers without applying seasonal dates or fictitious magnitudes.
Magnitude measures brightness.
SGP4 is a declared MIT-licensed dependency, checked against Vallado reference cases and Astropy coordinate frames.

`satcat.py` retains extended NORAD numbers and complete COSPAR identifiers, checks their consistency, and keeps PAY/R/B/DEB types distinct.
These types identify payloads, rocket bodies, and debris.
UNOOSA is administrative enrichment imported locally.
No official export format is claimed, and a missing extract does not establish non-registration.

The bundled copy is a declared selection from two CelesTrak groups.
Updates for both selections share an atomic generation containing GP, SATCAT, and provenance.
An atomic generation publishes this consistent set together.
The provider has specific rules: CSV/gzip, minimum frequency, immediate stop after non-200 status, and persistent blocking or pause state.
Offline mode remains absolute.

This decision costs an SGP4 dependency, a shorter epoch check, and a risk of missing passes between samples.
Illumination and Sun altitude are geometric conditions, without a detection guarantee.
No collision calculation or navigation use is provided.

See [the guide](../../SATELLITES.en.md) and [provenance](../../../src/gnu_astrolist/data/SPACE_OBJECT_SOURCE.md).
