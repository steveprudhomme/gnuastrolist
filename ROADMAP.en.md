# Roadmap

[Version française](ROADMAP.md)

## Complete PDFs accessible from GitHub — DOC-PDF

- [x] DOC-PDF.1 — Prepare reference copies of both PDF manuals in `docs/manual/`.
      Preserve DITA sources and distinguish these copies from personal reports.
- [x] DOC-PDF.2 — Add direct PDF links near the beginning of both README files.
      Update the illustrated tutorial, publication guide, and change log.
- [x] DOC-PDF.3 — Generate manuals from current sources and check content, illustrations,
      accents, bookmarks, links, and absence of personal paths before publication.
- [x] DOC-PDF.4 — Document reconstruction and reference-copy hashes.
      Check archives and validation, then update the authorised GitHub branch and its PR.

Record the plan locally before editing. Merging into `main` remains a separate step.

DOC-PDF evidence: plan `a2bee22`; 33 documentation tests passed and one skipped.
All 42 XML files pass the official DITA 1.3 Base RELAX NG grammar.
Verified copies have 83 French pages and 79 English pages, each with 26 distinct illustrations.
Text, metadata, and URLs were checked for personal paths.
Hashes and checks are recorded in the [PDF manifest](docs/manual/manifest.json).

## Direct manual access from the README — DOC-REF

- [x] DOC-REF.1 — Add short manual access near the introduction in both README files.
      Link the guide readable on GitHub, the tutorial, and the four-format build instructions.
- [x] DOC-REF.2 — Update the illustrated path and change log in both languages.
      Distinguish the versioned manual from locally generated PDFs, without private or broken links.
- [x] DOC-REF.3 — Rebuild affected DITA topics and check links, language pairs, and sources.

Record this plan in a local commit before editing. No change to astronomical calculations.

Local evidence: plan `488009d`; 33 documentation tests passed, one skipped.
Links, language pairs, DITA topics, and Ruff are checked.

## DITA publication without LaTeX — DOC-PUB

Owner's request: publish both languages from the same DITA topics as PDF, HTML5,
man pages, and GNU Info. Local portable tools are authorised.
Record this plan in a commit before implementation.

- [x] DOC-PUB.1 — Compare the previous LaTeX manual with DITA topics and preserve
      useful procedures, examples, tables, illustrations, descriptions, and references.
- [x] DOC-PUB.2 — Create one publication map per language and one build command.
      Use DITA Open Toolkit PDF2 with Apache FOP and HTML5, without LaTeX.
- [x] DOC-PUB.3 — Reuse command topics for roff and generate Texinfo, then GNU Info,
      preserving Top, menus, hierarchy, cross-references, and image descriptions.
- [x] DOC-PUB.4 — Test output refusals, generator failures, and topic changes.
      Incomplete publication must fail explicitly.
- [x] DOC-PUB.5 — Generate in a fresh directory; check XML and the DITA grammar
      separately, open PDF/HTML/man/Info, and record checks for each language.
- [x] DOC-PUB.6 — After checking the new PDF, remove only the manual's LaTeX
      pipeline. Preserve other uses, if any, and historical validation records.
- [x] DOC-PUB.7 — Update contribution, publication, instructions, Markdown, CI,
      and the illustrated age-10 tutorial. Run pytest, Ruff, and applicable checks; commit locally.

Keep tools in `local/`, without system changes or remote publication.
Seestar archives remain read-only sources and are not used here.

## DOC-PUB — DITA publication without LaTeX, 3 December 2026

Plan recorded before code: `ba4f2ba`. The 18 topics in each language feed all four formats.
Notices retain scientific limits, rights, and the font licence.
The previous LaTeX chapters contained no independent editorial content to transfer.
The manual's LaTeX engine and files are removed; the previous command name remains a forwarding entry point.
Astronomical reports and calculations remain unchanged. No real Seestar storage is used.

### Application and publication tests

Python 3.11.9 and 3.13.6: 909 tests passed, 12 skipped, and 15 warnings per environment.
Coverage: 90.51%; global and critical floors pass.
After the final HTML styles, all 45 targeted tests pass in each environment, with one skipped.
Ruff, typing of the two configured modules, links, and the targeted secret check pass.

### Generated documents and readers

All 42 XML files pass the official DITA 1.3 Base RELAX NG grammars.
PDF2/FOP produces 82 French pages and 78 English pages.
Pages, accents, bookmarks, internal links, and 26 distinct illustrations per language are checked.
Local links are checked in all 19 HTML pages for each language.
The sampled paths work offline, with keyboard navigation and a 390-pixel screen width.
GNU Info opens Top, a menu entry, and a cross-reference in each language.
The four man pages open with man-db without warnings.
Results, files, and hashes are in the [versioned report](docs/publication/validation.json).

Beginner trials, complete accessibility audits, and formal ISO review remain open.
External supplementary links are not followed during the offline HTML trial.
No push, PR, GitHub setting change, or external scientific validation is performed.

## Bilingual and accessible writing rules — DOC-R

Owner's request: apply the GNU Rebuild The Sky rules to all documentation.
The GNU Astrolist tutorial remains understandable from age 10.
This plan is recorded before changes. Local work only.

- [x] DOC-R.1 — Record the bilingual scope in the persistent instructions.
      Cover guides, README files, notes, forms, help, and error messages.
- [x] DOC-R.2 — Assign the French and English charter to a documentation agent.
      Specify references, rules, and required evidence.
- [x] DOC-R.3 — Examine the ZIP without running its script. Document resources,
      their origin, and redistribution limits.
- [x] DOC-R.4 — Link the charter from entry points, contribution guidance,
      the PR template, and the illustrated tutorial. Prepare a checklist.
- [x] DOC-R.5 — Check links, consistency, and limits of claims.
      Keep local evidence without claiming formal conformance.
- [x] DOC-R.6 — Inventory existing content to revise and translate.
      Track migration, beginner trials, and accessibility reviews separately.
      Do not declare these complete merely because the charter exists.

Targets are WCAG 2.2 AA with criterion 3.1.5 AAA, CAN-ASC-3.1:2025,
Quebec school references, Simple French, and ASD-STE100 Issue 9.
Diátaxis organises the paths; troubleshooting remains accessible by symptom.
The formal ISO/IEC/IEEE 26514:2022 review remains open without the full text.

### Authorised migration of existing content — DOC-M

The owner also requests revision and translation of existing content.
Migration uses the DOC-R charter. Original legal texts remain unchanged;
bilingual explanations accompany them.

- [x] DOC-M.1 — Revise root documents and create their English versions.
- [x] DOC-M.2 — Revise user and data guides in both languages.
- [x] DOC-M.3 — Revise technical guides and decisions in both languages.
- [x] DOC-M.4 — Revise source notices and GitHub forms in both languages.
- [x] DOC-M.5 — Provide four Diátaxis paths and symptom-based troubleshooting in both languages.
- [x] DOC-M.6 — Check pairs, commands, examples, images, and local links.

Translations explain the French labels actually displayed.
They do not present an English interface as already available.
Translation alone cannot establish successful formal ISO review,
beginner trials, or audits of each format.

### OASIS DITA 1.3 structured manual — DOC-D

The owner explicitly adds OASIS DITA 1.3 to the manual.
Diátaxis organises needs; DITA structures topics and their assembly.

- [x] DOC-D.1 — Add DITA rules to the mandate and bilingual charter.
- [x] DOC-D.2 — Produce French and English topics and their maps.
      Link topics to documentary sources without silent divergence.
- [x] DOC-D.3 — Document reconstruction and validation limits.
      Distinguish well-formed XML from conformance to the DITA 1.3 grammar.
- [x] DOC-D.4 — Test the generated maps, identifiers, links, and topics.
      Check official grammars if available, without installing a service.

### Command manuals — DOC-U

The owner requests `man` pages suited to the command-line tool.

