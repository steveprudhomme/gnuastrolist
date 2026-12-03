# Publier le manuel en quatre formats

[English version](PUBLICATION.en.md)

## Rôle et état de cette chaîne

La publication part des mêmes rubriques DITA françaises et anglaises.
DITA structure le contenu; une carte assemble les rubriques dans l'ordre de lecture.
La commande prépare quatre formats : PDF, HTML5, pages man et GNU Info.
Elle n'utilise ni LaTeX ni installation automatique.

Ce guide décrit la publication du lot DOC-PUB.
Le [bilan du 3 décembre 2026](publication/validation.json) distingue les essais de l’équipe de validation et la génération finale après gel.
Les essais ont produit les quatre formats en français et en anglais.
Les PDF, GNU Info et pages man ont été ouverts pendant ces essais.
Une ouverture HTML5 dans un navigateur doit être identifiée séparément dans le relevé, sans la déduire des contrôles de liens.
La génération finale conserve ses propres preuves; les résultats des essais ne la remplacent pas.
Les anciennes validations LaTeX gardent leur date et leur portée historiques.
Elles ne valident pas la nouvelle chaîne.

Les PDF du manuel sont distincts des rapports astronomiques PDF créés par l'application.
Ce changement documentaire ne remplace pas le moteur des rapports d'observation.

## Lire les PDF de référence

- [Manuel complet en français](manual/fr/GNU-Astrolist-manuel.pdf).
- [Complete English manual](manual/en/GNU-Astrolist-manual.pdf).

Ces copies publiques de documentation sont versionnées dans `docs/manual/`, après génération DITA/FOP et vérification.
Elles sont distinctes des sorties complètes et temporaires conservées dans `local/`.
La reconstruction n'effectue aucune publication automatique sur GitHub.
Le [guide des copies de référence](manual/README.md) décrit leur reconstruction, leur contrôle et leur copie.
Les sources Markdown et DITA restent canoniques; ne pas corriger directement les PDF.
Ces documents ne sont jamais des rapports personnels produits par l'application.

## Prérequis

- Utiliser Python 3.11 ou plus récent dans l'environnement de développement du projet.
- Disposer de DITA Open Toolkit, appelé DITA-OT, avec les traitements PDF2 et HTML5.
- Disposer d'Apache FOP pour composer le PDF depuis PDF2.
- Utiliser Java 17 ou plus récent pour cette chaîne DITA-OT.
- Disposer de GNU Texinfo et de `texi2any --info` pour produire GNU Info.
- Disposer des rubriques, cartes, images et polices nécessaires dans la copie locale.

PDF2 est le traitement PDF de DITA-OT. FOP transforme sa description de mise en page en PDF.
HTML5 est le format des pages web du manuel.
Les pages **man** décrivent les commandes au format texte structuré roff.
**GNU Info** est un manuel navigable par nœuds et menus.
**Texinfo** est son format source intermédiaire; il ne nécessite pas LaTeX pour la sortie Info.

Les outils portables autorisés restent dans `local/` sur l'ordinateur.
Le script ne télécharge ni n'installe ces outils.
Java 8 seul ne satisfait pas les prérequis de cette chaîne.
La présence d'un exécutable ne prouve pas sa compatibilité ni la réussite d'un rendu.

## Configurer les outils locaux

Prérequis : disposer des outils portables autorisés et de leurs chemins locaux.
Depuis la racine du projet :

1. Créer `local` si ce dossier n'existe pas.
2. Copier l'exemple de configuration :

   ```powershell
   Copy-Item docs/publication/tools.example.json local/manual-tools.json
   ```

3. Adapter les chemins dans `local/manual-tools.json` selon les champs de l'exemple.
4. Vérifier les versions des outils indiqués avant leur utilisation.

Le fichier JSON décrit la configuration des outils. JSON est un format de texte structuré.
Ne pas inventer d'autres champs : suivre le modèle versionné.
La configuration locale ne doit contenir ni secret ni chemin à publier dans une contribution.
L'option `--tools local/manual-tools.json` sélectionne explicitement cette configuration.


### Java portable et relais Texinfo sous Windows

`java_home` est facultatif. Une chaîne vide `""` conserve la sélection Java de l'environnement existant.
Cet environnement doit néanmoins fournir Java 17 ou plus récent.
Pour choisir un Java portable, renseigner `java_home` avec son dossier local.
Ce choix n'installe pas Java et ne modifie pas le système.

