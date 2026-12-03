# Vérifier une modification documentaire

[English](REVIEW.en.md) · [Charte](README.md)

## Préparer la revue

1. Choisis une tâche du lecteur.
2. Indique le résultat attendu.
3. Repère la page française et sa page anglaise.
4. Compare leurs exemples, commandes, unités et limites.
5. Note chaque vérification dans la demande de modification.

La documentation ancienne reste suivie dans [le plan de migration](MIGRATION.md).
Une traduction manquante ne doit jamais être annoncée comme disponible.

## Contrôler le contenu

- [ ] Le titre décrit la tâche ou le sujet.
- [ ] Chaque étape numérotée contient une action.
- [ ] La condition précède l'action.
- [ ] Les phrases de procédure visent au plus 20 mots.
- [ ] Les phrases explicatives visent au plus 25 mots.
- [ ] Chaque terme technique est expliqué au premier emploi.
- [ ] Le tutoriel vise 10 ans; les autres explications visent le début du secondaire.
- [ ] Chaque passage complexe possède une explication simple ou un schéma décrit en texte.
- [ ] Les commandes et les libellés correspondent au logiciel.
- [ ] Les exemples français et anglais donnent le même résultat attendu.
- [ ] Les sources et les limites des résultats sont indiquées.
- [ ] Les licences et les citations normatives restent intactes.

Un comptage de mots ne prouve pas la clarté. Les commandes, noms propres et
citations peuvent exiger une exception expliquée dans la revue.

## Contrôler l'accessibilité

- [ ] Les titres suivent un ordre logique.
- [ ] Chaque lien indique sa destination ou son objectif.
- [ ] Chaque image utile a un texte de remplacement.
- [ ] Le texte explique aussi l'information essentielle du schéma.
- [ ] La couleur n'est pas le seul moyen de transmettre une information.
- [ ] Les contrastes sont vérifiés selon les critères applicables.
- [ ] Le contenu reste lisible sur un écran étroit.
- [ ] Les commandes et liens interactifs fonctionnent au clavier.
- [ ] Le format livré préserve l'ordre de lecture et la langue du contenu.

Pour un PDF, vérifier aussi les balises, le texte sélectionnable et l'ordre
de lecture. Un PDF produit par le logiciel n'est pas automatiquement accessible.
Pour le terminal, vérifier l'aide, les retours à la ligne et les erreurs.
Si un critère ne s'applique pas, expliquer pourquoi. Ne pas le marquer « réussi ».

## Vérifier les formats du manuel

- [ ] Les cartes DITA référencent les bonnes rubriques et les bonnes langues.
- [ ] Les identifiants, liens et alternatives aux images sont vérifiés.
- [ ] Les exports DITA correspondent aux sources canoniques.
- [ ] Les pages `man` sont reconstruites depuis leurs sources DITA.
- [ ] Les options et exemples `man` correspondent aux commandes actuelles.
- [ ] Les sources LaTeX correspondent aux mêmes rubriques DITA.
- [ ] Les PDF ont été compilés et inspectés, avec leurs limites consignées.
- [ ] La validation par grammaire OASIS est distinguée du simple contrôle XML.

Une modification des rubriques exige une nouvelle reconstruction des formats concernés.
La compilation ou le rendu ne remplace pas les contrôles d'accessibilité.

## Faire essayer la procédure avec des lecteurs

1. Donne les deux versions du même scénario à des lecteurs débutants adaptés aux langues.
2. Observe chaque essai sans expliquer les étapes à la place du guide.
3. Demande au lecteur de décrire le résultat avec ses mots.
4. Note les difficultés sans publier son identité.
5. Corrige les passages qui bloquent la tâche.
6. Rejoue le scénario corrigé.

L'essai peut utiliser des lecteurs différents selon la langue. Garder le même
exemple, les mêmes unités et le même résultat attendu.

## Consigner les preuves

Indiquer la date, les pages, les versions et le scénario vérifiés.
Séparer les résultats automatiques, les revues manuelles et les essais débutants.
Utiliser « à vérifier » quand une preuve manque. La liste ne certifie aucune norme.

Depuis la racine, exécuter le contrôle existant :

```powershell
python scripts/check_repository.py
```

Résultat attendu : `Structure, liens locaux et versions : OK`.
Ce contrôle ne vérifie ni le niveau scolaire, ni WCAG, ni le dictionnaire STE.
