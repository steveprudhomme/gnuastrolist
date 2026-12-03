# SPDX-FileCopyrightText: 2026 Contributeurs de GNU Astrolist
# SPDX-License-Identifier: GPL-3.0-or-later
"""Vérifie les catalogues et notices réellement inclus dans la wheel et la sdist."""

import argparse
import csv
import gzip
import hashlib
import io
import json
import tarfile
import zipfile
from pathlib import Path


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--dist', type=Path,
                        default=Path(__file__).resolve().parents[1] / 'dist')
    dist = parser.parse_args().dist
    wheels, sources = sorted(dist.glob("*.whl")), sorted(dist.glob("*.tar.gz"))
    if not wheels or not sources:
        raise SystemExit("Construire wheel et sdist avec python -m build avant ce contrôle")
    for path in wheels + sources:
        if path.suffix == ".whl":
            with zipfile.ZipFile(path) as archive:
                files = {n: archive.read(n) for n in archive.namelist() if not n.endswith("/")}
        else:
            with tarfile.open(path) as archive:
                files = {n.name: archive.extractfile(n).read() for n in archive if n.isfile()}
        for name, count in [("caldwell", 109), ("messier", 110), ("gcvs_visual", 21212),
                            ("ngc", 8098), ('bayer', 1537), ('flamsteed', 2737)]:
            matches = [v for k, v in files.items() if k.endswith(f"/data/{name}.csv.gz")]
            assert len(matches) == 1, (path, name)
            rows = list(csv.DictReader(io.StringIO(gzip.decompress(matches[0]).decode("utf-8"))))
            assert len(rows) == count, (path, name, len(rows))
        assert any(k.endswith("/data/CALDWELL_SOURCE.md") for k in files), path
        assert any(k.endswith("/data/NGC_SOURCE.md") for k in files), path
        orbital = [v for k, v in files.items() if k.endswith('/data/asteroids.json.gz')]
        assert len(orbital) == 1 and len(json.loads(gzip.decompress(orbital[0]))['data']) == 1000
        assert any(k.endswith('/data/ASTEROID_SOURCE.md') for k in files), path
        assert any(k.endswith('gnu_astrolist/asteroids.py') for k in files), path
        comet_data = [v for k,v in files.items() if k.endswith('/data/comets.txt.gz')]
        assert len(comet_data)==1 and len(gzip.decompress(comet_data[0]).splitlines())==973
        assert any(k.endswith('/data/COMET_SOURCE.md') for k in files), path
        space=[v for k,v in files.items() if k.endswith('/data/space_objects.json.gz')]
        assert len(space)==1, path
        space_payload=json.loads(gzip.decompress(space[0]))
        assert space_payload['schema_version']==1 and len(space_payload['gp'])==737
        assert len(space_payload['satcat'])==1873
        assert any(k.endswith('/data/SPACE_OBJECT_SOURCE.md') for k in files), path
        for module in ('satellites.py','satcat.py','satellite_updates.py'):
            assert any(k.endswith('gnu_astrolist/'+module) for k in files), (path,module)
        for module in ('comets.py','moving.py','updates.py','catalog_resources.py',
                       'data_builders/build_catalog.py','data_builders/build_messier_catalog.py',
                       'data_builders/build_caldwell_catalog.py','data_builders/build_ngc_catalog.py',
                       'data_builders/build_stellar_catalogs.py','data_builders/update_simbad_cache.py'):
            assert any(k.endswith('gnu_astrolist/'+module) for k in files), (path,module)
        for resource in ('STELLAR_SOURCE.md', 'HYG_LICENSE.md', 'FONT_SOURCE.md',
                         'fonts/DejaVuSans.ttf', 'fonts/DejaVuSans-Bold.ttf',
                         'fonts/LICENSE_DEJAVU.txt'):
            assert any(k.endswith(f'/data/{resource}') for k in files), (path, resource)
        assert any(k.endswith('gnu_astrolist/selection.py') for k in files), path
        assert any(k.endswith('gnu_astrolist/seestar.py') for k in files), path
        assert any(k.endswith('gnu_astrolist/report_files.py') for k in files), path
        assert any(k.endswith('gnu_astrolist/validation.py') for k in files), path
        for module in ('cache_admin.py', 'cache_lock.py', 'application.py',
                       'report_data.py', 'report_formatting.py'):
            assert any(k.endswith('gnu_astrolist/' + module) for k in files), (path, module)
        assert any(k.endswith("/LICENSE") or k == "LICENSE" for k in files), path
        assert not any("/local/" in k or k.endswith(("rapport.pdf", "rapport.txt")) for k in files)
        if path.name.endswith('.tar.gz'):
            for resource in ('versioning.toml', 'changes/README.md', 'changes/altmax.toml',
                             'changes/versioning.toml', 'scripts/versioning.py',
                             'tests/test_versioning.py', 'docs/VERSIONNAGE.md',
                             'docs/images/versionnage.svg', 'README.en.md',
                             'AGENTS.en.md', 'docs/redaction/README.md',
                             'docs/redaction/README.en.md', 'docs/redaction/migration.json',
                             'docs/redaction/ressources.json', 'docs/DEPANNAGE.md',
                             'docs/DEPANNAGE.en.md', 'docs/images/documentation-bilingue.svg',
                             'docs/dita/manual-fr.ditamap', 'docs/dita/manual-en.ditamap',
                             'docs/dita/fr/README.dita', 'docs/dita/en/README.dita',
                             'docs/man/fr/man1/gnu-astrolist.1',
                             'docs/man/en/man1/gnu-astrolist.1',
                             'docs/man/fr/man1/gnu-astrolist-cache.1',
                             'docs/man/en/man1/gnu-astrolist-cache.1',
                             'docs/man/fr/gnu-astrolist.dita',
                             'docs/man/en/gnu-astrolist.dita',
                             'scripts/build_dita_manual.py', 'scripts/build_man_pages.py',
                             'scripts/check_documentation.py',
                             'docs/GUIDE_UTILISATEUR.md', 'docs/GUIDE_UTILISATEUR.en.md',
                             'docs/PUBLICATION.md', 'docs/PUBLICATION.en.md',
                             'docs/manual/fr/GNU-Astrolist-manuel.pdf',
                             'docs/manual/en/GNU-Astrolist-manual.pdf',
                             'docs/manual/manifest.json',
                             'docs/publication/manual-fr.ditamap',
                             'docs/publication/manual-en.ditamap',
                             'docs/publication/fr/NOTICE.dita',
                             'docs/publication/en/NOTICE.dita',
                             'docs/publication/pdf/catalog.xml',
                             'docs/publication/pdf/fo/attrs/custom.xsl',
                             'docs/publication/html5/manual.css',
                             'docs/publication/tools.example.json',
                             'docs/man/manual-fr.ditamap', 'docs/man/manual-en.ditamap',
                             'scripts/publish_manual.py', 'scripts/manual_sources.py',
                             'scripts/build_publication_maps.py', 'scripts/build_manual_info.py',
                             'scripts/check_manual_outputs.py', 'scripts/validate_manual_grammar.py',
                             'scripts/run_texi2any_wsl.py'):
                assert any(k.endswith('/' + resource) for k in files), (path, resource)
            assert any(k.endswith('/tests/data/asteroid_horizons.json') for k in files), path
            manifests = [v for k, v in files.items() if k.endswith('/docs/manual/manifest.json')]
            references = json.loads(manifests[0])['files']
            assert {item['path'] for item in references} == {
                'docs/manual/fr/GNU-Astrolist-manuel.pdf',
                'docs/manual/en/GNU-Astrolist-manual.pdf',
            }, path
            for item in references:
                contents = [v for k, v in files.items() if k.endswith('/' + item['path'])]
                assert len(contents) == 1 and contents[0].startswith(b'%PDF-'), (path, item['path'])
                assert hashlib.sha256(contents[0]).hexdigest() == item['sha256'], (path, item['path'])
            assert any(k.endswith('/tests/data/comet_horizons.json') for k in files), path
            for image in ('caldwell-parcours.svg', 'validation-locale.svg', 'ngc-selection.svg',
                          'multiple-catalogues.svg', 'seestar-lecture-seule.svg',
                          'premiers-pas.svg', 'bayer-flamsteed.svg', 'asteroides.svg',
                          'cometes-sources.svg','catalogues-mise-a-jour.svg','satellites-identites.svg'):
                assert any(k.endswith(f'/docs/images/{image}') for k in files), (path, image)
            assert any(k.endswith('/docs/images/exports-proteges-ecc-a.svg') for k in files), path
            assert any(k.endswith('/docs/EXPORTS.md') for k in files), path
            assert any(k.endswith('/docs/images/meteo-fiable-ecc-b.svg') for k in files), path
            assert any(k.endswith('/docs/METEO.md') for k in files), path
            assert any(k.endswith('/docs/PARAMETRES.md') for k in files), path
            assert any(k.endswith('/docs/images/plafond-hauteur.svg') for k in files), path
            assert any(k.endswith('/tests/test_max_altitude.py') for k in files), path
            assert any(k.endswith('/docs/images/parametres-ecc-c.svg') for k in files), path
            assert any(k.endswith('/docs/LIVRAISON_REPRODUCTIBLE.md') for k in files), path
            assert any(k.endswith('/docs/images/environnement-ecc-d.svg') for k in files), path
            for guide in ('QUALITE.md', 'CACHE.md', 'APPLICATION.md', 'PERFORMANCES.md',
                          'SCIENCE_SATELLITE_REFERENCES.md', 'GOUVERNANCE_VERIFIEE.md'):
                assert any(k.endswith('/docs/' + guide) for k in files), (path, guide)
            for illustration in ('qualite-ecc-e.svg', 'cache-ecc-f.svg', 'ecc-g-application.svg',
                                 'ecc-h-reference.svg', 'pratiques-ecc-i.svg'):
                assert any(k.endswith('/docs/images/' + illustration) for k in files), path
            for reference in ('satellite_reference.json', 'satellite_reference_iers_LICENSE.txt',
                              'satellite_reference_sgp4_LICENSE.txt'):
                assert any(k.endswith('/tests/data/' + reference) for k in files), path
            for python in ('311', '313'):
                for platform in ('windows', 'linux'):
                    assert any(k.endswith(f'/requirements/py{python}-{platform}.txt')
                               for k in files), (path, python, platform)
        print(f"{path.name} : catalogues, notice, licence et exclusions OK")


if __name__ == "__main__":
    main()
