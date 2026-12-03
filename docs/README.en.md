# Documentation

[Français](README.md)

## Choose a path

- To learn, follow the [illustrated tutorial](TUTORIEL.en.md).
- To complete a task, start with [installation](../INSTALL.en.md), then choose a guide below.
- To check an option, consult [parameters](PARAMETRES.en.md) and the [man pages](man/README.en.md).
- To read the complete reference, open the [user guide](GUIDE_UTILISATEUR.en.md).
- To understand calculations and organisation, read the [architecture guide](ARCHITECTURE.en.md).
- To solve a problem, choose the [observed symptom](DEPANNAGE.en.md).

The [DITA 1.3 manual](dita/README.en.md) assembles French and English topics.
The [manual publication process](PUBLICATION.en.md) produces PDF, HTML5, man pages, and GNU Info from the same DITA topics.
PDF uses DITA Open Toolkit PDF2 and Apache FOP, without LaTeX.
With local tools configured, use a new output directory:

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

Publication maps assemble 18 topics per language, including commands and the rights and limitations notice.
The command never rewrites Markdown sources.
The expected final evidence will be recorded in `docs/publication/validation.json` after checks.
Historical checks do not prove full validation of this new pipeline.
The [writing charter](redaction/README.en.md) applies to all project text.
The [migration record](redaction/MIGRATION.en.md) separates revisions from checks that remain open.

## Guides and references

- [Reproducible environments and delivery](LIVRAISON_REPRODUCTIBLE.en.md).
- [Installation](../INSTALL.en.md) and [user guide](../README.en.md).
- [Reproducible tutorial](TUTORIEL.en.md).
- [Architecture](ARCHITECTURE.en.md).
- [ECC development and approved work](DEVELOPPEMENT_ECC.en.md).
- [Satellites, debris, COSPAR, SATCAT, and UNOOSA](SATELLITES.en.md).
- [Satellite data sources and conditions](../src/gnu_astrolist/data/SPACE_OBJECT_SOURCE.en.md).
- [Decision on SGP4 and administrative registers](architecture/decisions/0005-satellites-registres.en.md).
- [MPC comets and CBAT observations](COMETS.en.md).
- [Configurable catalogue updates](CATALOG_UPDATES.en.md).
- [MPC and CBAT provenance and rights](../src/gnu_astrolist/data/COMET_SOURCE.en.md).
- [Asteroids, models, updates, and limits](ASTEROIDS.en.md).
- [JPL orbital provenance](../src/gnu_astrolist/data/ASTEROID_SOURCE.en.md).
- [Decision on moving orbits](architecture/decisions/0003-asteroides.en.md).
- [Validation](VALIDATION.en.md).
- [Read-only Seestar checks](SEESTAR.en.md).
- [Protected TXT and PDF exports](EXPORTS.en.md).
- [Weather, partial data, and dew](METEO.en.md).
- [Parameters, budgets, and altitude ceiling](PARAMETRES.en.md).
- [Decision on prechecks and time grids](architecture/decisions/0006-precontrole-parametres.en.md).
- [Release preparation](RELEASE.en.md).
- [SemVer by change type](VERSIONNAGE.en.md).
- [Decision on deep-sky catalogues](architecture/decisions/0001-catalogues.en.md).
- [Decision on multiple catalogue selection](architecture/decisions/0002-selection-multiple.en.md).
- [Caldwell provenance](../src/gnu_astrolist/data/CALDWELL_SOURCE.en.md).
- [NGC provenance](../src/gnu_astrolist/data/NGC_SOURCE.en.md).
- [Bayer and Flamsteed](../src/gnu_astrolist/data/STELLAR_SOURCE.en.md).
- [PDF fonts and licences](../src/gnu_astrolist/data/FONT_SOURCE.en.md).

The contribution framework adapts practices consulted in
[gnu-astrophotography-recycle](https://github.com/steveprudhomme/gnu-astrophotography-recycle)
and [gnu-apmg](https://github.com/steveprudhomme/gnu-apmg).
It does not copy their policies for photographic archives.

- [Quality checks](QUALITE.en.md).
- [Application service and shared report](APPLICATION.en.md).
- [Satellite reference cases](SCIENCE_SATELLITE_REFERENCES.en.md).
- [Performance measurements](PERFORMANCES.en.md).
- [Observed governance and history](GOUVERNANCE_VERIFIEE.en.md).
- [Caches, concurrency, and retention](CACHE.en.md).
