# Construire les PDF du manuel avec LaTeX

[English version](README.en.md)

Le manuel PDF reprend les cartes DITA françaises et anglaises.
Chaque langue contient quinze guides et deux références de commandes, soit dix-sept chapitres.
L'exporteur suit les cartes : aucun nombre de chapitres n'est fixé dans son code.
DITA structure les rubriques XML. LaTeX compose les pages; XeLaTeX produit les PDF.
Les textes restent dans les sources éditoriales et les rubriques DITA.
Ne pas corriger directement les fichiers `manuel-fr.tex` et `manuel-en.tex` générés.

## Outils déjà disponibles

Prérequis : Python 3.11 ou plus récent et les rubriques DITA à jour.
La compilation demande XeLaTeX, fontspec, geometry, hyperref, graphicx, array et longtable.
TeX Live 2026 fournit ces outils sur le poste de préparation.
Le générateur Python ne lance aucune installation ni connexion réseau.
Les polices DejaVu Sans normale et grasse proviennent de `src/gnu_astrolist/data/fonts/`.
Leur [licence originale](../../src/gnu_astrolist/data/fonts/LICENSE_DEJAVU.txt) reste applicable.
Le code utilise aussi ces polices pour préserver les caractères scientifiques.
Cette police de code ne garantit pas une largeur identique pour chaque caractère.

## Générer les sources TeX

Depuis la racine du projet :

1. Reconstruire les rubriques selon le [guide DITA](../dita/README.md).
2. Reconstruire les références selon le [guide des commandes](../man/README.md).
3. Si les SVG ont changé, exécuter `node scripts/build_manual_images.cjs`.
4. Exécuter `python -B scripts/build_manual_tex.py`.
5. Exécuter `python -B scripts/build_manual_tex.py --check`.

Résultat attendu : les deux fichiers TeX et `manifest.json` correspondent aux sources courantes.
Le mode `--check` lit les sources et compare les résultats attendus sans écrire.
Il refuse une dérive des textes, des images ou des empreintes.
Il refuse les liens symboliques, jonctions et fichiers avec liens physiques dans les chemins utilisés.
Les sorties sont fixes sous `docs/latex/`. Aucun chemin USB ou autre sortie arbitraire n'est accepté.

Les PNG versionnés permettent de compiler sans Node ni Sharp.
Leur reconstruction facultative exige Node et Sharp déjà disponibles dans l'environnement d'outils.
Aucune installation automatique n'est prévue.
Les images proviennent des SVG du projet. `assets/sources.json` conserve les sources et leurs empreintes SHA-256.
Une empreinte identifie le contenu d'un fichier et permet de détecter ses changements.
Les empreintes SVG utilisent les fins de ligne LF prévues par le dépôt.
La conversion PNG conserve les schémas synthétiques; elle ne crée pas de photographies ni de captures.
Les textes alternatifs sont imprimés près des figures. Les explications des sources restent présentes.

## Compiler les PDF localement

Prérequis : XeLaTeX dans le PATH et les sources générées.
Exécuter ces commandes PowerShell depuis la racine du projet :

1. Créer les dossiers de sortie :

   ```powershell
   New-Item -ItemType Directory -Force local/manual-pdf/fr,local/manual-pdf/en
   ```

2. Retenir le chemin absolu du dossier local :

   ```powershell
   $manualPdfRoot = (Resolve-Path local/manual-pdf).Path
   ```

3. Ouvrir le dossier des sources TeX :

   ```powershell
   Push-Location docs/latex
   ```

4. Compiler le français deux fois pour résoudre le sommaire et les liens :

   ```powershell
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$manualPdfRoot/fr" manuel-fr.tex
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$manualPdfRoot/fr" manuel-fr.tex
   ```

5. Compiler l'anglais deux fois :

   ```powershell
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$manualPdfRoot/en" manuel-en.tex
   xelatex -no-shell-escape -interaction=nonstopmode -halt-on-error -output-directory="$manualPdfRoot/en" manuel-en.tex
   ```

6. Revenir au dossier du projet :

   ```powershell
   Pop-Location
   ```

Résultat attendu : `local/manual-pdf/fr/manuel-fr.pdf` et `local/manual-pdf/en/manuel-en.pdf`.
Les PDF, journaux et fichiers temporaires restent dans `local/`, hors des archives Seestar.
Une compilation réussie ne prouve pas que chaque page est lisible.
Examiner toutes les pages, les tableaux, les commandes, les liens et les caractères scientifiques.
Si le journal demande une nouvelle passe, relancer la compilation correspondante.

## Traçabilité et limites

Le manifeste conserve version, cartes, rubriques, métadonnées DITA, polices et empreintes des entrées et sorties.
Les empreintes restent hors du texte des chapitres; un lien donne accès à la source de chaque rubrique.
Les sources TeX ne contiennent ni date courante implicite ni chemin personnel.
La date d'édition vient des métadonnées des références de commandes.
Les textes, listes, tableaux simples, images et liens sont convertis en structures LaTeX.
Une structure XML non prise en charge provoque un refus explicite.
Les exemples sont échappés et ne deviennent pas des commandes LaTeX exécutables.
Les liens vers des documents hors du volume courant utilisent le dépôt GitHub public.
Le générateur ne contacte pas ces destinations.

La publication de plusieurs fichiers est atomique par fichier, pas pour l'ensemble du manuel.
Après une interruption, reconstruire puis vérifier les sources avant compilation.
La reproductibilité visée concerne les sources TeX et le manifeste, pas une identité binaire des PDF entre moteurs.
La mise en page vise A4, corps 12 points, marges confortables, titres noirs, pages numérotées et sommaire cliquable.
Le texte est aligné à gauche. Les chemins affichés peuvent se couper après une barre oblique, sans modifier les liens.
Le sommaire réserve des colonnes élargies pour les numéros comme `11.20` et les pages à trois chiffres.
Elle ne prouve aucune conformité WCAG, PDF/UA, ISO ou STE.
Les essais débutants, l'ordre de lecture et l'accessibilité des PDF nécessitent leurs propres contrôles consignés.
Le [bilan local des PDF](validation.json) consigne les sources, les empreintes et les contrôles du 3 décembre 2026.
