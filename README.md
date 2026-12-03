# GNU Astrolist

[English version](README.en.md)

**Logiciel libre et gratuit — [GPL-3.0-or-later](LICENSE).**

GNU Astrolist prépare une liste d’objets astronomiques adaptés à votre lieu, vos heures et votre zone du ciel.
Il présente les résultats à l’écran, en texte ou en PDF, pour préparer vos observations.

Il ne pilote pas le télescope et ne garantit ni pointage précis ni réussite photographique.
Les calculs ne constituent pas une certification scientifique.

## Manuel de référence

- **[Manuel complet — PDF français](docs/manual/fr/GNU-Astrolist-manuel.pdf)** · [English PDF](docs/manual/en/GNU-Astrolist-manual.pdf).
- [Guide utilisateur complet](docs/GUIDE_UTILISATEUR.md).
- [Tutoriel illustré pour commencer](docs/TUTORIEL.md).
- [Produire le manuel en PDF, HTML5, man et GNU Info](docs/PUBLICATION.md).

Les PDF ci-dessus sont des copies de référence versionnées, générées depuis DITA puis vérifiées.
La reconstruction complète produit ses fichiers dans `local/`; elle ne les publie pas automatiquement.

## Voir le résultat en 30 secondes

Extrait textuel authentique d’un rapport local, sans capture fabriquée :

```text
Prévisions indisponibles : mode --offline.
5 objet(s) affiché(s) sur 9 trouvé(s).
```

Source : `local/conference-demo-quebec-2026-11-24-console.txt`, rapport préparé pour la conférence.
Le cas utilise latitude 45°, longitude −73°, le 17 novembre 2026, de 21 h à 22 h, fuseau `America/Toronto`.
La commande reproductible figure plus bas. Le mode hors ligne explique l’absence de météo.

## Fonctions disponibles

- Combiner Messier, Caldwell, NGC, GCVS et les sélections Bayer/Flamsteed.
- Chercher aussi les astéroïdes, les comètes, les satellites artificiels et les débris.
- Choisir les horaires, les directions horizontales et les limites de hauteur.
- Afficher les sources et les limites des magnitudes, qui décrivent la luminosité.
- Consulter les résumés lunaires et, avec réseau, les prévisions météo disponibles.
- Produire des rapports écran, TXT et PDF avec les mêmes résultats.
- Vérifier les acquisitions Seestar par noms et métadonnées, en lecture seule.
- Actualiser les catalogues sélectionnés au lancement, selon des délais configurables.

Une valeur absente reste inconnue. La météo ne filtre pas la liste astronomique.
Les coordonnées satellitaires décrivent un instant retenu, sans fournir de suivi automatique.
Les modèles, données et exceptions figurent dans le [guide utilisateur détaillé](docs/GUIDE_UTILISATEUR.md).

## Prérequis

| Élément | État documenté |
| --- | --- |
| Python | 3.11 ou plus récent. |
| Systèmes et versions testés | Windows et Linux, Python 3.11 et 3.13, selon les validations consignées. |
| Disque et mémoire vive | Aucun minimum mesuré et validé; ne pas interpréter les mesures ponctuelles comme des exigences minimales. |
| Internet | Utile pour installer les dépendances, demander la météo et actualiser les catalogues. |
| Observation hors ligne | Possible avec les catalogues embarqués, sous réserve de leur fraîcheur et des limites des modèles. |

Voir [l’installation](INSTALL.md) et les [mesures de performance](docs/PERFORMANCES.md).
Les résultats consignés sont historiques; cette page ne confirme pas de nouveaux contrôles verts.

## Démarrage rapide

Prérequis : disposer des sources et de Python dans le dossier du projet sur l’ordinateur.
Ces commandes PowerShell ne doivent pas être exécutées depuis le disque des photos.

1. Créer un environnement Python isolé :

   ```powershell
   py -m venv .venv
   ```

2. Activer cet environnement :

   ```powershell
   .venv\Scripts\Activate.ps1
   ```

3. Installer le projet depuis les sources locales :

   ```powershell
   python -m pip install -e .
   ```

4. Lancer l’exemple public hors ligne :

   ```powershell
   gnu-astrolist --date 2026-11-17 --time-range 21:00-22:00 --timezone America/Toronto --lat 45 --lon -73 --az-min 0 --az-max 360 --min-altitude 20 --max-altitude 80 --objects messier caldwell ngc --max-magnitude 5 --offline --limit 5
   ```

