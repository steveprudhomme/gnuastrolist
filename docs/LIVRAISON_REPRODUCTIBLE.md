# Environnements et livraison reproductibles — ECC-D

[English version](LIVRAISON_REPRODUCTIBLE.en.md)

Un verrou fixe les versions des dépendances pour un environnement donné.
Une empreinte permet de contrôler l'intégrité d'un fichier.
Le projet dispose de quatre verrous avec versions exactes et empreintes :
Windows/Linux x86-64, Python 3.11/3.13. NumPy est une dépendance directe, car le
code l'importe directement. La procédure de reconstruction est dans
[requirements/README.md](../requirements/README.md).

L'environnement historique `.venv` héritait de paquets système et présentait
des conflits provenant d'un autre logiciel. Il est conservé; les contrôles de
livraison utilisent désormais des environnements sans paquets système, créés
sous `local/`. Aucun outil n'est installé globalement.

## Procédure

1. Installer un correctif récent de la version Python choisie.
2. Créer l'environnement isolé selon le guide des verrous.
3. Installer le fichier correspondant avec `--require-hashes`.
4. Installer le projet avec `--no-deps --no-build-isolation`.
5. Vérifier `pip check`, ou `uv pip check` dans l'environnement géré.
6. Exécuter les tests et contrôles du dépôt.
7. Construire les archives wheel et sdist.
8. Vérifier leur contenu.
9. Installer la wheel dans un environnement distinct.
10. Hors du dossier source, lancer les dix sélections et les exports hors ligne.
11. Produire l'inventaire local :

```powershell
local/ecc-dev/Scripts/python scripts/environment_manifest.py --dist dist --output local/environment-manifest.json
```

Une wheel est une archive d'installation Python. Une sdist contient les sources.
Un SBOM est un inventaire structuré des composants logiciels.
Cet inventaire contient les dépendances d'exécution, leurs licences déclarées
et les empreintes des archives/verrous. Il ne contient ni chemins personnels,
ni inventaire Seestar. Il n'est pas un SBOM normalisé ou une signature. Un
paquet Python qui ne redistribue pas ses dépendances ne les relicencie pas;
une future distribution autonome devra produire le SBOM et les notices adaptés.

## Validation initiale avant relèvement de la version minimale

Windows, environnements isolés : 564 tests réussis, trois ignorés sous Python
3.13.6 (Astropy 8.0.2, NumPy 2.5.5) et Python 3.10.16 (Astropy 6.1.7,
NumPy 2.2.6). Le nombre d'avertissements IERS/ERFA varie selon les tables et
versions : 12 sous 3.13, 87 sous 3.10. Aucun avertissement n'est masqué.

L'ancien interpréteur 3.10.0 de cette machine échoue au démarrage de pytest
9.2.0, avant les tests de l'application. Il n'est pas utilisé comme environnement
de livraison validé. Le verrou de dépendances ne fige pas l'interpréteur lui-même :
sa version exacte est consignée dans l'inventaire. Les résultats Linux et les
derniers commits se vérifient dans la CI, pas par extrapolation des essais Windows.


## Compatibilité approuvée après l'audit ECC-E

Le propriétaire a approuvé le passage à Python **3.11 minimum**. Les verrous
3.10 sont retirés : les correctifs de Pillow/filelock exigeaient Python 3.11.
Pillow >=13 (rendu PDF) et filelock >=4.2.1 (outils d'audit) imposent les
versions minimales corrigées; la matrice cible désormais 3.11/3.13.
Les essais 3.10 ci-dessus sont des preuves historiques, pas un support actuel.

L'inventaire exige un dossier parent existant sous `local/`, refuse liens et
collisions et publie atomiquement. Ajouter `--overwrite` pour remplacer un
inventaire existant, jamais pour autoriser l'écrasement d'une source.
