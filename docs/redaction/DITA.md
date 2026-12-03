# Structurer le manuel avec DITA 1.3

[English version](DITA.en.md)

## Choix du projet

DITA signifie Darwin Information Typing Architecture.
Cette norme OASIS structure des rubriques XML et leur assemblage dans des cartes.
GNU Astrolist utilise DITA 1.3 Base Edition pour un export du manuel bilingue.
Les Markdown restent les sources éditoriales canoniques des 30 rubriques générales.
Les quatre rubriques de commandes et les deux notices sont des sources DITA révisées directement.
L'export est reconstructible hors ligne depuis l'environnement de développement verrouillé.
Cet environnement inclut `markdown-it-py`; aucune installation automatique n'est réalisée par le générateur.

## Rubriques génériques et besoins du lecteur

Le projet utilise uniquement les éléments génériques `topic` et `map`.
Ce choix conserve chaque guide complet sans prétendre le réécrire en procédure spécialisée.
Les cartes générales regroupent 15 rubriques par langue selon les quatre besoins Diátaxis.
Un cinquième groupe donne accès au dépannage par symptôme.
Les groupes portent des attributs `outputclass` explicites.
Le README court introduit le projet dans le groupe d'explication.
Le document détaillé `GUIDE_UTILISATEUR.md` et sa traduction rejoignent le groupe de référence.
Ces attributs ne créent pas une spécialisation DITA `task`, `concept` ou `reference`.
Le français utilise `xml:lang="fr-CA"`; l'anglais utilise `xml:lang="en"`.
Les cartes de publication ajoutent deux rubriques de commandes et une notice par langue.
Elles regroupent donc 18 rubriques par langue, sans dupliquer leur texte.
Les notices conservent avertissements, droits et références utiles du manuel.

## Traçabilité et reconstruction

Le manifeste des rubriques générales relie chaque rubrique à sa source Markdown et à son empreinte SHA-256.
Il conserve les empreintes des ressources locales référencées et la version du parseur.
Pour les textes UTF-8 `.md`, `.svg`, `.json`, `.py`, `.txt` et `LICENSE`, les empreintes utilisent des fins de ligne LF.
La normalisation ne modifie pas les sources; les copies CRLF produisent le même export.
Les autres espaces restent significatifs et les fichiers binaires ne sont pas normalisés.
Les identifiants de rubriques dépendent du nom source et de la langue.
Les identifiants de sections dépendent des titres et distinguent leurs répétitions.
Un changement de titre peut donc changer une ancre.
Les liens vers une rubrique exportée ciblent le fichier DITA et son identifiant.
Les autres liens locaux gardent leur cible source, hors du manuel exporté.
Les images ne sont pas copiées; leurs liens relatifs gardent les ressources versionnées.

1. Suivre [les étapes de reconstruction](../dita/README.md).
2. Exécuter le mode `--check` après la reconstruction.

Résultat attendu : 30 rubriques cohérentes avec leurs sources et leurs cartes.
Le mode de contrôle compare les octets attendus sans écrire de fichier.
Il vérifie les liens locaux et les identifiants; il ne vérifie pas les destinations Internet.

## Conversion et refus explicites

Le générateur convertit les paragraphes, titres, commandes, listes, tableaux, images et liens.
Il conserve le texte des commandes et les alternatives textuelles des images.
Il utilise `pre` pour les blocs de code et `ph` pour le code en ligne.
Les niveaux de titres secondaires sont conservés comme métadonnées de sections plates.
Les structures non prises en charge sont refusées au lieu d'être supprimées.
La documentation du générateur précise ces limites.
Une modification bilingue doit être suivie d'une reconstruction des deux langues.
Les règles de langage clair et d'accessibilité restent requises dans les sources.

## Publication commune aux quatre formats

La [procédure de publication](../PUBLICATION.md) décrit PDF, HTML5, pages man et GNU Info.
PDF2 de DITA Open Toolkit et Apache FOP produisent le PDF, sans LaTeX.
DITA Open Toolkit produit HTML5; le roff et Texinfo utilisent les mêmes rubriques.
Texinfo est un intermédiaire vers GNU Info, pas une source éditoriale indépendante.

