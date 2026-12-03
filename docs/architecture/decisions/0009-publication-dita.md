# 0009 — Publier quatre formats depuis une carte DITA commune

[English version](0009-publication-dita.en.md)

- Date : 2026-12-03
- Statut : décision retenue pour la publication locale; preuves finales consignées séparément.
- Plan : DOC-PUB, `ba4f2ba`.

## Contexte

Le manuel doit être disponible en PDF, HTML5, pages `man` et GNU Info.
Une page `man` se consulte dans le manuel des commandes du système.
GNU Info présente un document navigable depuis un lecteur compatible.
Maintenir quatre textes indépendants créerait des écarts entre formats et langues.
La chaîne de publication doit préserver les sources et fonctionner avec des outils déjà préparés.
LaTeX ne fait pas partie de cette chaîne.

Les guides Markdown restent les sources éditoriales des rubriques générales.
Leur conversion DITA ne transfère pas leur édition vers les fichiers générés.
Les rubriques des commandes et les notices de publication sont, elles, éditées directement en DITA.
Ces deux origines doivent aboutir au même assemblage documentaire.

## Décision

Utiliser une carte de publication par langue :

- `docs/publication/manual-fr.ditamap`;
- `docs/publication/manual-en.ditamap`.

Chaque carte réunit 18 rubriques : 15 générales, deux commandes et une notice `NOTICE`.
Les rubriques générales viennent des Markdown français et anglais, reconstruits par `scripts/build_dita_manual.py`.
Les rubriques de commandes et la notice restent des sources DITA directes.
Ne pas modifier les copies DITA générées pour corriger un guide Markdown.

Les quatre rendus utilisent ce même assemblage :

| Format | Chaîne retenue |
| --- | --- |
| PDF | DITA-OT 4.4.2, transformation PDF2, puis Apache FOP 2.11 |
| HTML5 | DITA-OT 4.4.2, transformation HTML5 |
| `man` | Rendu interne depuis les rubriques DITA canoniques, vers le format roff |
| GNU Info | Conversion DITA vers Texinfo, puis compilation par GNU Texinfo 7.1 |

Texinfo est un format documentaire intermédiaire; il ne signifie pas que LaTeX est utilisé.
Le rendu interne des pages `man` évite de maintenir une seconde source éditoriale en roff.
Les conventions de conversion et les limites de chaque format restent documentées.

## Entrée commune et préservation des sources

Depuis la racine du projet, utiliser :

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

Le dossier de sortie doit être nouveau et rester sous `local/`.
Une exécution ultérieure exige un autre dossier de sortie local.
La publication prépare un instantané : une copie de travail des entrées nécessaires aux outils.
Les générateurs travaillent sur cet instantané, sans réécrire les sources éditoriales.
Les empreintes permettent de vérifier la préservation des entrées.
Les journaux et le bilan `publication.json` restent dans la sortie locale.

Un code de retour non nul signale une publication incomplète.
Un succès dans un seul format ne suffit pas à déclarer la publication complète.
Le bilan distingue les résultats de chaque format et de chaque langue.
Aucun outil n'est installé automatiquement et aucun support USB ou Seestar n'est consulté.
Les outils portables gardent leurs licences et leurs notices.
Leur provenance publique est décrite dans [TOOLS.json](../../publication/TOOLS.json).

## Compatibilité et séparation des responsabilités

Conserver `scripts/build_manual_tex.py` uniquement comme ancien nom compatible du point d'entrée.
Ce relais appelle la publication DITA; il ne rétablit pas une chaîne LaTeX.
Son acceptation exige la vérification du PDF produit; son nom ne constitue pas une preuve de compatibilité.

La publication du manuel reste distincte des rapports astronomiques de l'application.
Les rapports PDF utilisant ReportLab ne sont pas modifiés par cette décision.
Les artefacts documentaires, leurs métadonnées et leurs licences peuvent évoluer sans changer le numéro courant `0.11.0`.
Cette décision ne prépare ni tag ni nouvelle livraison du logiciel.

## Conséquences et vérifications requises

La carte commune réduit les divergences entre formats, sans garantir un rendu identique.
Chaque chaîne exige ses propres contrôles de contenu, de liens et de rendu.
Une grammaire DITA valide ne garantit ni lisibilité ni accessibilité dans les quatre formats.
Les règles bilingues de la [charte de rédaction](../../redaction/README.md) restent obligatoires.
Les exemples, unités et résultats attendus doivent rester cohérents dans les deux langues.
Les essais débutants et les contrôles d'accessibilité restent distincts des compilations.

Vérifier les refus de sortie, les pannes partielles, les instantanés et la préservation des entrées avec des données synthétiques.
Inspecter les PDF et les parcours HTML, puis contrôler les pages `man` et la navigation Info.
Consigner les versions d'outils, les résultats et les limites de chaque contrôle.
Cette décision n'annonce pas de réussite finale avant l'exécution de ces vérifications.

Voir le [guide de publication](../../PUBLICATION.md) pour les commandes, prérequis, bilans et limites.
