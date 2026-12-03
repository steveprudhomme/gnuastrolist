# Reconstruire le manuel DITA hors ligne

[English version](README.en.md)

## Rôle de cet export

Les Markdown français et anglais restent les sources canoniques des 30 rubriques générales.
Le script produit un manuel structuré en XML DITA 1.3 Base Edition.
Une rubrique générique `topic` correspond à chaque document source.
Une carte générale `map` assemble les 15 rubriques de chaque langue.
Les fichiers générés ne doivent pas être corrigés à la main.

Les quatre rubriques de commandes sous `docs/man` sont des sources DITA révisées directement.
Les deux notices `docs/publication/{fr,en}/NOTICE.dita` sont également révisées directement.
Elles conservent les avertissements, les droits et les références utiles du manuel.
Les cartes de publication réunissent ces contenus sans recopier leur texte.
Elles assemblent 18 rubriques par langue : 15 générales, deux commandes et une notice.

## Préparer l'environnement

Utiliser l'environnement de développement verrouillé du projet.
Il contient le parseur `markdown-it-py`, utilisé sans connexion réseau.
Le manifeste enregistre sa version pour rendre la reconstruction vérifiable.
Le script n'installe aucun paquet et ne télécharge aucune grammaire.
Les instructions d'installation sont dans [INSTALL.md](../../INSTALL.md).

## Reconstruire les fichiers

Depuis la racine du projet :

1. Modifier les sources Markdown françaises et anglaises dans la même modification.
2. Exécuter la commande suivante.

```powershell
python -B scripts/build_dita_manual.py
```

Résultat attendu : `DITA: 30 topics rebuilt`.
Le script écrit uniquement les sorties prévues sous `docs/dita`.
Il conserve les images et autres ressources à leur emplacement source.
Il les référence par des chemins relatifs; déplacer seulement les XML casse ces liens.

## Vérifier sans réécrire

1. Exécuter la commande suivante.

```powershell
python -B scripts/build_dita_manual.py --check
```

Résultat attendu : `DITA: 30 topics checked`.
Le mode `--check` ne crée ni dossier, ni fichier temporaire, ni sortie.
L'option Python `-B` évite aussi les caches de modules Python.
Un fichier absent, modifié ou périmé provoque un échec.
Les textes UTF-8 connus sont canonicalisés avec des fins de ligne LF avant calcul des empreintes.
Cela couvre `.md`, `.svg`, `.json`, `.py`, `.txt` et le fichier `LICENSE`.
Les copies LF et CRLF produisent donc le même export, sans réécriture des sources.
Les espaces autres que les fins de ligne restent significatifs.
Les fichiers binaires gardent leurs octets et leurs empreintes exactes.
Le script contrôle les identifiants, les liens locaux et les références des cartes.
Il ne consulte pas les sites externes.

## Fichiers produits

- `manual-fr.ditamap` et `manual-en.ditamap` : cartes des deux langues.
- `fr/*.dita` et `en/*.dita` : 15 rubriques par langue.
- `manifest.json` : sources, empreintes, identifiants, sorties et version du parseur.

Les rubriques portent les noms README, INSTALL, TUTORIEL, PARAMETRES,
SATELLITES, SEESTAR, ASTEROIDS, COMETS, CATALOG_UPDATES, CACHE,
METEO, EXPORTS, ARCHITECTURE, DEPANNAGE et GUIDE_UTILISATEUR, suivis de `.dita`.
Les attributs `xml:lang` valent `fr-CA` et `en`.

Les cartes proposent apprendre, réaliser une tâche, vérifier un détail,
comprendre et dépanner par symptôme.
Les attributs `outputclass` indiquent ces besoins Diátaxis.
Ils ne constituent pas des spécialisations DITA `task`, `concept` ou `reference`.
Le README reste une introduction dans le groupe d'explication.
Le guide utilisateur détaillé appartient au groupe de référence.

## Contrôles et limites