Les guides généraux passent de Markdown à DITA par `scripts/build_dita_manual.py`.
Les commandes sous `docs/man` et les notices sous `docs/publication` se révisent directement en DITA.
`scripts/manual_sources.py` assemble les cartes communes aux quatre formats.
La commande de publication ne régénère jamais les Markdown.

Avec les outils locaux configurés, publier dans un dossier neuf :

```powershell
python scripts/publish_manual.py --output local/manual-publication
```

Résultat attendu : les quatre formats sont produits pour les langues choisies.
Conserver les sorties complètes, outils, fichiers temporaires et rapports personnels sous `local/`, ignoré par Git.
Ne jamais les placer sur les supports ou archives Seestar.
Cette procédure ne vaut pas autorisation d'installer un service ou de publier sur Internet.

Deux copies PDF publiques du manuel font exception : [français](../manual/fr/GNU-Astrolist-manuel.pdf) et [anglais](../manual/en/GNU-Astrolist-manual.pdf).
Produire ces copies depuis DITA avec PDF2/FOP, puis les vérifier avant de les versionner sous `docs/manual/`.
Cette exception ne s'étend pas aux rapports personnels ni aux autres sorties de publication.
Le [guide des copies publiques](../manual/README.md) et le [manifeste des empreintes](../manual/manifest.json) documentent ces fichiers.
Une empreinte ne prouve aucune conformité ni accessibilité.

## Validation de grammaire et limites des preuves

Les déclarations DOCTYPE nomment les DTD officielles DITA 1.3 Base Topic et Base Map.
Une validation DTD doit résoudre ces déclarations vers les grammaires OASIS locales.
Le générateur ne charge pas ces DTD et ne déclenche aucun téléchargement.
Son contrôle XML interne vérifie la structure XML, les identifiants et les références produites.
Ce contrôle n'équivaut pas à une validation de grammaire.
La validation de grammaire utilise les schémas OASIS RELAX NG `basetopic.rng` et `basemap.rng`.
Elle couvre 30 rubriques générales et deux cartes générales.
Avec quatre rubriques de commandes et deux cartes de commandes, le périmètre historique comprenait 38 fichiers XML.
La preuve historique est consignée dans le [relevé du 3 décembre 2026](../dita/validation.json).
Ce relevé identifie les fichiers contrôlés et les résultats; il ne déclare pas une conformité globale du projet.
Le périmètre actuel contient 42 fichiers XML : 30 rubriques générales, quatre commandes, deux notices et six cartes.
Les deux cartes de publication et les deux notices complètent le périmètre historique.
Le fichier versionné `docs/publication/validation.json` sera la preuve finale après contrôle de cette nouvelle chaîne.
Aucun résultat encore non vérifié n'est déclaré réussi ici.
L'essai DTD avec lxml a atteint la limite d'amplification d'entités du validateur, sans établir un défaut XML.
Aucune validation DTD réussie n'est annoncée.
Une validation de grammaire réussie ne prouve pas la pertinence des instructions ni la fiabilité scientifique.
Elle ne remplace pas les essais débutants ou les contrôles d'accessibilité par format.
La revue formelle ISO/IEC/IEEE 26514:2022 reste distincte et ouverte.
Ne déclarer une validation externe réussie qu'après son exécution et la conservation de ses résultats.

## Références officielles

- [OASIS DITA 1.3 — Base Edition](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/dita-v1.3-os-part1-base.html).
- [Grammaires officielles de Base Edition](https://docs.oasis-open.org/dita/dita/v1.3/os/part1-base/dita-v1.3-os-part1-base-grammars.zip).
- [Charte de rédaction bilingue](README.md).

Les grammaires conservent leurs droits et notices OASIS.
Le présent guide explique les choix du projet sans reproduire le texte protégé de la norme.
