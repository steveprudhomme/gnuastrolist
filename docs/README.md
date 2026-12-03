# Documentation

[English](README.en.md)

## Choisir un parcours

- Pour apprendre, suivre le [tutoriel illustré](TUTORIEL.md).
- Pour réaliser une tâche, commencer par [l'installation](../INSTALL.md), puis choisir un guide ci-dessous.
- Pour vérifier une option, consulter [les paramètres](PARAMETRES.md) et [les pages man](man/README.md).
- Pour lire la référence complète, ouvrir [le guide utilisateur](GUIDE_UTILISATEUR.md).
- Pour comprendre les calculs et l'organisation, lire [l'architecture](ARCHITECTURE.md).
- Pour résoudre un problème, choisir [le symptôme observé](DEPANNAGE.md).

Le [manuel DITA 1.3](dita/README.md) assemble les rubriques françaises et anglaises.
La [publication du manuel](PUBLICATION.md) produit PDF, HTML5, pages man et GNU Info depuis les mêmes rubriques DITA.
Le PDF utilise PDF2 de DITA Open Toolkit et Apache FOP, sans LaTeX.
Avec les outils locaux configurés, utiliser un dossier de sortie neuf :

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

Les cartes de publication réunissent 18 rubriques par langue, dont les commandes et la notice de droits et limites.
La commande ne réécrit jamais les sources Markdown.
La preuve finale attendue sera consignée dans `docs/publication/validation.json` après les vérifications.
Les contrôles historiques ne prouvent pas la validation complète de cette nouvelle chaîne.
La [charte de rédaction](redaction/README.md) s'applique à tous les textes du projet.
Le [suivi de migration](redaction/MIGRATION.md) distingue les révisions des vérifications encore ouvertes.

## Guides et références

- [Environnements et livraison reproductibles — ECC-D](LIVRAISON_REPRODUCTIBLE.md).
- [Installation](../INSTALL.md) et [guide utilisateur](../README.md).
- [Tutoriel reproductible](TUTORIEL.md).
- [Architecture](ARCHITECTURE.md).
- [Développement avec ECC : lots approuvés et prochaine étape](DEVELOPPEMENT_ECC.md).
- [Satellites, débris, COSPAR, SATCAT et registre UNOOSA](SATELLITES.md).
- [Sources satellitaires et conditions](../src/gnu_astrolist/data/SPACE_OBJECT_SOURCE.md).
- [Décision : SGP4 et registres administratifs](architecture/decisions/0005-satellites-registres.md).
- [Comètes MPC et observations CBAT](COMETS.md).
- [Mises à jour configurables de tous les catalogues](CATALOG_UPDATES.md).
- [Provenance et droits MPC/CBAT](../src/gnu_astrolist/data/COMET_SOURCE.md).
- [Astéroïdes : utilisation, modèle, actualisation et limites](ASTEROIDS.md).
- [Provenance orbitale JPL](../src/gnu_astrolist/data/ASTEROID_SOURCE.md).
- [Décision : séparer les orbites mobiles](architecture/decisions/0003-asteroides.md).
- [Validation](VALIDATION.md).
- [Vérification Seestar en lecture seule](SEESTAR.md).
- [Exports TXT/PDF protégés et remplacement explicite — ECC-A](EXPORTS.md).
- [Météo fiable, données partielles et rosée — ECC-B](METEO.md).
- [Paramètres, budgets et plafond de hauteur — ECC-C / ALTMAX](PARAMETRES.md).
- [Décision : précontrôle et grilles temporelles partagés](architecture/decisions/0006-precontrole-parametres.md).
- [Préparer une version](RELEASE.md).
- [Versionnage SemVer par bug, amélioration et fonctionnalité](VERSIONNAGE.md).
- [Décision : catalogues du ciel profond](architecture/decisions/0001-catalogues.md).
- [Décision : sélection de plusieurs catalogues](architecture/decisions/0002-selection-multiple.md).
- [Provenance Caldwell](../src/gnu_astrolist/data/CALDWELL_SOURCE.md).
- [Provenance NGC](../src/gnu_astrolist/data/NGC_SOURCE.md).
- [Bayer et Flamsteed](../src/gnu_astrolist/data/STELLAR_SOURCE.md).
- [Polices PDF et licences](../src/gnu_astrolist/data/FONT_SOURCE.md).

Le cadre de contribution adapte les pratiques consultées dans
[gnu-astrophotography-recycle](https://github.com/steveprudhomme/gnu-astrophotography-recycle)
et [gnu-apmg](https://github.com/steveprudhomme/gnu-apmg), sans en reprendre les
politiques propres aux archives photographiques.

- [Contrôles de qualité ECC-E](QUALITE.md)

- [Service et rapport partagé ECC-G](APPLICATION.md)

- [Références satellitaires ECC-H](SCIENCE_SATELLITE_REFERENCES.md)
- [Performances ECC-H](PERFORMANCES.md)

- [Gouvernance vérifiée et historique ECC-I](GOUVERNANCE_VERIFIEE.md)

- [Caches, concurrence et rétention ECC-F](CACHE.md)