Sous Windows, le relais versionné utilise Ubuntu et Perl déjà présents dans WSL, l'environnement Linux de Windows.
Texinfo est extrait localement, sans installation système.
Le relais ne prépare ni Ubuntu ni Perl. Leur présence fait partie des prérequis de ce chemin Windows.

1. Vérifier la présence d'Ubuntu et de Perl dans WSL.
2. Repérer l'extraction Texinfo dans `local/publication-tools/texinfo/root`.
3. Configurer `texi2any` comme préfixe de commande dans `local/manual-tools.json` :

   ```json
   {
     "texi2any": ["python", "scripts/run_texi2any_wsl.py", "--root", "local/publication-tools/texinfo/root"]
   }
   ```

Cet extrait montre seulement le champ `texi2any`. Conserver les autres champs de la configuration.
Le préfixe correspond à cette commande :

```powershell
python scripts/run_texi2any_wsl.py --root local/publication-tools/texinfo/root
```

La publication lui transmet les arguments `--info` et les chemins nécessaires.
Sur les autres systèmes, utiliser directement `texi2any`, par exemple avec le préfixe `["texi2any"]`.
Ne pas confondre le relais Windows avec une installation automatique de Texinfo.

## Maintenir les sources canoniques

Une source **canonique** est le texte de référence à modifier, plutôt qu'une copie générée.
Les guides généraux restent rédigés en Markdown, en français et en anglais.
`build_dita_manual.py` les transforme en rubriques DITA.
Les rubriques de commandes DITA restent les sources canoniques des pages man.
Ne pas remplacer ces rubriques par une seconde rédaction indépendante.

Les cartes `docs/publication/manual-fr.ditamap` et `manual-en.ditamap` assemblent guides généraux et commandes.
Les sorties réutilisent ces contenus et les illustrations versionnées.
Chaque langue assemble 18 rubriques, dont la notice `NOTICE`.
`build_manual_tex.py` reste un relais de compatibilité vers la chaîne actuelle, sans produire de LaTeX.
Ne modifier directement ni PDF, ni HTML généré, ni roff, ni Info, ni Texinfo généré.

Si un guide change, depuis la racine du projet :

1. Modifier ses versions française et anglaise.
2. Reconstruire les rubriques générales :

   ```powershell
   python scripts/build_dita_manual.py
   ```

3. Reconstruire les cartes de publication :

   ```powershell
   python scripts/build_publication_maps.py
   ```

4. Contrôler les sources sans lancer les outils de rendu :

   ```powershell
   python scripts/publish_manual.py --check-sources
   ```

5. Publier les formats avec les outils configurés, comme décrit ci-dessous.

Si une commande change, modifier ses deux rubriques DITA canoniques avant de reconstruire les formats concernés.
La reconstruction doit préserver options, exemples, unités, tableaux, références et limites scientifiques.
Les images utiles gardent un texte alternatif et une explication textuelle.
GNU Info doit aussi donner accès à cette explication, sans dépendre de l'affichage d'une image.

## Publier les deux langues

Depuis la racine, la commande de publication commune est :

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

Toutes les langues sont sélectionnées par défaut : français et anglais.
Pour sélectionner explicitement la configuration locale :

```powershell
python scripts/publish_manual.py --output local/manual-publication --tools local/manual-tools.json
```

Pour ne produire que le français :

```powershell
python scripts/publish_manual.py --output local/manual-publication --tools local/manual-tools.json --language fr
```

Pour ne produire que l'anglais :

```powershell
python scripts/publish_manual.py --output local/manual-publication --tools local/manual-tools.json --language en
```

Résultat attendu, après une publication réussie : les fichiers suivants existent pour chaque langue sélectionnée.
Cette attente ne signifie pas que la publication a déjà été vérifiée.
`{output}` représente le dossier choisi. `{lang}` vaut `fr` ou `en`.

| Format | Chemin attendu |
| --- | --- |
| PDF | `{output}/{lang}/pdf/manual-{lang}.pdf` |
| HTML5 | `{output}/{lang}/html5/index.html` |
| man : application | `{output}/{lang}/man/man1/gnu-astrolist.1` |
| man : cache | `{output}/{lang}/man/man1/gnu-astrolist-cache.1` |
| GNU Info | `{output}/{lang}/info/gnu-astrolist-{lang}.info` |
| Intermédiaire Texinfo | `{output}/{lang}/texinfo/gnu-astrolist-{lang}.texi` |

