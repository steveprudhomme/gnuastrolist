# GNU Astrolist

[Version française](README.md)

**Free and open-source software, at no charge — [GPL-3.0-or-later](LICENSE).**

GNU Astrolist prepares a list of astronomical objects suited to your site, times, and chosen sky region.
It presents results on screen, in text, or in PDF to help prepare observations.

It does not control the telescope or guarantee precise pointing or successful photographs.
Calculations do not constitute scientific certification.

## Reference manual

- **[Complete manual — English PDF](docs/manual/en/GNU-Astrolist-manual.pdf)** · [PDF français](docs/manual/fr/GNU-Astrolist-manuel.pdf).
- [Complete user guide](docs/GUIDE_UTILISATEUR.en.md).
- [Illustrated getting-started tutorial](docs/TUTORIEL.en.md).
- [Produce the manual as PDF, HTML5, man, and GNU Info](docs/PUBLICATION.en.md).

The PDFs above are versioned reference copies, generated from DITA and then checked.
Full reconstruction writes its files under `local/`; it does not publish them automatically.

## See the result in 30 seconds

Authentic text excerpt from a local report, without a fabricated screenshot:

```text
Prévisions indisponibles : mode --offline.
5 objet(s) affiché(s) sur 9 trouvé(s).
```

Source: `local/conference-demo-quebec-2026-11-24-console.txt`, a report prepared for the conference.
The case uses latitude 45°, longitude −73°, on 17 November 2026, from 21:00 to 22:00, time zone `America/Toronto`.
The reproducible command appears below. Offline mode explains why weather is unavailable.
The French output says that forecasts are unavailable offline and five objects are displayed out of nine found.

## Available features

- Combine Messier, Caldwell, NGC, GCVS, and Bayer/Flamsteed selections.
- Also search asteroids, comets, artificial satellites, and debris.
- Choose times, horizontal directions, and altitude boundaries.
- Display sources and limits of magnitudes, which describe brightness.
- Read Moon summaries and, with network access, available weather forecasts.
- Produce screen, TXT, and PDF reports with the same results.
- Check Seestar acquisitions through names and metadata, with read-only access.
- Update selected catalogues at startup using configurable delays.

A missing value remains unknown. Weather does not filter the astronomical list.
Satellite coordinates describe one retained instant, without providing automatic tracking.
The [detailed user guide](docs/GUIDE_UTILISATEUR.en.md) explains models, data, and exceptions.

## Requirements

| Item | Documented status |
| --- | --- |
| Python | 3.11 or newer. |
| Tested systems and versions | Windows and Linux, Python 3.11 and 3.13, according to recorded validations. |
| Disk and RAM | No measured and validated minimum; individual performance measurements are not minimum system requirements. |
| Internet | Useful for installing dependencies, requesting weather, and updating catalogues. |
| Offline observation preparation | Possible with bundled catalogues, subject to freshness and model limits. |

See [installation](INSTALL.en.md) and [performance measurements](docs/PERFORMANCES.en.md).
Recorded results are historical. This page does not confirm newly passing checks.

## Quick start

Prerequisite: have the sources and Python in the project folder on the computer.
Do not run these PowerShell commands from the photo disk.

1. Create an isolated Python environment:

   ```powershell
   py -m venv .venv
   ```

2. Activate that environment:

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Install the project from local sources:

   ```powershell
   python -m pip install -e .
   ```

4. Run the public offline example:

   ```powershell
   gnu-astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45 --lon -73 --az-min 0 --az-max 360 --min-altitude 20 --max-altitude 80 --objects messier caldwell ngc --max-magnitude 5 --offline --limit 5
   ```

Recorded result for this example: five objects displayed out of nine found.
`--offline` disables weather requests and network updates.
Installation can need Internet access for dependencies; see also [reproducible environments](requirements/README.en.md).
For your session, adapt the date, site, and times.

The vertical zone runs from **20° to 80°**, including both boundaries.
An object is retained if it is in the field at at least one sample, here every ten minutes.
It can leave the field or exceed the ceiling at other instants.
The filter guarantees neither a whole trajectory nor a whole exposure.

For Linux or step-by-step help, follow [installation](INSTALL.en.md) or the [tutorial from age 10](docs/TUTORIEL.en.md).

## Choose the right documentation

| Need | Entry point |
| --- | --- |
| Learn | [Illustrated tutorial](docs/TUTORIEL.en.md). |
| Prepare a session and understand limits | [Complete user guide](docs/GUIDE_UTILISATEUR.en.md). |
| Solve a problem | [Troubleshooting by symptom](docs/DEPANNAGE.en.md). |
| Check an option | [Command man pages](docs/man/README.en.md). |
| Read or rebuild the manual | [PDF, HTML5, man, and GNU Info publication](docs/PUBLICATION.en.md), from [DITA 1.3 sources](docs/dita/README.en.md). |
| Find other guides | [Documentation index](docs/README.en.md). |
| Write or translate | [Bilingual charter](docs/redaction/README.en.md) and [migration tracker](docs/redaction/MIGRATION.en.md). |

DITA structures manual topics. DITA-OT produces PDF2/FOP and HTML5; the same sources feed man and GNU Info.
Publication needs no LaTeX. The [record dated 3 December 2026](docs/publication/validation.json) distinguishes trials, checks, and final generation.
Trials produced all four formats in French and English; PDF, Info, and man were opened.
XML checks and final generation after content freeze must be distinguished from these trials.
English documentation explains current French labels; it does not provide an English interface.
Accessibility targets do not constitute a claim of overall conformance.

## Project status and future work

The software remains a **prototype, at alpha maturity**, version **0.11.0**.
SemVer, the version numbering system, proposes 0.12.0 for pending compatible changes.
This preview creates neither a release nor a publication. No fixed release schedule is announced.

The [roadmap](ROADMAP.en.md) separates completed work from planned work.
Unchecked tasks include CSV/JSON exports, weather archive design, the IC catalogue, and a local horizon mask.
These are plans, not delivered features.

The last recorded SATPOS validation reports **800 passing tests** under Python 3.11 and 3.13.
This historical result is neither a new run nor external scientific validation.
See [validation evidence and limits](docs/VALIDATION.en.md).

## Protect data and participate

Seestar archives remain strictly read-only sources.
Reports and caches stay on the computer, outside the photo disk.
See [Seestar rules](docs/SEESTAR.en.md), [protected exports](docs/EXPORTS.en.md), and [privacy](PRIVACY.en.md).

- To contribute: [contribution guide](CONTRIBUTING.en.md) and [code of conduct](CODE_OF_CONDUCT.en.md).
- To follow versions: [change log](CHANGELOG.en.md) and [roadmap](ROADMAP.en.md).
- To ask a question or report a problem: [existing GitHub issues](https://github.com/steveprudhomme/gnuastrolist/issues).
- To check rights: [code licence](LICENSE) and [data attribution](LICENSE-NOTICE.en.md).

Data and fonts retain their own licences. The software's GPL does not replace them.
