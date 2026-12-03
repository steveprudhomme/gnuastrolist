# Installation et développement

[English version](INSTALL.en.md)

Python 3.11 ou plus récent est requis. Depuis la racine du dépôt, créer un
environnement isolé; les catalogues sont inclus dans le paquet.

Pour un développement ou une livraison reproductible, utiliser les
[verrous avec empreintes](requirements/README.md) de la plateforme et version
Python choisies. Les commandes ci-dessous restent une installation libre
dans les plages compatibles, sans verrouillage de toutes les versions.

Un environnement isolé sépare les dépendances du projet des autres logiciels.
Un verrou fixe les versions; les empreintes permettent de vérifier les fichiers téléchargés.

1. Créer l'environnement :

   ```powershell
   py -m venv .venv
   ```

2. Installer le projet et ses outils de développement :

   ```powershell
   .venv\Scripts\python -m pip install -e ".[dev]"
   ```

3. Exécuter les tests :

   ```powershell
   .venv\Scripts\python -m pytest
   ```

4. Vérifier le code avec Ruff :

   ```powershell
   .venv\Scripts\python -m ruff check .
   ```

5. Construire le paquet :

   ```powershell
   .venv\Scripts\python -m build
   ```

Résultat attendu : les tests et Ruff réussissent; la construction produit les archives du paquet.

Sous Linux/macOS, utiliser `python3 -m venv .venv`, puis remplacer
`.venv\Scripts\python` par `.venv/bin/python`.

L'installation initiale télécharge les dépendances. Le calcul astronomique et
les catalogues fonctionnent ensuite avec `--offline`. Sans cette option, les
coordonnées demandées sont envoyées aux fournisseurs météo; voir la [confidentialité](PRIVACY.md).

Voir le [tutoriel](docs/TUTORIEL.md) pour un exemple complet et les
[contrôles de validation](docs/VALIDATION.md) pour la portée des tests.
