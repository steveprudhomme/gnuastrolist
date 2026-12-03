# ADR 0007 — Application service and shared report (ECC-G)

[Version française](0007-service-application-rapport.md)

- Status: accepted within the local scope of plan `a814a49`, under coordinator review.
- Date: 2026-11-17.
- Batches: ECC-G.1 to ECC-G.5.

An ADR records a design decision. CLI means command-line interface.

## Context

The CLI loaded data, coordinated calculations, and built report parameters twice.
PDF imported six private functions from text rendering.
Global IERS configuration changes survived a command and could affect later commands, including after failure.
IERS supplies Earth-orientation data.
ECC-A/C protections and existing public monkeypatches must remain operational.
A monkeypatch temporarily replaces an object during testing.
Astronomical engines are outside scope.

## Decision

Extract `ObservationApplication`, its typed request, and its explicitly injectable collaborators into `application.py`.
Injection means supplying the functions used by a component.
The service prepares a `ReportData` without a parser, terminal, or export.
The CLI remains the adapter for arguments, updates, catalogue context, command errors, and protected destinations.
It injects its current symbols on each invocation to preserve public monkeypatches.

Adopt a shared DTO in `report_data.py`. A DTO is a data transfer object.
Its `to_kwargs()` adapter preserves historical TXT/PDF APIs and domain-object identity.
An API is a programming interface.
Do not use `dataclasses.asdict`, which would make unnecessary deep copies of nested objects.
The service captures results in a tuple after limiting and annotation.
Rendering interfaces do not require immediate caller migration.

Move common formats, without rule changes, into public module `report_formatting.py`.
PDF depends on this API instead of text rendering.
Keep historical private aliases in `output.py` for compatibility.

Enclose IERS settings with `set_temp` and a reentrant lock, which allows the same thread to enter again.
The context covers all execution after CLI preflight checks; the service also uses it for direct calls.
Normal exit, `ValueError`, `RuntimeError`, or `SystemExit` triggers restoration.
The existing resource context remains independent and retains its restoration mechanism.

## Consequences and alternatives

The application has a testable boundary without the CLI or real astronomical calculation.
Injection involves several functions, but makes collaboration points visible; it avoids implicit resolution through global variables.
A utility module merely called from the former `_run` would have left most orchestration coupled to parsing and exports.

Directly replacing renderer signatures with the DTO would have broken callers.
The adapter enables gradual migration.
Deep-freezing all models would be more invasive and is unnecessary for this batch.

Astropy configuration remains global.
The lock protects only calls using our context; it does not isolate third-party code changing Astropy directly.
Internal IERS table caches are not reset.
No new promise of scientific accuracy or inter-process concurrency is made.
No engine, catalogue, service, or dependency is added.

## Evidence expected before integration

Deterministic tests cover the DTO, injected collaborators, successes and errors, nested contexts, and successive offline/simulated-online commands.
Also required: CLI/TXT/PDF regression checks, ECC-A/C protections, resources after error, and Ruff.
See [the application guide](../../APPLICATION.en.md) and dedicated ECC-G tests.
