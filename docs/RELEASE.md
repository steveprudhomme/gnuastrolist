# Préparer une version

[English version](RELEASE.en.md)

Une livraison rassemble les fichiers d'une version destinée aux utilisateurs.
Une PR est une demande d'intégration. Un fragment est une courte fiche de changement.
Une wheel est une archive d'installation Python. Une sdist est une archive des sources.
Un SBOM est un inventaire structuré des composants logiciels.

Le [guide du versionnage](VERSIONNAGE.md) définit la politique SemVer et les
fragments `bug`, `improvement`, `feature`. Examiner d'abord le calcul :

```powershell
python -B scripts/versioning.py check
python -B scripts/versioning.py preview
python -B scripts/versioning.py prepare --date 2026-11-17
```

La date est un exemple.
Sur instruction explicite et depuis une branche de livraison propre, ajouter `--apply` à la dernière commande.
Relire le diff, la liste des modifications.
Soumettre une PR de préparation.
L'outil ne crée aucun commit, tag, signature ou Release. Les étapes ci-dessous restent à vérifier avant publication.

1. [ ] Vérifier les fragments en attente, le niveau calculé et les ruptures.
2. [ ] Préparer les numéros, notes datées et marqueurs `released_in` avec l'outil.
3. [ ] Garder séparée la PR de livraison des changements fonctionnels.
4. [ ] Relire les changements, la provenance, les licences et les données publiées.
5. [ ] Vérifier les protections de main et les contrôles requis sur GitHub.
6. [ ] Vérifier tests, Ruff et contrôle du dépôt sous Windows/Linux.
7. [ ] Mettre à jour ensemble pyproject.toml, __version__ et CHANGELOG.md.
8. [ ] Construire les archives sdist et wheel.
9. [ ] Contrôler leur contenu.
10. [ ] Installer la wheel dans un environnement neuf, hors du répertoire des sources.
11. [ ] Exécuter hors ligne les dix sélections ci-dessous, seules et combinées.
12. [ ] Exporter TXT/PDF hors des sources.
13. [ ] Vérifier le verrou du cache.
14. [ ] Vérifier la simulation de rétention.
15. [ ] Vérifier le refus des archives sources synthétiques, sans accès au disque Seestar réel.
16. [ ] Exécuter la couverture avec branches.
17. [ ] Exécuter le typage progressif.
18. [ ] Exécuter le contrôle de secrets courant et historique.
19. [ ] Exécuter un audit actualisé de chaque verrou.
20. [ ] Comparer les références satellitaires gelées.
21. [ ] Relire les limites et budgets de performance, sans prétendre valider toutes les observations.
22. [ ] Vérifier les exports ECC-A : nouveau TXT/PDF, refus de rapport existant et remplacement explicite `--overwrite`.
23. [ ] Vérifier la préservation des entrées et archives avec des fichiers Seestar synthétiques.
24. [ ] Vérifier les états météo ECC-B avec des réponses synthétiques : valeurs partielles, panne des fournisseurs et mode hors ligne.
25. [ ] Vérifier la conservation des objets et avertissements dans le TXT/PDF.
26. [ ] Vérifier ECC-C : un paramètre invalide avec actualisation forcée est refusé sans réseau, cache ni remplacement de rapport.
27. [ ] Hors des sources, vérifier une commande valide et les budgets depuis la wheel installée.
28. [ ] Établir les empreintes SHA-256 des fichiers réellement distribués.
29. [ ] Vérifier les dépendances distribuées et leurs notices.
30. [ ] Si des dépendances ou exécutables sont embarqués, produire un SBOM adapté.
31. [ ] Installer le verrou avec empreintes correspondant à Python/OS.
32. [ ] Installer ensuite le projet sans résolution implicite.
33. [ ] Exécuter `uv pip check`.
34. [ ] Générer l'inventaire avec `scripts/environment_manifest.py`.
35. [ ] Effectuer une revue de secrets et des données personnelles, incluant l'historique avant la première publication d'une archive complète.
36. [ ] Faire relire la demande d'intégration.
37. [ ] Vérifier la CI distante.
38. [ ] Créer le tag et les signatures avec les clés du mainteneur.
39. [ ] Publier uniquement sur instruction du mainteneur.

Les dix sélections sont `variable_stars`, `messier`, `caldwell`, `ngc`, `bayer`,
`flamsteed`, `asteroids`, `comets`, `satellites` et `debris`.
La CI désigne les contrôles automatiques d'intégration continue.
Voir le [guide des exports](EXPORTS.md) et la [livraison reproductible](LIVRAISON_REPRODUCTIBLE.md).
Ne jamais inventer de signature.

La présence de cette liste n'indique pas que ses étapes ont été effectuées.


Pour ALTMAX, vérifier une commande sans plafond (90°), une zone 20°–80°,
les bornes refusées avant actualisation et le refus `--alt-center` avec plafond.
Comparer écran/TXT/PDF et la note d'inclusion partielle depuis la wheel installée.
Le schéma `plafond-hauteur.svg` et les régressions doivent figurer dans la sdist.
