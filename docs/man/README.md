# Consulter les manuels des commandes

[English version](README.en.md)

## Ce que contiennent ces pages

Les pages `man` sont des manuels de commandes au format texte structuré roff.
La section `1` désigne les commandes utilisateur dans le système de manuels Unix.
Chaque page décrit les options, exemples, fichiers, diagnostics et limites.

| Commande | Français | English |
| --- | --- | --- |
| `gnu-astrolist` | [Manuel français](fr/man1/gnu-astrolist.1) | [English manual](en/man1/gnu-astrolist.1) |
| `gnu-astrolist-cache` | [Manuel français](fr/man1/gnu-astrolist-cache.1) | [English manual](en/man1/gnu-astrolist-cache.1) |

Les quatre fichiers sont autonomes; aucun alias roff `.so` n'est requis.
Les versions linguistiques décrivent les mêmes options, valeurs et exemples.
La traduction anglaise ne livre pas une interface anglaise.
Les exemples de commandes restent identiques dans les deux langues.
Les libellés actuels de diagnostic sont conservés puis expliqués.

## Publier avec le manuel complet

La [publication commune](../PUBLICATION.md) produit PDF, HTML5, pages man et GNU Info depuis les mêmes rubriques DITA.
PDF2 et Apache FOP produisent le PDF; la chaîne actuelle n'utilise pas LaTeX.
Les cartes communes assemblent 18 rubriques par langue : 15 générales, deux commandes et une notice de droits et limites.

Avec les outils locaux configurés, publier dans un nouveau sous-dossier de `local/` :

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

La publication inclut les deux pages man dans chaque langue choisie.
Elle ne régénère ni ne modifie les sources Markdown.
Les guides généraux passent d'abord par `scripts/build_dita_manual.py`; `scripts/manual_sources.py` assemble les cartes de publication.
Les commandes et les notices restent des sources DITA révisées directement dans les deux langues.
La preuve finale attendue sera consignée dans `docs/publication/validation.json` après vérification.
Les rendus man historiques décrits ci-dessous ne prouvent pas la validation complète des quatre formats.

## Modifier la source DITA, puis générer le roff

DITA est un format XML qui structure les rubriques du manuel.
Les sources canoniques sont les quatre fichiers `.dita` sous `fr/` et `en/`.
Les cartes [française](manual-fr.ditamap) et [anglaise](manual-en.ditamap) réunissent chacune deux rubriques.
Les sections, paragraphes, exemples et descriptions d'options sont des éléments DITA distincts.
Le manuel n'est pas stocké comme un bloc roff dans XML.
Les fichiers `.1` sont générés : ne pas les modifier directement.

Prérequis : Python 3.11 ou plus récent, depuis la racine du dépôt.
Aucune dépendance supplémentaire, installation ou connexion réseau n'est nécessaire au générateur.

1. Réviser les rubriques DITA françaises et anglaises avec les mêmes options et exemples.
2. Reconstruire les quatre pages :

   ```sh
   python scripts/build_man_pages.py
   ```

3. Vérifier leur concordance sans écriture :

   ```sh
   python scripts/build_man_pages.py --check
   ```

Résultat attendu : le contrôle termine avec le code 0 si les quatre pages correspondent exactement aux sources.
Le code 1 indique une page absente ou différente; le code 2 indique une erreur contrôlée.
Le mode `--check` ne crée aucun fichier, dossier ou fichier temporaire.
Le générateur accepte uniquement les six sources et quatre destinations prévues.
Il refuse les liens, jonctions et fichiers avec liens physiques dans leurs chemins.
Il prépare des fichiers voisins puis remplace chaque page séparément.
Cette publication est atomique par fichier, pas pour les quatre pages ensemble.
Une interruption peut laisser un ensemble partiellement reconstruit; relancer la génération après vérification des sources.

Les déclarations désignent OASIS DITA 1.3 Base Topic et Base Map.
Le générateur ne télécharge ni ne charge de DTD externe.
Il refuse les entités personnalisées et les structures hors de son profil pris en charge.
Son contrôle de structure ne remplace pas une validation normative avec les grammaires OASIS locales.
La validation DITA et le rendu des nouvelles pages doivent être consignés séparément.

## Lire directement sous Linux ou WSL

Prérequis : disposer de `man` et d'un moteur de rendu dans un environnement Linux existant.
WSL permet d'utiliser un environnement Linux sous Windows.
Ces instructions n'installent pas WSL ni un autre outil.
Depuis Linux ou WSL, placer le terminal à la racine de la copie locale du projet.

1. Ouvrir le manuel principal français :

   ```sh
   man -l docs/man/fr/man1/gnu-astrolist.1
   ```

2. Pour quitter le lecteur habituel, appuyer sur `q`.
3. Ouvrir le manuel anglais du cache :

   ```sh
   man -l docs/man/en/man1/gnu-astrolist-cache.1
   ```

Résultat attendu : le lecteur affiche les sections de la page choisie.
Cette consultation n'exécute aucune commande GNU Astrolist et ne lit aucun disque Seestar.
Pour changer de langue ou de commande, choisir un autre fichier dans le tableau.
L'option `-l` appartient ici à `man`, pas à GNU Astrolist.

