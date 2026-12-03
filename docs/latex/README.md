# Ancien manuel LaTeX : documentation historique

[English version](README.en.md)

## Consulter ou reconstruire le manuel actuel

Suivre le [guide de publication DITA](../PUBLICATION.md).
La publication actuelle produit PDF, HTML5, pages man et GNU Info sans LaTeX.
Les anciens fichiers TeX et leurs images converties ont été retirés après inspection des nouveaux PDF français et anglais.

Le nom `scripts/build_manual_tex.py` reste un relais de compatibilité vers `scripts/publish_manual.py`.
Son ancienne option `--check` devient `--check-sources`.
Ce relais n'appelle aucun outil LaTeX.

## Preuve historique à conserver

Le [bilan du 3 décembre 2026](validation.json) décrit les anciens PDF produits avec XeLaTeX / TeX Live 2026.
Il conserve leurs empreintes, nombres de pages, contrôles et limites.
Il ne décrit ni les nouveaux PDF2/FOP ni une validation de leur accessibilité.
Les chemins TeX historiques qu'il contient désignent des fichiers retirés; ils restent des éléments de traçabilité.
Pour les preuves actuelles et leurs limites, consulter le guide de publication DITA.