Résultat consigné pour cet exemple : cinq objets affichés sur neuf trouvés.
`--offline` coupe les demandes météo et les actualisations réseau.
L’installation peut nécessiter Internet pour les dépendances; voir aussi les [environnements reproductibles](requirements/README.md).
Pour votre séance, adaptez date, lieu et horaires.

La zone verticale va de **20° à 80°**, bornes incluses.
Un objet est retenu s’il est dans le champ à au moins un échantillon, ici toutes les dix minutes.
Il peut sortir du champ ou dépasser le plafond à d’autres instants.
Le filtre ne garantit pas toute la trajectoire ni toute la durée d’une pose.

Pour Linux ou une aide pas à pas, suivre [INSTALL.md](INSTALL.md) ou le [tutoriel dès 10 ans](docs/TUTORIEL.md).

## Choisir la bonne documentation

| Besoin | Point d’entrée |
| --- | --- |
| Apprendre | [Tutoriel illustré](docs/TUTORIEL.md). |
| Préparer une séance et connaître les limites | [Guide utilisateur complet](docs/GUIDE_UTILISATEUR.md). |
| Résoudre un problème | [Dépannage par symptôme](docs/DEPANNAGE.md). |
| Vérifier une option | [Pages man des commandes](docs/man/README.md). |
| Lire ou reconstruire le manuel | [Publication PDF, HTML5, man et GNU Info](docs/PUBLICATION.md), depuis les [sources DITA 1.3](docs/dita/README.md). |
| Trouver les autres guides | [Index documentaire](docs/README.md). |
| Rédiger ou traduire | [Charte bilingue](docs/redaction/README.md) et [suivi de migration](docs/redaction/MIGRATION.md). |

DITA structure les rubriques du manuel. DITA-OT produit PDF2/FOP et HTML5; les mêmes sources alimentent man et GNU Info.
La publication ne nécessite pas LaTeX. Le [bilan du 3 décembre 2026](docs/publication/validation.json) distingue essais, contrôles et génération finale.
Les essais ont produit les quatre formats en français et en anglais; PDF, Info et man ont été ouverts.
Les contrôles XML et la génération finale après gel doivent être distingués de ces essais.
La documentation anglaise explique les libellés français actuels; elle ne livre pas une interface anglaise.
Les objectifs d’accessibilité ne constituent pas une déclaration de conformité globale.

## État du projet et prochaines pistes

Le logiciel reste un **prototype, de maturité alpha**, en version **0.11.0**.
Le système SemVer, qui numérote les versions, propose 0.12.0 pour les changements compatibles en attente.
Cet aperçu ne crée ni livraison ni publication. Aucun calendrier fixe de livraison n’est annoncé.

La [feuille de route](ROADMAP.md) distingue travail terminé et travaux encore prévus.
Parmi les tâches non cochées : exports CSV/JSON, conception d’une archive météo, catalogue IC et masque d’horizon local.
Ces éléments sont des projets, pas des fonctions livrées.

La dernière validation SATPOS consignée compte **800 tests réussis**, sous Python 3.11 et 3.13.
Ce résultat historique n’est ni une nouvelle exécution ni une validation scientifique externe.
Voir [les preuves et limites de validation](docs/VALIDATION.md).

## Protéger ses données et participer

Les archives Seestar restent strictement des sources en lecture seule.
Les rapports et caches restent sur l’ordinateur, hors du disque des photos.
Voir les [règles Seestar](docs/SEESTAR.md), les [exports protégés](docs/EXPORTS.md) et la [confidentialité](PRIVACY.md).

- Pour contribuer : [CONTRIBUTING.md](CONTRIBUTING.md) et [code de conduite](CODE_OF_CONDUCT.md).
- Pour suivre les versions : [journal des changements](CHANGELOG.md) et [feuille de route](ROADMAP.md).
- Pour poser une question ou signaler un problème : [tickets GitHub existants](https://github.com/steveprudhomme/gnuastrolist/issues).
- Pour vérifier les droits : [licence du code](LICENSE) et [attributions des données](LICENSE-NOTICE.md).

Les données et polices conservent leurs propres licences. La GPL du logiciel ne les remplace pas.
