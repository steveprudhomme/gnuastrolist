# ECC-F — Local cache, concurrency, and retention

[Version française](CACHE.md)

The cache stores rebuilt catalogue copies and their provenance.
A **generation** is a folder containing a copy, its metadata, and available source responses.
Files shipped with the software remain unchanged.

## Two commands at the same time

`if-stale` and `force` updates acquire the same exclusive cache lock, `.catalog.lock`.
A lock prevents simultaneous changes by cooperating writers.
It covers reading generations, reading and authorizing provider state, requests, reconstruction, and activation.
The general call and the satellite-specific call share this lock.
A nested call in the same thread can acquire it again without blocking itself.
Two different caches remain independent between processes.
Within one process, transactions also share the global astronomical context.

The maximum wait is 120 seconds.
After that, the call fails without entering the transaction. No lock bypass is attempted.
The operating system releases the lock when the process closes its file or stops, including after an abrupt interruption.
The file remains present: **never delete it** to unblock a command.
Its existence does not mean a process holds the lock.

`never` and `offline` neither acquire nor create a lock, and write no state.
They can still read validated local copies, without waiting for an ongoing network update.
Published generations never change their contents.
Publication continues to use atomic renaming, which avoids exposing a partially activated generation.

CelesTrak rules remain: at least two hours between GP requests and 24 hours for SATCAT.
Errors requiring a block still block; other failures cause a pause.
Request intent is recorded **before** the request.
An interrupted process therefore cannot let the next process ignore the interval.
Retention preserves `celestrak-state.json` byte for byte.

Modes, catalogues, and durations are validated before creating any folder or lock.
Generation reading and provider decisions then remain inside the protected transaction.

## Examine the cache before removing copies

This command is separate from preparing an observing session.
It contacts no provider. The folder is always required: there is no implicit purge of a personal cache.

1. Choose a local cache you control, outside Seestar archives.
2. Stop calculations and reports that use its older generations.
3. Examine the simulation, which creates neither a folder nor a lock file:

   ```powershell
   gnu-astrolist-cache --cache-dir local/catalog-cache --keep 2
   ```

4. Read `KEEP` and `WOULD REMOVE` lines.
5. If the result is suitable, explicitly request application:

   ```powershell
   gnu-astrolist-cache --cache-dir local/catalog-cache --keep 2 --apply
   ```

`--keep` must be an integer of at least 1. Its default is 1.
It counts **actually valid** generations per family.
Satellites and debris form one GP/SATCAT family.
A newer corrupt copy does not replace the last good copy in this count.
The validated retrieval date sets the order; names resolve ties.

Validation checks include SHA-256 hashes, schema, date, count, and content using existing parsers.
Population checks and the NORAD/COSPAR join still apply.
Present raw responses are also checked.
Only SATCAT sources without a raw filename and matching package metadata may lack a local raw response.
A declared but missing GP response makes a generation invalid for retention.
Different documentary provenance also makes it invalid.

If a family has no valid generation, the entire operation is refused.
Otherwise, surplus older copies and recognized but invalid generations are proposed for removal.
The requested count is a minimum of valid copies to retain.
It never justifies losing the last fallback copy.

## Rejected paths and application

The command accepts only generation folders named by cache writers: known family, timestamp, and hexadecimal identifier.
Inside a generation, it recognizes only expected artifacts, metadata, and declared source responses with names derived from their queries.
Known auxiliary files from HYG and Messier generators are accepted.

An unknown file, unexpected subfolder, or special file causes rejection before any deletion.
So do symbolic links, junctions, Windows reparse points, and files with multiple hard links.
These link types can redirect paths or share file contents.
`.pending-*` folders and interrupted state temporaries are left for human inspection.
They are never deleted automatically.
Unreadable metadata cannot authorize deletion of unidentifiable source responses.

The folder must already exist. A volume root and the home folder itself are rejected.
`--seestar-path DOSSIER` applies existing Seestar protection, including protection of a separate volume when applicable.
DOSSIER is the current French placeholder for folder.
When Seestar sources are part of the context, supply this option.
The command never searches for USB storage or discovers archives automatically.

`--apply` uses the update lock and calculates its plan after acquisition.
An earlier simulation can therefore differ.
If the lock already exists, the command protects its root, then waits without inspecting generations or writer temporaries.
After waiting, any remaining temporary file causes application to be refused.
Parent folders remain open during application.
Windows prevents their renaming. POSIX uses folder descriptors without following links to remove files.
Identities are checked again before each generation.
Files are removed individually, then the empty folder.
No general recursive deletion is used.
An interruption or error can leave a generation partially removed.
The command then stops. It does not promise a global rollback.

The model assumes a private local cache with cooperating writers.
It does not replace system permissions against a hostile user able to change these folders.
Do not use a network share: lock guarantees depend on its file system.
`never/offline` readers do not reserve generations after selecting them.
Run retention after those calculations finish.

## Local checks

ECC-F tests create only synthetic caches and responses.
They check reentrancy, exclusion between processes and threads, timeout, abrupt termination, and concurrent CelesTrak rules.
They also check reading then `if-stale` activation, retention under lock, rejected paths, and preservation of a genuine fallback.
The POSIX `fork` test runs only on corresponding systems.
Symbolic link creation may be unavailable for a Windows account.
Windows reparse rejection is also tested using simulated metadata.

These tests publish nothing.
They prove neither actual provider behaviour nor external scientific validation.
See the [ECC-F decision](architecture/decisions/0008-ecc-f-cache-transactions.en.md).

Local checks after three fixes from the independent review on 17 November 2026:
612 tests passed and five were skipped on Windows, with both Python 3.13.6 and Python 3.10.16.
Two ECC-F skips concern POSIX `fork` and symbolic link creation unavailable to this Windows account.
Coverage of the two new modules is 90%: retention 91%, lock 87%.
Ruff and targeted typing for these modules pass.
POSIX branches were reviewed without running Linux in this check.

## Lock order within one process

The CLI, direct updates, and applied retention acquire the application context before the cache lock.
CLI means command-line interface.
Catalogue validation can therefore re-enter its context without a circular wait with another thread.
Two concurrent regression tests check direct updates and retention.
The never/offline modes retain their return path without a cache lock.