- [x] DOC-U.1 — Write French and English pages in roff man(1) format.
      Cover `gnu-astrolist` and `gnu-astrolist-cache` with their actual options.
- [x] DOC-U.2 — Explain usage, examples, files, limits, diagnostics, and Seestar protection.
      Keep options identical in both languages.
- [x] DOC-U.3 — Document how to read and locally install the pages.
      Do not describe `man` as available by default in PowerShell.
- [x] DOC-U.4 — Check option coverage, escaping, and links.
      Distinguish static checks from rendering with an installed man tool.
- [x] DOC-U.5 — Use bilingual DITA 1.3 sources for the man pages.
      Generate roff from these sources and check for divergence.
      Do not maintain a second independent text for the same manual.

### Manual PDF from TeX and LaTeX — DOC-P

The owner also requests PDFs produced from TeX/LaTeX if the tools are available.
TeX Live 2026 and XeLaTeX are available on this workstation; no installation is needed.

- [x] DOC-P.1 — Generate French and English LaTeX from the DITA maps.
      Include the user guides and both command references.
- [x] DOC-P.2 — Reuse versioned diagrams without copying the manual text.
      Document image conversions and offline reconstruction.
- [x] DOC-P.3 — Compile both PDFs without shell escape in the local project.
      Check pages, commands, and scientific characters.
- [x] DOC-P.4 — Document the PDF format's limits and the checks actually performed.
      Successful compilation does not constitute an accessibility audit.

### README with progressively detailed information — DOC-V

The owner requests an entry point understandable in less than 30 seconds.

- [x] DOC-V.1 — Present the mission, scope, and licence at the start.
- [x] DOC-V.2 — Show actual output, delivered features, prerequisites, and a reproducible quick start.
      Identify features that are only planned.
- [x] DOC-V.3 — State maturity, limits, update frequency, and existing channels without inventing them.
- [x] DOC-V.4 — Move detailed reference material into the manual without losing content.
      Maintain French/English links, DITA sources, and PDF exports.

## DOC-R to DOC-V — Local evidence, 3 December 2026

Plans recorded before implementation: `03dee68`, `9229cdd`, `23dfec3`,
`17bf431`, `52e91dd`, `0d24203`, and `61c32ac`.
The migration inventory tracks the 59 original documents.
The progressive README retains its previous reference in the user guide.
The documentation mandate includes the progressive presentation rule.

### Application and generator tests

Python 3.11.9 and 3.13.6: 886 tests passed, 11 skipped, and 15 warnings each.
Coverage is 90.51%; global and critical floors pass.
After the contents layout correction, all 23 targeted LaTeX tests pass in both environments.
Ruff, gradual typing of the two configured modules, and the targeted secret check pass.

### Documentation checks

Language pairs, local links, anchors, and reconstruction checks pass.
All 38 XML files pass the official DITA 1.3 Base RELAX NG grammar.
The four rebuilt man pages render without warnings with UTF-8 groff.
The XeLaTeX PDFs have 113 French pages and 109 English pages.
Every page has a checked rendering; no text extends outside the pages.
Final logs report no overflow or missing character.
Evidence is in `docs/dita/validation.json` and `docs/latex/validation.json`.

Beginner trials, full accessibility audits, and formal ISO review remain open.
Local checks prove neither GitHub publication nor external scientific validation.
No access to real Seestar storage; no change to astronomical calculations.

## Coordinates at the retained satellite maximum — SATPOS

Owner's request: make photographic positioning easier by displaying satellite
coordinates at “Instant position (local)”. The local plan was recorded before
implementation. After local completion, the owner authorises GitHub publication
of this work; merging remains a separate operation.

- [x] SATPOS.1 — Keep the topocentric azimuth and altitude already calculated
      at the same sample as the retained maximum, after field and illumination
      filters. Make fields optional to preserve existing calls.
- [x] SATPOS.2 — Display these coordinates to two decimal places with explicit
      labels in screen, TXT, and PDF output. Do not invent missing values or
      use start/end positions.
- [x] SATPOS.3 — Test synthetic geometries, ceiling, optical filter, missing
      values, mixed reports, and PDF; run pytest and Ruff.
- [x] SATPOS.4 — Add a SemVer fragment; update README, CHANGELOG, satellite
      guide, validation, and the age-10 tutorial with a versioned diagram.
      Explain axes and time without promising tracking or a successful photograph.

Local SATPOS evidence: plan `4b1e6e9` before code; 800 tests passed under
Python 3.11.9 and 3.13.6, eight skipped and 15 warnings each; coverage
90.51%, with global and critical floors met. Ruff, gradual typing, links,
and a targeted secret search passed. Archives checked, wheel installed offline,
synthetic PDF and diagram inspected. Coordinates change neither selection nor
the orbital source. No access to real Seestar storage.
The owner then authorises publication of the branch and a PR;
the five remote checks must be verified on the published commit.
Version remains 0.11.0; preview proposes 0.12.0; no merge or Release.

## Change-type versioning work — VERSION

The owner requests a system based on bugs, improvements, and new features,
then explicitly chooses SemVer. The system is prepared on a separate branch
from ALTMAX; its integration depends on PR No. 14. The plan is committed
before code. The tool creates no tag, Release, merge, or GitHub setting automatically.

- [x] VERSION.1 — Version the policy: bug → PATCH, compatible improvement and
      feature → MINOR, explicit breaking change → MAJOR. Keep the three
      categories separate in release notes.
- [x] VERSION.2 — Add public TOML fragments per change, validated without a new
      dependency, with a description and breaking-change marker.
      Initialise fragments for the ALTMAX ceiling and versioning system.
- [x] VERSION.3 — Provide a local tool: validation, next-number preview,
      explicit preparation of a dated release. Synchronise pyproject.toml,
      __version__, CHANGELOG, and processed fragments; default to no writes.
- [x] VERSION.4 — Protect against links, collisions, and concurrent changes;
      refuse preparation in a dirty copy and preserve existing files if
      validation or preparation fails. Do not touch archives.
- [x] VERSION.5 — Have CI check the policy and fragments, including a fragment
      requirement for code PRs and consistency of release-preparation PRs.
      Keep the five quality jobs and lockfiles.
- [x] VERSION.6 — Test categories, priority, breaking changes, refusals,
      preparation, and the CI guard in synthetic offline copies. Run pytest,
      Ruff, gradual typing, links, archive, and installation checks.
- [x] VERSION.7 — Update contribution guidance, PR templates, README, CHANGELOG,
      RELEASE, validation, roadmap, and the age-10 tutorial with a versioned diagram.
      Keep a separate branch based on ALTMAX. After local completion,
      the owner authorises GitHub publication of this work;
      merging remains a separate operation.

The project version does not change while this mechanism is introduced.
Future release preparation must be requested explicitly; development commits
remain grouped under “Non publié” until then.

Local VERSION evidence: plan `b508c05` before code; 795 tests passed on
Python 3.11.9 and 3.13.6, eight skipped and 15 warnings each. Combined
coverage 90.49%; versioning tool: 93.99% lines and 87.04% branches.
Ruff, gradual typing, links, targeted secret search, archives, and offline
installation passed. The source archive supports validation and preview
without installing the application. The 46 new tests use synthetic copies;
no real Seestar storage is used.
CI configuration is ready but has not run on GitHub for this work.
Publication, initially deferred, is then explicitly authorised by the owner
on 17 November 2026. A separate PR targets the ALTMAX branch while PR No. 14
remains open. Its remote checks must be verified after publication.
No tag, Release, or change to the current version number.

Integration authorised on 17 November 2026: the five checks for PR No. 14
are green on `ae13c05`, then it is merged into main through `cc6c670`.
PR No. 15, initially validated by five checks on `e25c041`, is retargeted
to main and updated with that merge. Its new checks must pass before
its own merge; main checks will be verified afterwards.

