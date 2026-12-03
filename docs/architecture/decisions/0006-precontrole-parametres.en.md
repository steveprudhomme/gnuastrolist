# 0006 — Shared numeric preflight checks and time grids

[Version française](0006-precontrole-parametres.md)

Status: accepted for ECC-C on 17 November 2026.

## Context

The CLI could update catalogues before discovering an exceeded time budget.
CLI means command-line interface. The budget limits the number of calculation instants.
Some steps caused division by zero or overflow instead of an input error.
Not all engines checked the site in the same way, particularly with an empty list.

## Decision

Group numeric domains, terrestrial site, UTC window bounds, and integer-microsecond budget calculation in `validation.py`.
UTC is the common time reference used internally.
The preflight check counts instants without allocating them.
The engine then generates the time grid using the same rule, including start and end.
A time grid is a sequence of calculation instants.
This prevents disagreement between validation and calculation.

The CLI also validates update settings before activating its IERS policy and calling providers.
IERS provides Earth-orientation data.
Readers retain their scientific catalogue validation.
No calculated result is replaced with a fictitious value when a parameter is invalid.

`models.py` can call these pure functions, whose results depend only on their inputs.
The `ObservationWindow` import in `validation.py` remains reserved for typing to avoid a runtime import cycle.
An import cycle occurs when modules depend on each other during loading.

## Consequences

APIs and the CLI share the limits described in [PARAMETRES.md](../../PARAMETRES.en.md).
An API is a programming interface.
The exact bound of 2,000 instants becomes usable.
Invalid settings are rejected before side effects.
A later scientific-content error does not constitute a transaction that rolls back previous operations.
Tests remain deterministic and offline, using synthetic archives.