Texinfo reste un intermédiaire de la sortie GNU Info, pas un cinquième format de publication demandé.
Conserver les sorties complètes et fichiers temporaires dans `local/`, jamais sur un support Seestar.
Seules les deux copies PDF publiques de référence vérifiées sont ensuite copiées dans `docs/manual/`.
Cette copie explicite ne publie rien à distance.
Préférer un dossier de sortie neuf pour vérifier une publication complète.

## Contrôler les sources en intégration continue

La CI, ou intégration continue, exécute des contrôles automatiques.
Le contrôle suivant ne nécessite pas DITA-OT, Java, FOP ou Texinfo :

```powershell
python scripts/publish_manual.py --check-sources
```

Il contrôle les sources selon les vérifications du script.
Il ne produit pas les quatre formats et ne prouve pas leur rendu correct.
Distinguer ce contrôle de la validation XML par les grammaires officielles OASIS.
Un XML bien formé n'est pas, à lui seul, une preuve de conformité DITA.

## Contrôler les fichiers produits

Prérequis : disposer des sorties générées et de `pypdf` dans l'environnement de développement.
`pypdf` permet au contrôleur de lire la structure des PDF.
Aucune installation n'est lancée par ce contrôle.

Depuis la racine, exécuter :

```powershell
python scripts/check_manual_outputs.py --output local/manual-publication
```

Le contrôle examine les sorties des deux langues par défaut.
Il vérifie notamment les liens PDF, les liens locaux HTML5, les nœuds et renvois Info, et la structure des pages man.
Son résultat ne prouve pas que le manuel a été ouvert dans un navigateur ou un lecteur Info.
Les ouvertures réelles réalisées par l’équipe de validation doivent être consignées séparément.

La validation des **42 documents XML par les grammaires officielles** constitue une autre preuve.
Ce nombre décrit le périmètre à consigner; cette révision ne prétend pas avoir exécuté une nouvelle validation.
Distinguer aussi le contrôle `--check-sources`, la génération et les audits d'accessibilité.
Consulter le [relevé du 3 décembre 2026](publication/validation.json) pour les résultats et leurs limites.

## Vérifier les sorties et consigner les preuves

Pour chaque langue, après la génération :

1. Ouvrir le PDF pour vérifier pages, texte, tableaux, caractères et illustrations.
2. Ouvrir l'entrée HTML5 pour vérifier liens, navigation et lecture sur écran étroit.
3. Examiner les deux pages man avec un lecteur adapté, si disponible.
4. Ouvrir GNU Info pour vérifier le nœud Top, les menus, la hiérarchie et les renvois.
5. Comparer les commandes et résultats attendus entre les deux langues.
6. Consigner la date, les versions d'outils, les sorties vérifiées et les limites observées.

Ne pas annoncer une publication complète si un générateur ou une sortie nécessaire manque.
Une vérification statique ne remplace pas l'ouverture du format dans un lecteur.
Une génération réussie ne prouve ni accessibilité WCAG, conformité ISO, lisibilité scolaire ni validité scientifique.
Les essais avec des débutants et les audits d'accessibilité restent des vérifications distinctes.
L'application conserve ses libellés français actuels.

Voir la [charte](redaction/README.md), la [liste de revue](redaction/REVIEW.md) et la [contribution](../CONTRIBUTING.md).

## Valider séparément la grammaire DITA

Prérequis : les grammaires officielles OASIS DITA 1.3 Base et un environnement Python contenant `lxml`.
Le contrôle ne télécharge rien et ne lance aucun moteur de publication.

```powershell
python scripts/validate_manual_grammar.py --grammar-dir local/dita-1.3-validation/base-grammars/rng/base/rng
```

Résultat attendu : 42 fichiers valides et `"valid": true`.
Le [bilan local](publication/validation.json) conserve le résultat réel et la provenance des grammaires.
La validation RELAX NG vérifie une grammaire XML. Elle ne constitue pas un audit d'accessibilité.

La feuille de style HTML conserve les ressources sur l'ordinateur et adapte les images aux écrans étroits.
Les flèches des schémas SVG utilisent une orientation compatible avec le moteur PDF.
GNU Info garde les descriptions textuelles utiles, sans dépendre des images.