## Altitude ceiling work — smart telescopes (ALTMAX)

Owner's request: choose a maximum altitude, for example 80°, to avoid the
area near the zenith. The local plan is recorded before new tests and code.
The owner then authorises GitHub publication of the feature;
merging into main remains a separate operation.

- [x] ALTMAX.1 — Add `--max-altitude`, with an effective default ceiling of 90°;
      preserve old commands, the `--fov-v` alias, and Python calls.
- [x] ALTMAX.2 — Build the field between minimum and maximum without moving
      the lower bound. Accept 0 ≤ minimum ≤ maximum ≤ 90 and reject NaN,
      infinity, and invalid types before network, cache, calculation, or export.
- [x] ALTMAX.3 — Preserve the historical `--alt-center` setting without a new
      ceiling. Reject explicit `--alt-center`/`--max-altitude` combinations
      to avoid an ambiguous ceiling. Add the field to the service request
      without breaking its existing positional arguments.
- [x] ALTMAX.4 — Check fixed objects, small bodies, satellites, and debris
      through the shared field. Keep inclusion when at least one sampled time
      is in the field: this work neither guarantees a whole exposure below
      the ceiling nor controls the telescope.
- [x] ALTMAX.5 — Test bounds, refusals before side effects, compatibility,
      service, and screen/TXT/PDF output with synthetic data and no access
      to real Seestar storage. Run pytest, Ruff, and suitable checks.
- [x] ALTMAX.6 — Update README, CHANGELOG, PARAMETRES, validation, release
      guidance, and the age-10 tutorial with a versioned diagram.
      Check archives; commit the result and evidence locally.

Local ALTMAX evidence: plan `3d84a0b` before code; 749 tests passed on
Python 3.11.9 and 3.13.6, eight skipped and 15 warnings each; coverage
90.38%. After placing the note on the PDF's first page, 38 targeted tests
pass on both versions. Ruff, gradual typing, links, and archives passed;
diagram and PDF inspected. Wheel run outside the source tree with screen,
TXT/PDF, and a 20°–80° field. These checks took place locally before
publication; PR CI results are checked after publication. No access to real
Seestar archives. Weather issue No. 13 is separate from this work;
no weather fix is included.

## Improvements approved after the ECC audit — 17 November 2026

The owner approves the nine suggestions from the local audit of `main` at
commit `db2f48b`. Their permanent identifiers are **ECC-A to ECC-I**.
This plan is recorded before any implementation; boxes stay open until
their criteria are verified.

