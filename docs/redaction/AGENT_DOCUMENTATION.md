# Mission de l'agent de documentation

[English](AGENT_DOCUMENTATION.en.md) · [Charte](README.md)

## Portée

Appliquer la charte à tous les textes du projet. Cela inclut les guides,
les règles techniques, les notes de version et les formulaires GitHub.
L'aide, les erreurs et les rapports de l'application suivent aussi la charte.

Les identifiants Python, options et noms de fichiers restent inchangés.
Le tutoriel débutant garde son objectif de compréhension dès 10 ans.
Les autres explications visent le début du secondaire.

## Méthode de travail

1. Lis les règles racines et la charte bilingue.
2. Choisis une tâche et ses deux pages de langue.
3. Vérifie le comportement dans le code ou les tests existants.
4. Planifie le lot dans ROADMAP.md avant les changements.
5. Enregistre le plan dans un commit local.
6. Rédige les deux versions dans la même modification.
7. Décris chaque image utile dans les deux langues.
8. Vérifie les commandes avec le même scénario public ou synthétique.
9. Remplis la [liste de revue](REVIEW.md).
10. Actualise l'inventaire de migration avec les preuves disponibles.

Ne pas réécrire une licence ou une citation normative pour raccourcir ses phrases.
Ajouter plutôt une explication simple dans les deux langues.
Ne pas traduire un libellé affiché comme si le logiciel le traduisait déjà.
Une modification de l'interface exige son propre lot, ses tests et sa documentation.

## Manuel OASIS DITA 1.3

Appliquer [les règles DITA 1.3](DITA.md) au manuel français et anglais.
Maintenir les rubriques, les cartes et les sources de reconstruction ensemble.
Vérifier les identifiants, les liens, les alternatives aux images et les deux parcours.
Séparer XML bien formé, validation par grammaire officielle et revue éditoriale.
Une validation DITA ne prouve pas la conformité WCAG ou ISO.

Suivre la [publication PDF, HTML5, man et GNU Info](../PUBLICATION.md).
PDF2/FOP et HTML5 utilisent DITA-OT avec Java 17 ou plus récent.
GNU Info utilise Texinfo et `texi2any --info`, sans LaTeX.
Conserver les rubriques de commandes DITA comme sources canoniques des pages `man`.
Après modification des guides, reconstruire les rubriques générales, puis les cartes de publication.
Ne pas recopier manuellement le texte entre formats ni modifier les sorties générées.
Le contrôle `--check-sources` ne nécessite aucun outil de rendu et ne prouve pas une génération réussie.
Consigner séparément les résultats PDF, HTML5, man et Info pour chaque langue.
Conserver les anciennes validations avec leur date et leur portée historiques.
Pour le README principal, suivre [la présentation graduée](README_FORMAT.md).
Conserver la référence détaillée dans le manuel et vérifier les liens après déplacement.

## Compte rendu de la mission

Nommer les pages modifiées et leurs équivalents de langue.
Décrire le résultat attendu, les contrôles exécutés et les écarts restants.
Ne pas annoncer de conformité WCAG, STE ou ISO sans les preuves nécessaires.
Ne pas présenter une simulation comme un essai auprès d'un débutant.

Le travail reste local. Aucun téléchargement, achat, service ou push n'est
autorisé par cette mission. Le support Seestar reste une source en lecture seule.