## Sous PowerShell

PowerShell ne fournit pas un lecteur Unix `man(1)` par défaut.
Son alias `man` peut désigner `Get-Help`, qui ne rend pas ces pages roff.
Si WSL et son lecteur sont disponibles, utiliser le terminal WSL comme expliqué ci-dessus.
Sinon, lire les sources roff dans un éditeur ou consulter les guides Markdown du projet.
La lecture du source montre les commandes de présentation, par exemple `.SH` pour un titre.
Ne pas annoncer un rendu vérifié à partir de cette seule lecture.

## Installer les pages pour son utilisateur, sans droits administrateur

Cette procédure est facultative et décrit une action future du lecteur.
Elle n'a pas été exécutée dans votre environnement par la rédaction de ces pages.
Elle installe les manuels, pas les programmes Python.
Elle ne remplace pas l'installation de GNU Astrolist.

Prérequis : un shell Linux et une implémentation `man` prenant en charge les langues, par exemple man-db.
Les commandes partent de la racine du dépôt.
Choisir uniquement des dossiers personnels sur l'ordinateur, jamais un support Seestar.
Si ces fichiers existent déjà à destination, les commandes `cp` les remplacent.

1. Créer les dossiers des deux langues :

   ```sh
   mkdir -p "$HOME/.local/share/man/man1" "$HOME/.local/share/man/fr/man1"
   ```

2. Copier les pages anglaises dans le dossier de langue par défaut :

   ```sh
   cp docs/man/en/man1/gnu-astrolist.1 docs/man/en/man1/gnu-astrolist-cache.1 "$HOME/.local/share/man/man1/"
   ```

3. Copier les pages françaises dans le dossier français :

   ```sh
   cp docs/man/fr/man1/gnu-astrolist.1 docs/man/fr/man1/gnu-astrolist-cache.1 "$HOME/.local/share/man/fr/man1/"
   ```

4. Consulter la page française avec ce chemin explicite :

   ```sh
   man -M "$HOME/.local/share/man" -L fr 1 gnu-astrolist
   ```

5. Consulter la page anglaise avec ce chemin explicite :

   ```sh
   man -M "$HOME/.local/share/man" -L C 1 gnu-astrolist-cache
   ```

Résultat attendu : `man` trouve les pages copiées sans modifier les dossiers système.
Les options `-M` et `-L` appartiennent à man-db; leur disponibilité dépend du lecteur installé.
Si le lecteur ne les propose pas, utiliser la consultation directe avec `man -l`.
Les chemins d'installation de cette procédure ne changent aucune variable d'environnement.

## Contrôles et limites

Le [test des pages man](../../tests/test_man_pages.py) compare les options documentées aux aides réelles des deux commandes.
Il vérifie aussi les alias, les exemples parallèles et leur analyse hors réseau.
Le [test de reconstruction](../../tests/test_build_man_pages.py) vérifie les sources DITA, les écarts et les protections des fichiers.
Il n'applique aucune suppression, aucun écrasement et aucun téléchargement.
La vérification statique ne remplace pas un rendu avec `man`, `groff` ou `mandoc`.
Les résultats de rendu doivent être consignés séparément par la personne qui les réalise.

Le 3 décembre 2026, les quatre pages reconstruites depuis les sources DITA ont été rendues avec `groff` sous Ubuntu WSL.
Aucune nouvelle installation n'a été nécessaire.
La commande suivante, adaptée à chaque fichier, a produit zéro avertissement pour les quatre pages :

```sh
groff -Kutf8 -man -Tutf8 -ww docs/man/fr/man1/gnu-astrolist.1
```

`-Kutf8` indique l'encodage UTF-8 du source; `-Tutf8` choisit le format texte de sortie.
Sans `-Kutf8`, cet environnement signalait les accents du source.
Ces avertissements ne démontraient pas un défaut des pages.
Les rendus locaux ont les longueurs suivantes :

| Langue | Commande | Lignes rendues | Avertissements |
| --- | --- | ---: | ---: |
| Français | `gnu-astrolist` | 379 | 0 |
| Français | `gnu-astrolist-cache` | 165 | 0 |
| Anglais | `gnu-astrolist` | 361 | 0 |
| Anglais | `gnu-astrolist-cache` | 151 | 0 |

Cette preuve concerne ces rendus locaux, pas une certification d'accessibilité ni un essai débutant.

La [charte bilingue](../redaction/README.md) guide la rédaction.
Ces pages ne constituent pas une certification WCAG, ISO ou ASD-STE100.
Une version papier ou terminal n'est pas un document Word.
Le contraste, la navigation et la largeur dépendent du lecteur et du terminal.
Aucun essai avec un lecteur débutant n'est attesté ici.

Pour apprendre avec des étapes illustrées, suivre le [tutoriel dès 10 ans](../TUTORIEL.md).
Pour un problème observé, consulter le [guide des catalogues et pannes](../CATALOG_UPDATES.md).
La référence de format est [man(7), Linux man-pages](https://man7.org/linux/man-pages/man7/man.7.html).