**ECC-D to ECC-I are completed in [PR No. 12](https://github.com/steveprudhomme/gnuastrolist/pull/12).**
716 local tests passed under Python 3.11/3.13, five remote checks green
on `a3804fe`; see the newly authorised integration below. ECC-A is merged
into `main` through [PR No. 9](https://github.com/steveprudhomme/gnuastrolist/pull/9), commit `1d75522`.
ECC-B is merged into `main` through [PR No. 10](https://github.com/steveprudhomme/gnuastrolist/pull/10),
commit `7f3b4d0`. ECC-C is merged through
[PR No. 11](https://github.com/steveprudhomme/gnuastrolist/pull/11), commit `b75f5d7`.
PR No. 12 combines ECC-D to ECC-I on that `main` base, with the five checks
verified again before merging. After its integration, all ECC-A to ECC-I
work is together in `main`.
Choose the first incomplete work package in order:
ECC-A, ECC-B, ECC-C, ECC-D, ECC-E, ECC-F, ECC-G, ECC-H, ECC-I.
For each request for the next step, explicitly state the use of ECC and
the work identifier, based on the boxes actually completed.

The [ECC development method](docs/DEVELOPPEMENT_ECC.en.md) describes the context,
shared checks, and limits of this agreement. ECC-D to ECC-I extend some existing
tasks: preserve cross-references and avoid counting the same work twice.
The work below concerns local development; it does not itself authorise
publication or changes on GitHub. Specific publication instructions for
ECC-A, ECC-B, and ECC-C are recorded below; every merge remains separate.

### ECC-A — Preserve inputs and make exports reliable — high priority

Detailed execution plan, to commit and publish **before new tests and code**,
as instructed by the owner on 17 November 2026:

- [x] ECC-A.0 — Publish this plan's commit on the dedicated branch and verify
      its remote hash before any implementation.
- [x] ECC-A.1a — Centralise checks for the seven local inputs: configuration,
      asteroid/comet orbits, CBAT observations, GP elements, SATCAT, and UNOOSA.
      Check TXT/PDF destinations against each other, application resources,
      and the cache used; reject resolved collisions and physical identities.
- [x] ECC-A.1b — Run these checks before updates, weather, and calculations,
      then before publishing each report. Reject linked/junction outputs,
      special files, and invalid parents; preserve Seestar protection.
- [x] ECC-A.2a — Refuse an existing report by default. Add `--overwrite` to
      explicitly allow replacement of ordinary reports only; this option
      bypasses no input, cache, or archive protection.
- [x] ECC-A.2b — Write TXT and PDF into a temporary file in the destination
      folder, then publish each file atomically after validation. On writing
      or publication failure, preserve its old report and clean up the temporary
      file. Prevent concurrent overwriting without authorisation.
      Atomicity applies to each file, not to the TXT/PDF pair.
- [x] ECC-A.3a — Write ECC regressions first: seven inputs × two outputs,
      TXT/PDF collisions, relative paths and aliases, hard links and junctions,
      refusals before side effects, explicit replacement, and writing/publication failures.
      Use only synthetic files and archives on local storage.
- [x] ECC-A.3b — Check terminal/TXT/PDF, simulated USB protections, full tests,
      Ruff, links, distribution contents, and installation outside the source tree;
      inspect the diagram and a demonstration PDF report.
- [x] ECC-A.3c — Update README, CHANGELOG, architecture, Seestar guides,
      ECC development, and validation. Explain replacement in the age-10 tutorial
      with a versioned SVG image. Publish code and documents on the dedicated
      branch and open a PR; merging that PR remains a separate step.

ECC-A tracking: plan `8276bb4` published before code, fix `f37c3c0`, PR No. 9.
Local validation: 385 tests passed, three skipped, 26 known warnings;
Ruff, links, distributions, and installation outside the source tree passed.
Remote results are recorded separately in [VALIDATION.en.md](docs/VALIDATION.en.md).

ECC methods: `python-testing` (regression before fix), `python-patterns`
(shared checks), `security-review` (destinations/inputs/USB), and
`verification-loop` (final validation). This instruction authorises publication
of the ECC-A plan and changes, with development kept in the local copy.

- [x] ECC-A.1 — List all input and output files; reject input=output and TXT=PDF
      before any side effect, using relative paths, resolved paths, and applicable
      file/link identities.
- [x] ECC-A.2 — Make TXT atomic, define an explicit report replacement policy,
      and preserve inputs and old reports on error. Preserve all Seestar protections.
- [x] ECC-A.3 — Add regressions for configuration=export and writing collisions/
      failures using synthetic sources. Check terminal, TXT, and PDF results,
      then document them in the illustrated tutorial.

### ECC-B — Make weather data reliable — high priority

Tracking: plan `af9a639` published before code, fix `3a17ac2`,
[PR No. 10](https://github.com/steveprudhomme/gnuastrolist/pull/10).
Local validation: 456 tests passed, three skipped, 27 IERS/ERFA warnings;
Ruff, links, archives, and installed trials outside the source tree passed.
The fix's five GitHub checks passed; see [VALIDATION.en.md](docs/VALIDATION.en.md).

Detailed plan requested on 17 November 2026, to commit and publish before new
tests and code. ECC methods: `python-testing`, `python-patterns`,
`security-review`, and `verification-loop`, adapted to Python/Windows.

- [x] ECC-B.0 — Publish this plan on a dedicated branch and verify its remote
      hash before any implementation. ECC-A is now merged into `main` through
      PR No. 9; preserve its export protections.
- [x] ECC-B.1a — Limit weather HTTP responses to 2 MiB and series to
      1 000 samples. Validate JSON, structures, numeric types, finite values,
      domains, and units when supplied. Normalise expected transport/data
      errors without catching every exception.
- [x] ECC-B.1b — Validate timestamps, distinct times, and series lengths.
      Preserve explicit UTC offsets; reject impossible or ambiguous civil
      times rather than inventing an instant. Keep labelled fallback periods
      when solar times are missing.
- [x] ECC-B.2a — Keep measurements by time and calculate dew only from complete
      temperature/dew-point/humidity triplets. Stop pairing lists after
      independently removing their null values.
- [x] ECC-B.2b — Preserve independent valid variables, report partial data,
      and do not invent averages or low risk without measurements. Discard
      inconsistent-length series, never silently truncate them;
      omit isolated invalid values.
- [x] ECC-B.2c — Isolate both providers and both periods. A weather failure
      must not remove the astronomical list or valid data from the other source.
      Recognise availability of any displayable variable, even without clouds
      or seeing. Preserve the network prohibition of `--offline`.
- [x] ECC-B.3a — Write regressions first: null seeing, misaligned dew values,
      invalid JSON/structures, non-finite or out-of-domain values, units,
      inconsistent series, dates/offsets/DST, duplicates, size limits, and failures.
      Also check that an unexpected programming error remains visible.
- [x] ECC-B.3b — Test terminal/TXT/PDF with synthetic partial and unavailable
      forecasts. Check catalogues and ECC-A protections, then run the full suite,
      Ruff, links, build, and installation outside the source tree.
- [x] ECC-B.3c — Update README, CHANGELOG, architecture, validation, and ECC
      development guides. Add a weather guide and an illustrated age-10 tutorial
      explaining missing measurements, warnings, and fallback periods.
      Publish code and Markdown, open a PR, and verify its five checks;
      merging into `main` remains separate. No trials on the real USB drive.

The owner's instruction authorises publication of the ECC-B plan and changes
developed in the local copy. The weather archive, new providers, new catalogues,
and GitHub settings remain outside this work.

- [x] ECC-B.1 — Validate structures, types, finite numbers, and domains in
      Open-Meteo/7Timer responses. Bound their size and handle data errors
      without hiding programming errors.
- [x] ECC-B.2 — Align temperature, dew point, and humidity by time; calculate
      dew using compatible measurements and report partial data without
      pairing different times.
- [x] ECC-B.3 — Test at least four degraded cases: null seeing, shifted missing
      values, invalid structure, and oversized response. Preserve the astronomical
      list when a provider fails. Document warnings and the tutorial.
      The weather archive remains separate work.

### ECC-C — Validate parameters before processing — high priority

Tracking: plan `d9545c5` published before code, fix `3eb2da9`,
[PR No. 11](https://github.com/steveprudhomme/gnuastrolist/pull/11) dependent
on PR No. 10. Local validation: 564 tests passed, three skipped,
27 IERS/ERFA warnings; Ruff, links, archives, and installed trials passed.
The fix's five GitHub checks passed; see
[VALIDATION.en.md](docs/VALIDATION.en.md). No merge was performed for this work.

Detailed plan dated 17 November 2026, to commit and publish before new tests
and code. Since ECC-B (PR No. 10) is not yet merged, ECC-C starts from its
published branch. Its PR will target that branch while the dependency stays
open. This work authorises no ECC-B or ECC-C merge.

- [x] ECC-C.0 — Publish the plan commit and verify its remote hash before any
      implementation; use ECC methods `python-testing`, `python-patterns`,
      `security-review`, and `verification-loop`.
- [x] ECC-C.1a — Centralise finite numbers and domains: latitude ±90°,
      longitude ±180°, azimuths 0–360°, field altitudes 0–90°, Sun ±90°,
      terrestrial site −1 000 to 10 000 m, and finite magnitude without an imposed
      bound. Also reject booleans and non-numeric types in numeric APIs.
- [x] ECC-C.1b — Define a representable step from 1 microsecond to 24 hours,
      shared by engines, and count times exactly in UTC with inclusive bounds:
      at most 2 000 for fixed objects/small bodies and 20 000 for satellites.
      Reject exceeded budgets before allocation; respect actual durations
      during clock changes.
- [x] ECC-C.1c — Validate positive finite ages bounded by representable
      `timedelta` days, plus keys, types, and CLI/JSON setting priority.
      Reject JSON booleans, empty cache paths, and invalid values before
      calling catalogue updates.
- [x] ECC-C.2a — Precheck CLI numbers, calendar, field, budgets, and configuration
      before IERS updates, catalogue updates, weather, calculations, and exports.
      Keep ECC-A destination protections.
- [x] ECC-C.2b — Reuse checks in fixed-object, small-body, satellite, and Moon
      APIs, even for an empty object list. Keep user messages in French
      and do not hide unexpected errors.
- [x] ECC-C.3a — Write regressions first: NaN/infinity, 1e-20-minute step,
      extreme values, exact limits and excesses, invalid windows/DST,
      invalid configuration, and proof that side-effect operations are not called.
- [x] ECC-C.3b — Check valid commands, terminal/TXT/PDF, preservation of synthetic
      reports/archives, full tests, Ruff, links, distributions, and installation
      outside the source tree. No trials on the real USB drive.
- [x] ECC-C.3c — Update README, CHANGELOG, architecture, validation, and the ECC
      guide. Add a parameter guide and diagram to the age-10 tutorial.
      Publish code and Markdown, open the ECC-B-dependent PR, and verify its
      five checks; record the dependency before any eventual merge.

This precheck covers parameters and configuration. Scientific validity and
catalogue file contents remain checked by their readers/engines. The owner's
instruction authorises publication of the plan and locally developed ECC-C
work, without external service installation, GitHub settings, or remote merge.

- [x] ECC-C.1 — Define floating-point domains per parameter and reject
      NaN/infinity, steps that become zero after conversion, and exceeded sampling budgets.
- [x] ECC-C.2 — Run these checks before network, cache, and export;
      check each engine family and configuration inputs.
- [x] ECC-C.3 — Test infinite and 1e-20-minute steps in particular; provide
      readable user errors and document limits in the tutorial.

### ECC-D — Reproducible environment and release — high priority

## Approved autonomous execution of ECC-D to ECC-I — 17 November 2026

The owner requests completion of the six work packages, with plan committed
and published before code, then tests, illustrated tutorial, and publication
at each package. Work starts from ECC-C (`bd53ad3`), whose PR No. 11 still
depends on ECC-B (PR No. 10). The new PR will target ECC-C while those
dependencies remain unintegrated. No remote merge or GitHub protection changes included.

- [x] ECC-DI.0 — Publish this detailed plan and verify its remote hash before
      new tests, development dependencies, and code.
- [x] ECC-DI.1 — Use ECC methods for Python testing, security review,
      architecture, and verification. Separate independent exploration,
      implementation, and review into distinct local copies where this reduces
      blind spots; keep decisions and integration with the lead.
- [x] ECC-D.4 — Add NumPy directly, an isolated development environment without
      system packages, and version/hash lockfiles for Windows/Linux,
      Python 3.10/3.13. Install only necessary tools and dependencies in local
      project environments, never globally.
- [x] ECC-D.5 — Add lockfile reconstruction with a versioned resolver;
      check the installed environment, archives, and ten offline selections.
      Produce a dependency inventory with licences and distribution hashes
      without claiming to sign a release.
- [x] ECC-E.4 — Measure line and branch coverage; choose a demonstrated initial
      floor and stronger targets for critical paths. Add useful regressions
      when needed, not tests that mirror implementation.
- [x] ECC-E.5 — Add gradual typing for manageable components, relevant Ruff
      checks, dependency checks, and secret searches without displaying contents.
      Bound job durations and use lockfiles in Windows/Linux 3.10/3.13 CI.
      Distinguish local examination from current online audits;
      do not disable a check to make it green.
- [x] ECC-F.4 — Add an interprocess cache lock covering reading, authorisation,
      request, and activation, with reentrancy and release after failure.
      never/offline modes create neither state nor lock; CelesTrak rules
      still apply with two concurrent processes.
- [x] ECC-F.5 — Add a local cache-retention command: dry run by default,
      explicit application, at least one valid generation per family,
      rejection of linked, unknown, or Seestar-protected paths. Test concurrency,
      abrupt shutdown, and retention only on synthetic copies.
- [x] ECC-G.4 — Introduce an application service and shared report object
      without breaking CLI/TXT/PDF. Move shared formats behind a public API
      instead of importing private functions between renderers.
- [x] ECC-G.5 — Restore the IERS context after success and error, with tests
      for successive calls, errors, and resources. Document an architecture
      decision before integration and keep ECC-A/C numeric and destination checks.
- [x] ECC-H.4 — Add frozen reference topocentric satellite positions calculated
      through a chain independent of the current Astropy transformation
      (for example Skyfield), from licensed public sources. Provide generator,
      versions, dates, conventions, hashes, and tolerances;
      do not present these calculations as real observations.
- [x] ECC-H.5 — Add reproducible time/memory measurements for combined catalogues,
      satellites, reports, and synthetic Seestar inventories, with budgets based
      on measurement and stable CI checks. Ordinary tests remain fully offline.
- [x] ECC-I.6 — Reconcile completed tasks and their ECC cross-references;
      complete SPDX notices for verified original files without inventing owners.
      Check data notices without assigning them a new licence.
- [x] ECC-I.7 — Update privacy (providers/cache/reports), the version-derived
      User-Agent, governance, and release of the ten catalogues. Examine old
      tracked reports without publishing their contents; replace their example
      role with documented synthetic files. Do not rewrite history, fabricate
      a signature, or claim a private channel is active.
- [x] ECC-DI.2 — At each package: update README, CHANGELOG, ROADMAP, and relevant
      guides; add a diagram to the age-10 tutorial; run relevant checks,
      record results, commit, and publish the branch.
- [x] ECC-DI.3 — Finish with independent review, full suite, typing, coverage,
      audits, archives, and installation outside the source tree. Inspect diagrams
      and a PDF. Publish a detailed PR targeting ECC-C and verify all remote
      checks on the latest commit before concluding.

The instruction authorises these necessary local installations and publication
of the six packages, but no permanent external service, GitHub setting, or merge.
Online access serves only dependencies, public references, version audits,
and authorised publication; no Seestar inventory is transmitted.
The real USB drive will neither be browsed nor modified.

### ECC-D — Initial criteria retained

- [x] ECC-D.1 — Create a clean environment without system packages and obtain
      a successful dependency check independent of other software.
- [x] ECC-D.2 — Declare NumPy as a direct dependency and define constraints/
      lockfiles suited to supported platforms and Python versions,
      with a documented update procedure.
- [x] ECC-D.3 — Build and check archives; install the wheel outside the source
      tree and exercise the ten selections and offline exports. Update guides;
      extend the existing lockfile and conditional SBOM task without duplication.

ECC-D evidence (17 November 2026): plan `a814a49` published before code;
566 tests passed, three skipped under isolated Python 3.13.6; baseline suite
564 passed plus two release contracts under 3.10.16. Four hashed lockfiles,
dependency check, wheel/sdist, and a 12-component inventory verified.
Ten selections and offline TXT/PDF from the wheel outside the source tree;
ECC-D diagram inspected.

### ECC-E — Strengthen automated checks — medium priority

- [x] ECC-E.1 — Measure coverage and branches, then set justified targets
      for critical paths and audit regressions.
- [x] ECC-E.2 — Gradually introduce type checking and relevant Ruff rules
      without a general rewrite or tests mirroring implementation.
- [x] ECC-E.3 — Prepare dependency/secret checks, bounded CI durations, and
      a matrix consistent with stated Python support. Document commands
      and distinguish local checks from executed remote results.

ECC-E status: initial coverage 90%, global threshold 88%, critical paths 90%;
validation typing and Ruff rules checked. Python 3.13 audit has no known advisories.
Python 3.10 audit fails (Pillow/filelock); fixes require Python 3.11.
Compatibility change requested from the owner; no advisories suppressed.

### ECC-F — Coordinate and control caches — medium priority

- [x] ECC-F.1 — Use an interprocess lock to protect the shared provider-state
      reading, authorisation, request, and writing transaction.
- [x] ECC-F.2 — Test two simultaneous commands and an interruption with a
      simulated provider; check delays, blocking, and fallback without real requests.
- [x] ECC-F.3 — Define configurable retention with purge dry run, preservation
      of the latest valid cache, and Seestar protections. Document use in the
      illustrated tutorial and update guide.

### ECC-G — Separate orchestration, report, and context — medium priority

- [x] ECC-G.1 — Define a testable application service and shared report model;
      document the decision before targeted refactoring.
- [x] ECC-G.2 — Reduce dependencies on private functions between renderers
      and restore IERS context after success or error.
- [x] ECC-G.3 — Preserve CLI, TXT, and PDF through existing tests and necessary
      regressions. Update the architecture diagram and relevant guides
      without overloading the beginner path.

### ECC-H — Scientific validation and performance — medium priority

- [x] ECC-H.1 — Extend external references, including full satellite passes,
      with site, epoch, conventions, hashes, and tolerances; keep existing
      Horizons, USNO, and Vallado references.
- [x] ECC-H.2 — Check temporal and sampling limits; measure time/memory for
      combined catalogues, satellites, large reports, and large synthetic
      Seestar inventories, then set measured budgets.
- [x] ECC-H.3 — Document precision, warnings, and limits with illustrated
      examples; do not present tests as a detection guarantee or exhaustive
      observational validation.

### ECC-I — Documentation and open-source practices — medium priority

- [x] ECC-I.1 — Reconcile completed tasks (notably asteroids and controlled
      updates), preserve history, and link SPDX, dependency, and release debt
      to the corresponding ECC work packages.
- [x] ECC-I.2 — Extend the release checklist to ten selections; keep a short
      beginner path with versioned images and separate the technical log
      from user instructions.
- [x] ECC-I.3 — Update privacy for catalogue providers and align the User-Agent
      with the package version.
- [x] ECC-I.4 — Check SPDX notices with actual owners, attributions, and data
      terms. Examine old tracked reports and the scope of a secret/history
      review without publishing private data.
- [x] ECC-I.5 — Record governance and security checks still to verify on GitHub;
      defer remote operations until explicit instruction and never fabricate
      an attestation or signature.

## Publication fix — GP dates under Python 3.10, PR No. 7

- [x] Identify the CI validation failure for long fractional seconds.
- [x] Validate the calendar without imposing `datetime` 3.10 fraction limits;
      pass the full epoch to Astropy without altering data.
- [x] Check different fraction lengths and the four Python/OS platforms
      before merging the PR; document the publication result.

Fix `9cc0d57`: 350 local tests passed, one skipped. The five PR No. 7
checks passed on GitHub, including Windows/Linux on Python 3.10 and 3.13
and distribution building.

## Artificial satellites and debris work — COSPAR, SATCAT, and UN register

- [x] Examine official sources and distinguish identification, administrative
      register, and orbital elements needed for passes.
- [x] Record this plan before development.
- [x] Check formats, rights, and CelesTrak/SATCAT/UNOOSA access;
      keep local responses and hashes without copying protected content.
- [x] Add satellite and debris selections with extended SATCAT/NORAD numbers
      and COSPAR international identifiers; keep types and objects distinct.
- [x] Read GP elements in JSON/OMM, propagate with SGP4 in TEME,
      calculate topocentric Alt/Az with a suitable step and explicit age limit.
- [x] Distinguish geometric presence, sunlight, and optical visibility;
      invent no magnitude, seasonal date, or collision calculation.
- [x] Link SATCAT and UNOOSA register information through exact identifiers;
      document local import format if no usable official export is validated.
- [x] Integrate mixed selections, screen/TXT/PDF reports, and explicit Seestar
      identities, always without writing to source archives.
- [x] Extend configurable updates to satellite elements and available metadata;
      preserve atomic cache, fallback, and offline mode.
- [x] Test parsers, epochs, reference SGP4 conics, frames, filters, identities,
      missing data, updates, and exports offline.
- [x] Update Markdown, the illustrated age-10 tutorial, packages, and local
      checks before the final commit, without pushing.

Prior plan: 764f819. Partial GP/SATCAT copy and local UNOOSA import completed;
limits and sources are documented in docs/SATELLITES.en.md.

COSPAR is an object designation; SATCAT describes tracked objects; the UN
register is administrative. Neither of the latter two alone replaces current
ephemerides. The actual scope of copies and unavailable sources must be
clearly stated.

## Configurable startup updates — all evolving sources

Request dated 2026-11-17, implemented locally. Modes and delays are described
in docs/CATALOG_UPDATES.en.md. Prior plans: 051be12 then d35bc21.

- [x] Record this work's plan before implementation.
- [x] Cover GCVS, OpenNGC (Messier/Caldwell/NGC), SIMBAD supplements,
      HYG (Bayer/Flamsteed), JPL asteroid orbits, and MPC comet orbits. Treat
      CBAT as local observations until structured access is validated;
      state that limit explicitly rather than claiming a fictitious update.
- [x] Make generators reusable from the installed package without depending
      on the repository's scripts directory; preserve existing commands.
- [x] Define a per-source policy: configurable maximum age, initially proposed
      as 24 h for comets. Do not confuse download date with orbital epoch
      or impose the same frequency on fixed catalogues.
- [x] Offer a startup option “never / if stale / forced” and per-catalogue
      delays; document their priority over local configuration.
- [x] Make `--offline` an absolute download prohibition, even with a forced
      update request; explain the combination.
- [x] Keep bundled resources intact; download only into an application-local
      cache, outside any protected Seestar source drive.
- [x] Validate format, units, counts, hash, and provenance before atomic
      replacement; keep the latest usable copy and minimal history.
- [x] Respect MPC, CBAT, and JPL limits and rights; use sequential connections,
      timeouts, and bounded retries without per-object requests.
- [x] Display the copy used, its age, updates performed, and network failures;
      reject an unusable orbit rather than hiding it.
- [x] Test simulated time, settings, failures, corrupt cache, offline mode,
      and Seestar protections; complete the illustrated tutorial and Markdown.

Comet plans: 75cee35. MPC catalogue and local CBAT import completed;
automatic access to CBAT observations remains deferred without a validated interface.

## Comet work — MPC and CBAT information

- [x] Examine moving-object engines and available official formats.
- [x] Record this plan locally before implementation.
- [x] Check MPC/CBAT roles, file access, units, dates, and rights;
      preserve retrieved sources and hashes.
- [x] Add the `comets` selection, local MPC orbital-format import, and a
      redistributable copy if available; clearly identify inaccessible sources.
- [x] Propagate elliptical, parabolic, and hyperbolic orbits without applying
      the asteroid H-G model; check epochs and convergence.
- [x] Distinguish estimated total comet magnitude from V magnitude;
      keep dated CBAT observations separate from forecasts.
- [x] Match CBAT data by explicit designation without inventing a measurement
      or merging fragments; provide local import if necessary.
- [x] Combine comets and other catalogues, screen/TXT/PDF, and read-only
      Seestar checks, with simultaneous filters and a reference time.
- [x] Test formats, conics, filters, missing sources, identity, reports,
      and independent reference cases offline.
- [x] Update Markdown, add an illustrated age-10 tutorial, check distributions
      and installation, then record this work locally.

Constraints: no CBAT subscription bypass, no other-band magnitude labelled V,
no implicit runtime download, and no Seestar writes.

## Asteroid work — orbital catalogue and changing positions

- [x] Examine the current engine and identify calculations reserved for fixed objects.
- [x] Record this plan before development.
- [x] Check public orbital sources, units, terms of use, and currency;
      version a useful numbered selection with its hash, and offer local-copy
      import to extend it.
- [x] Add `--objects asteroids` with offline orbital propagation, light-time
      correction, topocentric position at each time, and magnitude estimated
      from available H/G parameters.
- [x] Define and display model validity; reject dates too far from the
      elements. Never present fixed coordinates or H magnitude as the observed
      asteroid's position or apparent brightness.
- [x] Filter samples where field and magnitude conditions hold simultaneously;
      sort by estimated brightness in the field, keep the reference date,
      and do not reuse fixed-object seasonal/opposition dates.
- [x] Allow mixed selections and terminal/TXT/PDF reports with distinct
      minor-body identifiers for Seestar, always read-only.
- [x] Compare calculated positions against an independent reference, then test
      synthetic orbits, filters, time limits, import, and offline exports.
- [x] Document limits in Markdown and the illustrated age-10 tutorial;
      check packages and record local commits without pushing.

Prior plan: `02cd97d`. First selection: 1 000 JPL numbers, extensible through
local JSON. Validation and limits in [docs/ASTEROIDS.en.md](docs/ASTEROIDS.en.md).
Perturbed propagation, comets, unnumbered objects, and automatic orbital updates
remain outside this work.

## Bayer and Flamsteed work — local stellar selections

- [x] Examine models, multiple selection, and Seestar protections.
- [x] Record the plan in a commit before development.
- [x] Choose an attributable, redistributable stellar source; check its
      Bayer/Flamsteed fields, coordinates, magnitudes, and licence. Keep a copy
      in the local project with documented revision and hash.
- [x] Generate two reproducible selections without inventing designations
      or substituting another band for V. Distinguish these naming systems
      from a complete inventory of all stars.
- [x] Add `--objects bayer` and `--objects flamsteed`, alone or combined;
      merge the same star by stable source identifier, keep secondary names,
      and assume no cross-identity with GCVS or NGC.
- [x] Display designations and provenance in screen/TXT/PDF reports;
      handle Bayer/Flamsteed names and explicit variants in Seestar without
      changing archives or inferring matches by position.
- [x] Replace PDF fonts lacking the Greek alphabet with DejaVu Sans regular/
      bold, redistributed unchanged with their notices. Check glyphs,
      preservation of Greek letters, and inclusion in packages.
- [x] Test real reference data, synthetic generation, duplicates, filters,
      reports, read-only behaviour, and offline distribution.
- [x] Update Markdown and the age-10 tutorial with an image;
      run local checks and record this work without pushing.

Prior plans: `691f039`, then `d5c94af` for Greek fonts.
Results: 102 tests passed, one skipped, thirteen IERS warnings; Ruff,
structure, distributions, and installation outside the source tree checked.
Data and fonts retain their licences and hashes. No remote publication.

## PR No. 6 finalisation — Windows tests and accessible tutorial

- [x] Identify the Windows export refusal: code on D:, synthetic pytest
      archives on C:, therefore correct protection of the entire C: volume.
- [x] Record this plan before the fix.
- [x] Place CI temporary files in the working directory to test local
      copies on the same volume without weakening protection.
- [x] Explicitly create the temporary-file parent in a fresh copy before
      running pytest; check a local scenario without a pre-existing parent.
- [x] Add an explicit test protecting a separate Windows volume.
- [x] Add an age-10 beginner path, a simple image, and persistent
      documentation instructions; update relevant Markdown files.
- [x] Check local tests: 90 passed, one skipped, ten IERS warnings.

Prior plan: `de320c5`. The five new GitHub checks must pass before the
authorised merge. The result and final merge status are available in
PR No. 6; the first CI results do not validate this fix.

## Seestar S50 work — read-only archive presence

- [x] Examine code and the authorised MyWorks root without external writes.
- [x] Record the plan before development.
- [x] Add `--seestar-path CHEMIN` and a read-only inventory of local
      acquisitions; ignore links/junctions and handle access errors without
      treating an incomplete check as certain absence.
- [x] Identify objects by explicit catalogue names in acquisition files;
      use known Messier/Caldwell/NGC matches without arbitrary matching
      by position or common name.
- [x] Distinguish archive found, no archive found, and incomplete check.
      A file's presence establishes neither photograph quality nor scientific
      completion; an empty folder is insufficient.
- [x] Add status to screen, TXT, and PDF reports; preserve existing output
      without this option. Prohibit reports/caches beneath the protected
      root, including through links or the current directory.
- [x] Test identifiers and aliases, false positives, empty folders, errors,
      links, and absence of writes. Use local synthetic archives.
- [x] Document limits, privacy, and the procedure in Markdown and the
      illustrated tutorial; check archives and commit locally.

Prior plan: `a52ad62`. Local results: 89 tests passed, one symbolic-link test
skipped due to missing Windows permission, ten IERS warnings. Junctions are
checked separately with synthetic attributes. The real scanner was tried
read-only; reports stay in `local/`. Ruff, structure, distributions, and
installation outside the source tree checked. No remote publication or
personal acquisition data in the repository.

## Multiple-catalogue work — local command line

- [x] Define conventions and scope without remote publication.
- [x] Record the plan before development.
- [x] Accept multiple names after `--objects` and repeated occurrences of
      this option, normalising aliases and repeated catalogues.
- [x] Combine catalogues and deduplicate deep-sky objects by explicit
      catalogue designation, never merely by angular proximity.
      Stable priority: Messier, Caldwell, NGC; keep secondary names.
- [x] Preserve the default variable-star filter (V max 8), even in mixed
      selection; deep-sky catalogues remain unlimited by default.
      An explicit limit or `--all-magnitudes` applies to all.
- [x] Adapt terminal/TXT/PDF reports: catalogues, aliases, photometric
      conventions, and per-value provenance, without changing single-catalogue commands.
- [x] Test repetitions, aliases, real overlaps, distinct components,
      mixed filters, and offline exports; run local checks.
- [x] Update Markdown and the tutorial with a diagram and a real example;
      check archives and record local commits.

Prior plan: `02b5c55`. Local validation: 75 tests passed; eight known IERS
warnings; Ruff, links, and distributions checked. The installed command ran
outside the source tree. No remote publication of this work.

## NGC work — local integration

- [x] Examine catalogue loading and define the scope.
- [x] Record the plan in a commit before development.
- [x] Examine the local OpenNGC copy already used for Caldwell: hash, types,
      compound entries, duplicates, nonexistent objects, and missing values.
- [x] Build a reproducible NGC catalogue from this file, excluding IC,
      duplicates, and nonexistent objects. Keep distinctly identified components
      and usable coordinates without inventing V magnitudes.
- [x] Add `--objects ngc`, local loading, labels, and TXT/PDF notes,
      without a default magnitude limit.
- [x] Test the generator, reference identifications, filters, and offline
      exports; check distribution contents.
- [x] Document source, licence, conventions, and limits; update Markdown
      and add an NGC diagram to the tutorial.
- [x] Run local checks, rebuild archives, and record this work in local
      commits; no remote publication in this package.

Prior plan: `3651c6e`. Results: 65 tests passed, Ruff and structure/distribution
checks passed, wheel trial outside the source tree passed. The 4 592 missing
V magnitudes remain explicit. Remote CI validation of NGC remains to be done
at a later authorised publication.

## Pre-merge fix — independent Caldwell sorting test

- [x] Identify the Python 3.10 CI failure: the sorting test uses a date
      outside IERS coverage without defining its own offline policy.
- [x] Record this plan before the fix.
- [x] Temporarily configure IERS in this test without depending on earlier
      CLI tests or permanently changing astronomical settings.
- [x] Document the fix in the tutorial, validation, and changelog.
- [x] Run the isolated test and local checks: 61 tests passed.
- [x] Confirm the new Windows/Linux CI and distribution on GitHub.

The IERS fix passed all five checks and PR No. 1 was merged into main
at commit `79724f3`, before NGC work started.

The user authorises the PR No. 1 merge, which must follow successful
completion of the five checks. Its final state is available on GitHub.

## Current work — local Caldwell finalisation and open-source framework

Scope: work exclusively in the local copy. No push, remote pull request,
GitHub merge, or remote setting changes. Caldwell and its development
framework are already implemented in the working tree;
this plan precedes their finalisation.

- [x] Examine current changes and define the local scope.
- [x] Record this plan in a separate commit before subsequent operations.
- [x] Review code, Caldwell provenance, and development checks.
- [x] Illustrate the tutorial with architecture and local-validation path
      images, clearly identified as diagrams.
- [x] Update persistent instructions, Markdown, and distribution files
      to include illustrations.
- [x] Run relevant tests and checks, then record results and their limits
      in the tutorial and validation document.
- [x] Record the Caldwell feature and development/documentation framework
      separately in coherent local commits.
- [x] Check history and final state; prepare a local review summary
      explicitly deferring remote operations.

Verified local history: plan `f737e4d`, feature `8015cc8`, development framework
and illustrated tutorial `f308106`. The working tree was clean after these
three commits. Documentary closure records this result.

## Proposed next work — weather archive design

This work is not implemented during Caldwell finalisation. Starting it
requires a detailed plan and a prior planning commit.

- [ ] Inventory current weather data and available metadata.
- [ ] Define provenance, site, units, quality, collection time, issue time,
      and validity time requirements without confusing those dates.
- [ ] Compare storage formats and document a decision before coding.
- [ ] Define synthetic examples and integrity/read-back tests.
- [ ] Plan each additional provider and its terms of use separately;
      do not assume network access during local work.

## Next version

- [ ] Export results as CSV and JSON.
- [x] Add a command-line parameter to export the full observing-evening
      report to a text file (`.txt`).
- [x] Add a command-line parameter to export the full observing-evening
      report to a PDF document (`.pdf`).
- [ ] Allow an object list file to strictly limit searches to objects
      present in that list:
  - research standardised or widely used formats worldwide for exchanging
    astronomical object lists or observing lists;
  - examine VOTable, OpenAstronomyLog, ECSV, enriched CSV formats, and formats
    used by leading astronomy software in particular;
  - compare formats by standards status, interoperability, readability,
    extensibility, ease of validation, Astropy support, and offline suitability;
  - document each proposal's benefits, limits, and compatibility without
    prematurely selecting a solution;
  - choose the best-suited existing format after this analysis or, if none
    adequately meets the need, design and version a GNU Astrolist format;
  - only after this choice, define the schema for identifiers, aliases,
    object types, and optional coordinates;
  - then add a command-line parameter to load the file and apply the list
    as a filter on selected catalogues;
  - provide detection of duplicates, invalid entries, and unfindable objects,
    plus examples and interoperability tests.
- [ ] Add a “visible at start”, “visible at end”, or “visible throughout
      the range” mode.
- [x] Add asteroids as an object type, with ephemerides suited to their
      movement and changing magnitude.
- [x] Add the 109 Caldwell objects as an offline object type, with provenance
      and support for missing V magnitudes.
- [ ] Add planetary nebulae as an object type.
- [ ] Add open clusters as an object type.
- [x] Enrich the results table with these columns:
  - apparent object size (angular dimensions);
  - apparent magnitude;
  - separate dates for maximum solar separation and best seasonal visibility;
  - constellation;
  - time of crossing above the user's chosen minimum elevation;
  - time of crossing below that minimum elevation.
- [x] Correct and document the provenance of deep-sky object sizes and
      magnitudes by enriching the local catalogue with SIMBAD:
  - keep OpenNGC as the main local catalogue and offline fallback;
  - query SIMBAD in batches, preferably through TAP or `astroquery`,
    rather than object by object;
  - prioritise valid SIMBAD apparent dimensions (major and minor axes),
    then OpenNGC dimensions if SIMBAD supplies no usable value;
  - apply the same strategy to apparent V-band magnitude when available;
  - record and display each value's provenance: catalogue, bibliographic
    reference or bibcode, and retrieval date;
  - add a local cache to limit network queries, respect service limits,
    and support offline operation;
  - display dimensions as `major axis × minor axis` and state the source
    explicitly in detailed output;
  - add comparison tests on reference objects, notably M39, M15, and M52.
- [x] Clarify and correct the column currently called **Opposition** for
      deep-sky objects:
  - rename the current geometric calculation **Séparation solaire maximale**
    (maximum solar separation);
  - add a separate **Meilleure visibilité saisonnière** (best seasonal visibility)
    date based on when the object culminates near the middle of the night;
  - reserve **Opposition** for objects where it physically applies,
    notably some Solar System bodies;
  - clearly document definitions, calculation methods, and limits for each date;
  - avoid combining maximum solar separation and the best observing period
    in one column;
  - add tests for objects far from the ecliptic, for which the two dates
    can differ by several weeks.
- [x] Add a Moon summary at the report's start, before the observing list,
      including:
  - Moon phase;
  - illumination (%);
  - moonrise time;
  - moonset time.
- [x] Align lunar conventions with published ephemerides:
  - calculate rise and set from the lunar disc's apparent upper limb,
    rather than its centre's geometric crossing of 0°;
  - include standard atmospheric refraction for earlier rise and later set,
    documenting chosen parameters and their limits;
  - account for the Moon's changing apparent diameter and add comparison
    tests against reference ephemerides;
  - explicitly display the time used for illumination percentage and allow
    a daily convention comparable with planners, such as local noon,
    in addition to the start of observation;
  - keep illumination as a geometric quantity independent of refraction:
    the apparent-upper-limb convention applies only to rise and set times.
- [x] Add two weather summaries at the report's start, one for the evening
      and one for the period before dawn, each including:
  - cloud cover (%);
  - seeing (%);
  - transparency (%);
  - atmospheric stability (%);
  - temperature (°C);
  - humidity (%);
  - wind (km/h);
  - dew risk;
  - precipitation risk (%).
- [ ] Calculate twilight and separation from the Moon.
- [x] Allow controlled catalogue updates (update work and ECC-F).

## Medium term

- [ ] Complete Caldwell V magnitudes from verifiable scientific sources,
      distinguishing band, quality, and measured object.
- [x] Audit older Python files for their SPDX notices (ECC-I).
- [x] Check GitHub protections: ECC-I record, main unprotected;
      any setting change requires a separate instruction.
- [x] Define reproducible release dependency locking and SBOM generation
      if dependencies are distributed.

## Development framework upgrade

- [x] Consult gnu-astrophotography-recycle and gnu-apmg conventions.
- [x] Document installation, architecture, tutorial, and validation scope.
- [x] Add governance, DCO, privacy, security, and licence notices.
- [x] Add issue/PR templates, Windows/Linux CI, and dependency updates.
- [x] Define structure and distribution-content checks.
- [x] Run and record the work's final local checks.

Initial Caldwell changes began before the scope expanded to this development
framework. Subsequent work follows the prior plan and planning commits
described in AGENTS.md.

## Data developments

- [ ] Integrate VSX/AAVSO with cache, provenance, and network-failure handling.
- [x] Add usable OpenNGC NGC entries, including distinct components.
- [ ] Add the IC catalogue and other object families.
- [ ] Account for refraction and a local horizon mask.
- [ ] Export lists to smart telescopes.

## Long term

- [ ] Add a graphical or web interface over the same engine.
- [ ] Predict magnitudes when reliable ephemerides are available.
- [ ] Model weather, light pollution, and instrument characteristics.

Final ECC-G review: three defects reproduced then fixed (lock order,
non-integer limit, GP age domain); 40 service tests passed.

## Autonomous interim report — before Python 3.11 agreement

Plan `a814a49` published before code. ECC-D/F/G/H/I completed and published
in draft PR No. 12, without merging. ECC-E implemented but incomplete:
Python 3.10 audit failing, Python 3.11 minimum choice submitted to the owner.
Checks remain active. Latest local suite: 714 tests passed, eight skipped
under 3.10.16 and 3.13.6; combined coverage 90.33%.
Independent review, six images inspected, TXT/PDF and archives checked.
The first remote run passes four test jobs; distribution fails on the known
audit. The published branch remains separate from main.
The open point at this stage was ECC-E and the minimum-version choice;
see the approved ECC-E.6 adjustment below.

### ECC-E.6 — Approved adjustment: Python 3.11 minimum

The owner approves switching to Python 3.11/3.13 after finding 59 known
Pillow/filelock advisories under 3.10. This adjustment is committed and
published before implementation.

- [x] ECC-E.6.1 — Raise the minimum version and matrix to 3.11/3.13;
      rebuild the four hashed lockfiles and remove the 3.10 lockfiles.
- [x] ECC-E.6.2 — Install an isolated local Python 3.11 environment, check
      dependencies, and run tests, coverage, and four updated audits.
- [x] ECC-E.6.3 — Update compatibility, installation, tutorial, and evidence;
      publish, then verify all five remote checks on the latest commit.

No advisory will be ignored; earlier 3.10 results remain compatibility
history and no longer constitute a supported release target.

ECC-E.6 validation after migration: isolated Python 3.11.9 and 3.13.6,
714 tests passed and eight skipped each, 13 warnings retained;
combined coverage 90.33%. Four 3.11/3.13 Windows/Linux audits: no known
advisories. Pillow 13.0.0 and filelock 4.2.11 locked. Final CI to verify.

The five remote checks on `775fc32` pass on Windows/Linux, Python 3.11/3.13,
with audits of the four lockfiles and build/installations. A final cross-review
reproduces then fixes the context/cache inversion between CLI, direct update,
and retention. 90 targeted tests pass, two skipped; new CI required for this
fix before closing ECC-DI.3.

## Closure of the six ECC-D to ECC-I work packages

All ECC criteria are verified on this branch. Latest local validation:
716 tests passed, eight skipped, and 13 warnings retained under Python 3.11.9
and 3.13.6; combined coverage 90.34%, separate thresholds met.
Four audits without known advisories, Ruff, gradual typing, links, six images,
archives, and separate installation passed. Targeted search: 667 selected
historical blobs examined, without general privacy certification.

The five GitHub checks on `a3804fe` pass: four Windows/Linux 3.11/3.13 jobs
and distribution (audits, types, secrets, archives, installation).
PR No. 12 is proposed for review after ECC-B No. 10 and ECC-C No. 11.
No merge, GitHub setting change, or use of real Seestar archives.
Publication of this report is followed by a final check of its controls
before the user report.

## Authorised integration into main — 17 November 2026

The owner explicitly requests merges No. 10, No. 11, and No. 12 in that
order after all checks are verified. This request extends the previous
publication authorisation, which did not include merges.

- PR No. 10: five green checks before merge; commit `7f3b4d0`, then main CI passed.
- PR No. 11: base retargeted to main, merge prepared locally without file
  changes, five new green checks at commit `332276c`, then merge `b75f5d7`.
- PR No. 12: base retargeted to main after No. 11; history preserved and
  documents reconciled in a local copy. The five checks on this new head
  must be green before merging; main CI is checked afterwards.

Older “no merge” reports describe stages before this authorisation.
No GitHub setting is changed; real Seestar archives are neither browsed
nor modified. Working branches are retained.