Le script refuse les liens symboliques, jonctions et fichiers à liens physiques.
Il refuse les chemins locaux sortant du projet et les fichiers spéciaux.
Un contenu Markdown non pris en charge provoque un échec, sans omission silencieuse.
Les paragraphes, listes, tableaux, images, liens et commandes deviennent des éléments XML structurés.
Les titres secondaires deviennent des sections plates; leur niveau reste dans `outputclass`.
Les commandes deviennent des éléments `pre`; leur contenu est conservé.
Le code en ligne et l'emphase deviennent des éléments `ph` identifiés par `outputclass`.
Le HTML brut, les citations en bloc et les séparateurs thématiques sont refusés.
Les titres supplémentaires des liens et images sont également refusés.
Les tableaux aux lignes inégales sont refusés avant toute perte de cellule.

Chaque fichier est remplacé après préparation temporaire locale.
La reconstruction entière n'est pas une transaction atomique.
Après une interruption, relancer la reconstruction puis `--check`.
Les sources restent intactes; aucun support Seestar réel n'est utilisé.

Le contrôle XML interne ne valide pas la grammaire officielle.
La validation de grammaire utilise les schémas RELAX NG OASIS locaux, sans réseau.
Son périmètre comprend 30 rubriques générales et leurs deux cartes.
Les quatre rubriques et deux cartes des commandes portaient ce total historique à 38 fichiers XML.
Ces résultats historiques sont consignés dans le [relevé de validation du 3 décembre 2026](validation.json).
Ce relevé fait foi pour les fichiers contrôlés et les résultats obtenus.
Le périmètre actuel compte 42 fichiers XML : 30 rubriques générales, quatre commandes, deux notices et six cartes.
Les deux cartes de publication et leurs notices ajoutent quatre fichiers au périmètre historique.
La preuve finale de la nouvelle publication sera consignée dans `docs/publication/validation.json` après vérification.
Le relevé historique ne valide pas automatiquement ces ajouts ni les quatre formats publiés.
Il ne constitue pas une déclaration de conformité globale du projet.
La tentative DTD avec lxml a atteint sa limite d'amplification d'entités dans la grammaire complexe.
Ce refus du validateur n'est pas une validation DTD réussie ni un défaut XML démontré.
Les déclarations ciblent `basetopic.dtd` et `basemap.dtd` avec leurs identifiants publics DITA 1.3 Base.
Voir [la politique DITA et ses limites](../redaction/DITA.md).
Un XML bien formé ne prouve ni conformité complète, ni accessibilité, ni essai débutant réussi.

## Publier les quatre formats depuis les mêmes rubriques

La [procédure de publication](../PUBLICATION.md) décrit les outils locaux et leurs limites.
Le PDF utilise PDF2 et Apache FOP; HTML5 utilise DITA Open Toolkit.
Les commandes DITA produisent aussi les pages man; Texinfo sert d'intermédiaire vers GNU Info.
La chaîne actuelle n'utilise pas LaTeX.

Après reconstruction des Markdown généraux, assembler les cartes :

```powershell
python scripts/manual_sources.py
```

Avec les outils configurés, publier dans un dossier neuf :

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

Résultat attendu : les quatre formats sont présents pour chaque langue sélectionnée.
Une attente de résultat ne constitue pas une preuve de génération ou de rendu réussi.
La publication lit les sources DITA; elle ne régénère ni ne modifie les Markdown.
Les sorties complètes, outils, fichiers temporaires et rapports personnels restent sous `local/`, ignoré par Git, jamais sur un support Seestar.

### Exception : deux PDF publics versionnés

Les copies publiques sont le [manuel français](../manual/fr/GNU-Astrolist-manuel.pdf) et le [manuel anglais](../manual/en/GNU-Astrolist-manual.pdf).
Produire ces copies depuis DITA avec PDF2/FOP, puis les vérifier avant de les versionner sous `docs/manual/`.
Cette exception ne concerne ni les outils, ni les sorties complètes, ni les rapports personnels.
Le [guide des copies publiques](../manual/README.md) explique leur préparation.
Le [manifeste des empreintes](../manual/manifest.json) décrit les fichiers de référence.
Ces empreintes ne constituent pas une certification.
