# Contribuer à GNU Astrolist

[English version](CONTRIBUTING.en.md)

Les lots approuvés **ECC-A à ECC-I** se réalisent avec ECC.
Conserver leur identifiant dans les plans, changements et comptes rendus.
Lire la [méthode ECC](docs/DEVELOPPEMENT_ECC.md).
Pour une prochaine étape, sélectionner le premier lot incomplet dans ROADMAP.md.
La réponse doit mentionner explicitement l'usage d'ECC.
Cette demande ne déclenche pas à elle seule l'implémentation.

Merci de contribuer à GNU Astrolist.

La consigne actuelle est de travailler uniquement dans les copies locales.
Documenter chaque lot dans le tutoriel avec des images explicatives versionnées.
Les opérations GitHub ci-dessous décrivent le processus de contribution futur;
elles restent différées tant que cette consigne locale est en vigueur. Une
instruction explicite de publication peut autoriser une branche donnée, comme
le lot autonome ECC-D à ECC-I; cela n’autorise pas sa fusion.

La documentation est désormais bilingue, en français et en anglais.
Appliquer la [charte de rédaction](docs/redaction/README.md) aux nouveaux textes et aux textes révisés.
Mettre à jour les deux langues dans la même modification.
Les identifiants Python, commandes et options restent inchangés, en anglais.
L'interface actuelle reste en français; cette politique ne livre pas une interface anglaise.
Viser 20 mots par phrase de procédure et 25 par phrase explicative.
Définir les termes techniques et reprendre les libellés exacts de l'interface.
Viser le début du secondaire; le tutoriel conserve son parcours dès 10 ans.
Les contributions en code, documentation, traduction et validation scientifique
sont bienvenues.
Le cycle est **Goal / Produce / Submit / Wait / Repeat**.
Il signifie : définir un résultat vérifiable, produire un changement ciblé, le soumettre, attendre la revue, puis corriger.

1. Créez une branche courte à partir de `main`.
2. Installez un environnement isolé avec le [verrou adapté](requirements/README.md).
3. Ajoutez ou adaptez les tests.
4. Ajoutez un [fragment de changement](changes/README.md) de type `bug`, `improvement` ou `feature`.
5. Si le changement rompt la compatibilité, indiquez `breaking = true`.
6. Exécutez `pytest`.
7. Exécutez `ruff check .`.
8. Exécutez `python -B scripts/versioning.py check`.
9. Exécutez `python -B scripts/versioning.py preview`.
10. Si la publication est autorisée, soumettez une demande d'intégration décrivant le problème, la solution et les limites restantes.

Résultat attendu : les contrôles passent et la proposition permet une revue du changement.
Une demande d'intégration, ou PR, propose une modification à relire avant sa fusion.

Avant les prochains lots, détailler le plan dans ROADMAP.md et l'enregistrer
dans un commit local. Maintenir les Markdown concernés, notamment le tutoriel,
le journal des changements et les notices de données. Utiliser des branches
courtes et le modèle de demande d'intégration fourni.

Les contributions originales sont sous GPL-3.0-or-later, sans cession globale
des droits. Ajouter sa propre attestation `git commit -s` après lecture du
[DCO](DCO.fr.md). Ne pas attester au nom d'un tiers. Préserver les avis de licence
et ajouter un en-tête SPDX aux nouveaux fichiers Python.

L'installation détaillée est dans [INSTALL.md](INSTALL.md). Exécuter aussi
`python scripts/check_repository.py` et, pour une livraison,
`python -m build` puis `python scripts/check_distribution.py`.
Les tests courants restent hors réseau; simuler les réponses des services.
Les exemples publics utilisent uniquement des données publiques ou synthétiques.
Respecter [PRIVACY.md](PRIVACY.md) et [SECURITY.md](SECURITY.md).

Une modification de méthode scientifique demande des références et des cas
de comparaison; un changement d'architecture demande une décision documentée.
Voir [GOVERNANCE.md](GOVERNANCE.md) et [docs/VALIDATION.md](docs/VALIDATION.md).

Le [processus SemVer](docs/VERSIONNAGE.md) calcule la prochaine livraison depuis
les fragments. Un ticket sans correction ne prépare pas de version. Le numéro,
le tag et la Release ne sont pas modifiés automatiquement à chaque PR.

Le code doit rester lisible sous Python 3.11 et plus récent. Les nouvelles
données astronomiques doivent avoir une provenance, une version et des
conditions de redistribution documentées. Aucun résultat céleste ne doit être
inventé pour satisfaire un exemple ou un test.


Contrôles complémentaires : [qualité ECC-E](docs/QUALITE.md),
[état GitHub observé](docs/GOUVERNANCE_VERIFIEE.md) et [livraison](docs/RELEASE.md).

## Revue documentaire

SPDX est un identifiant standard de licence.
SemVer distingue les versions majeures, mineures et correctives.
Un verrou fixe les versions des dépendances utilisées dans un environnement.
Fournir un texte alternatif et une explication textuelle pour les schémas utiles.
Identifier les exemples synthétiques; ne pas fabriquer de captures.
Vérifier les deux langues avec les mêmes exemples, unités et résultats attendus.
Consigner les essais débutants et contrôles d'accessibilité manquants.
Ne pas annoncer de conformité non vérifiée.

## Reconstruire la publication du manuel

Suivre le [guide de publication](docs/PUBLICATION.md) pour PDF, HTML5, pages man et GNU Info.
La chaîne utilise DITA-OT PDF2/FOP et HTML5, puis Texinfo pour GNU Info, sans LaTeX.
Java 17 ou plus récent est requis pour cette chaîne DITA-OT.
Les rubriques DITA canoniques des commandes alimentent aussi les pages man.

Si un guide Markdown change :

1. Mettre à jour ses versions française et anglaise.
2. Exécuter `python scripts/build_dita_manual.py`.
3. Exécuter `python scripts/build_publication_maps.py`.
4. Exécuter `python scripts/publish_manual.py --check-sources`.

Le dernier contrôle ne nécessite pas les outils de rendu. Il convient à la CI, sans prouver une publication réussie.
Pour les rendus, configurer les outils portables avec `docs/publication/tools.example.json` et `local/manual-tools.json`.
La commande commune est :

```powershell
python scripts/publish_manual.py --output local/manual-publication --tools local/manual-tools.json
```

Les deux langues sont sélectionnées par défaut. `--language fr` ou `--language en` limite la publication à une langue.
Le script ne télécharge ni n'installe d'outil.
Garder les outils, sorties complètes et rapports personnels sous `local/`, ignoré par Git, hors des supports Seestar.
Ne pas modifier directement les sorties générées.
Consigner les versions d'outils, les fichiers inspectés et les limites par langue et format.
Les anciennes preuves LaTeX restent historiques. Elles ne prouvent pas la réussite de la nouvelle chaîne.

### Exception : copies PDF publiques

Seules les deux copies PDF publiques du manuel font exception aux sorties locales ignorées :

- [Manuel français](docs/manual/fr/GNU-Astrolist-manuel.pdf).
- [English manual](docs/manual/en/GNU-Astrolist-manual.pdf).

Produire ces copies depuis DITA avec PDF2/FOP, puis les vérifier avant de les versionner sous `docs/manual/`.
Elles ne contiennent aucun rapport personnel.
Le [guide des copies publiques](docs/manual/README.md) décrit leur préparation.
Le [manifeste des empreintes](docs/manual/manifest.json) permet de vérifier leurs fichiers.
Une empreinte identifie le contenu; elle ne certifie ni accessibilité ni conformité.
