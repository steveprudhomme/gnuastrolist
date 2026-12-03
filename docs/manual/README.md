# Lire et reconstruire les PDF de référence

[English version](README.en.md)

## Lire le manuel complet

- **[Manuel complet — PDF français](fr/GNU-Astrolist-manuel.pdf)**.
- **[Complete manual — English PDF](en/GNU-Astrolist-manual.pdf)**.

Ces PDF sont des copies publiques de documentation, versionnées avec le projet.
Ils ne sont jamais des rapports d'observation personnels produits par l'application.
Les sources Markdown et DITA sont **canoniques** : elles contiennent le texte de référence à modifier.
Ne pas corriger directement un PDF.
Les copies proviennent de DITA/FOP, sans LaTeX.
Les anciennes validations gardent leur date et leur portée historiques.

## Reconstruire les copies

Prérequis : disposer des sources à jour et des outils locaux configurés selon le [guide de publication](../PUBLICATION.md).
Le dossier `local/manual-reference-build` doit être neuf et ne pas exister avant la reconstruction.
Depuis la racine du projet sur l'ordinateur :

1. Reconstruire les quatre formats dans les deux langues :

   ```powershell
   python scripts/publish_manual.py --output local/manual-reference-build
   ```

2. Contrôler les sorties :

   ```powershell
   python scripts/check_manual_outputs.py --output local/manual-reference-build
   ```

3. Ouvrir le PDF français pour vérifier son contenu et ses métadonnées.
4. Ouvrir le PDF anglais pour effectuer la même vérification.
5. Vérifier que les PDF ne contiennent aucune donnée personnelle ni chemin privé.
6. Après réussite des vérifications, copier le PDF français :

   ```powershell
   Copy-Item local/manual-reference-build/fr/pdf/manual-fr.pdf docs/manual/fr/GNU-Astrolist-manuel.pdf
   ```

7. Copier le PDF anglais :

   ```powershell
   Copy-Item local/manual-reference-build/en/pdf/manual-en.pdf docs/manual/en/GNU-Astrolist-manual.pdf
   ```

8. Consigner les empreintes des copies dans `docs/manual/manifest.json`.

Les dossiers `docs/manual/fr` et `docs/manual/en` doivent exister avant les copies.
Les commandes `Copy-Item` remplacent les copies de référence existantes; elles ne doivent viser aucun rapport personnel.
Résultat attendu : les deux PDF de référence correspondent aux fichiers générés et vérifiés.
Le [manifeste](manifest.json) identifie les copies par leurs empreintes SHA-256, des empreintes de contenu pour vérifier leur intégrité.
Une empreinte n'est ni une signature cryptographique d'auteur ni une certification scientifique.
Le manifeste doit être actualisé après chaque remplacement des PDF.

## Distinguer copie publique et reconstruction locale

Les sorties complètes restent dans `local/manual-reference-build` : PDF, HTML5, man, Info et intermédiaires Texinfo.
Seules les deux copies PDF publiques vérifiées sont destinées au dossier `docs/manual/`.
La reconstruction et la copie ne créent ni commit, ni push, ni publication GitHub.
Toute publication distante demande une autorisation distincte.
Les outils, caches et rapports personnels restent locaux, hors des archives Seestar en lecture seule.
Les contrôles de fichiers ne remplacent ni audit d'accessibilité ni essai avec un débutant.

Voir le [relevé de publication](../publication/validation.json) et le [README principal](../../README.md).
