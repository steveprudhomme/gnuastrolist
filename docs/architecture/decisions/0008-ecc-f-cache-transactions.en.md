# 0008 — ECC-F: serialise transactions and separate retention

[Version française](0008-ecc-f-cache-transactions.md)

- Date: 2026-11-17
- Status: selected for local ECC-F implementation
- Plan: `a814a49`, ECC-F.1 to ECC-F.5

## Context

Atomic renaming protects publication of a generation, a consistent set of cached files.
A cache stores reusable copies. Atomic publication makes the completed generation visible in one replacement.
It does not protect the decision before downloading: two processes can read the same provider state and send the same request.
Satellites and debris share their CelesTrak state; a separate lock per alias would leave this risk.
Historical generations accumulate without automatic retention, which determines which old copies remain.

## Decision

Use a stable `.catalog.lock` file per local cache.
A thread-reentrant section wraps an exclusive, non-blocking operating-system lock with a bounded waiting period.
Reentrance lets the same thread enter again.
Use `msvcrt.locking` on Windows and `fcntl.flock` on POSIX.
The descriptor, an open-file handle, is closed on every exit path.
Process termination releases the operating-system lock without manual cleanup. The file is never deleted.
After `fork`, inherited descriptors are closed in the child and local reentrance is reset without unlocking the parent.
`fork` creates a child process on supported systems.

Public functions validate parameters before any side effect, then call internal transactions protected by the common decorator.
A decorator wraps a function with shared behaviour.
Public signatures are preserved, and nesting `refresh_catalogs` with `refresh_satellite_catalog` remains reentrant.
`never/offline` avoids all creation and locking.
CelesTrak attempt state remains written before sending.
Existing delays, pauses, and blocks remain authoritative for request permission.

Provide `python -m gnu_astrolist.cache_admin` separately, with an explicit cache, simulation by default, and deliberate `--apply`.
Under the same lock, recalculate candidates and keep at least `keep >= 1` genuinely validated generations per family.
Satellites and debris form one family.
Reuse the same satellite-generation validator for reading and retention.
Reject any family without a valid fallback and any unrecognised, linked, special, or protected path.
Inspect generations only after acquiring the application lock; an active writer must be allowed to finish temporary files.
Require declared raw responses.
The only exception is SATCAT metadata without raw input, strictly identical to package metadata.
Remove only explicitly inventoried files, without recursive purging.
Retain provider state and the lock file.

## Consequences and limits

The global lock favours simplicity and provider safety over throughput.
A long update can cause another writer to fail after waiting 120 seconds.
Separate caches remain independent.
The lock is cooperative and intended for a private directory on a local filesystem.
It does not defend against an actor with the same modification rights.

Deletion is not a global transaction: failure can leave a generation partially removed.
The allowlist and rejection of unknown temporary files favour inspection over aggressive purging.
Offline reads do not reserve a generation for the calculation's duration: the user runs retention after this work.
The observation CLI starts no retention. CLI means command-line interface.
No installation change or external service is required.

## Verification

Deterministic offline tests use separate processes, a synthetic provider, abrupt termination, fallback, CelesTrak delays, corrupted generations, and protected paths.
See [CACHE.md](../../CACHE.en.md) for usage and limits.
Local Windows trials do not constitute execution of POSIX branches on Linux.
