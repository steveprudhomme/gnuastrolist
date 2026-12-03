# Catalogue orbital des astéroïdes

[English version](ASTEROID_SOURCE.en.md)

Une orbite décrit le trajet d'un objet. Une magnitude décrit sa luminosité : une valeur plus petite indique un objet plus brillant.
Une empreinte SHA-256 permet de vérifier que le contenu d'un fichier n'a pas changé.

NASA/JPL Solar System Dynamics, Small-Body Database Query API **1.0**.
Données récupérées le **2026-11-17**. Attribution NASA/JPL-Caltech; aucune
affiliation ni approbation de ce logiciel n'est revendiquée.

La [FAQ SSD, rubrique publication](https://ssd.jpl.nasa.gov/faq.html)
indique que les données du site sont du domaine public, réutilisables sans
permission, avec citation recommandée et signalement des modifications.
Ce statut concerne les données factuelles, pas les logos ni le code du site.
Le code original du générateur et du moteur reste GPL-3.0-or-later.

## Sélection et empreinte

La copie embarquée contient **1 000 astéroïdes numérotés**, de (1) Ceres à (1000) Piazzia.
Ils sont triés par identifiant SPK. Ce n'est ni un catalogue exhaustif,
ni une sélection de tous les objets les plus brillants. Les noms anglais de la
source sont conservés. Une copie JSON locale permet d'étendre la sélection.

Requête exacte :

```text
https://ssd-api.jpl.nasa.gov/sbdb_query.api?fields=spkid%2Cpdes%2Cname%2Cepoch%2Cequinox%2Ca%2Ce%2Ci%2Com%2Cw%2Cma%2CH%2CG%2Corbit_id&sb-kind=a&sb-ns=n&sort=spkid&limit=1000&full-prec=true
```

SHA-256 de la réponse brute avant transformation :
`5d14ee1a784dfba0e415fd58373a339dbe0ff820f8a0a7be0fdc0c78fa823157`.
Les données sources évoluent : une nouvelle requête ne reproduira pas forcément
cette empreinte. Garder sa réponse locale pour pouvoir reconstruire la même copie.

Transformation : validation du schéma et des orbites, puis ajout de `astrolist_retrieved_on`.
Les données sont sérialisées en JSON canonique UTF-8, puis compressées avec gzip, sans nom de fichier ni date interne. Aucune valeur orbitale n'est corrigée.

Prérequis : disposer de la réponse locale vérifiée et de l'environnement de développement.

1. Depuis la racine du projet, exécuter la commande suivante.

```powershell
python scripts/build_asteroid_catalog.py --source local/asteroid-source/sbdb.json --output src/gnu_astrolist/data/asteroids.json.gz --retrieved-on 2026-11-17
```

Résultat attendu : le générateur crée `asteroids.json.gz` depuis les sources locales.

Le générateur exige l'empreinte ci-dessus par défaut. Pour une nouvelle réponse
vérifiée, fournir son empreinte réelle avec `--expected-sha256`.
Mettre à jour la présente notice ainsi que les références et tests concernés.

## Unités et conventions

L'époque désigne la date de référence des éléments orbitaux. AU signifie unité astronomique, une distance fondée sur la distance Terre–Soleil.
TDB désigne l'échelle de temps dynamique utilisée ici; J2000 identifie le repère des coordonnées.

Voir la [documentation SBDB Query](https://ssd-api.jpl.nasa.gov/doc/sbdb_query.html).

| Champ | Convention |
| --- | --- |
| `pdes`, `name`, `spkid`, `orbit_id` | Numéro mineur, nom, identifiant SPK et solution orbitale |
| `epoch` | Jour julien TDB; 2461200.5 pour toutes les orbites embarquées |
| `equinox` | J2000, éléments héliocentriques dans l'écliptique J2000 |
| `a`, `e` | Demi-grand axe en AU, excentricité sans unité |
| `i`, `om`, `w`, `ma` | Inclinaison, nœud ascendant, argument du périhélie, anomalie moyenne en degrés |
| `H`, `G` | Magnitude absolue et pente H-G; valeurs absentes conservées |

Seules les orbites elliptiques numérotées, avec `a > 0`, `0 ≤ e < 1` et
inclinaison entre 0 et 180°, sont acceptées. Les doublons sont des erreurs.
La version API est contrôlée. `H` ne remplace jamais la magnitude apparente, qui décrit la luminosité vue par l'observateur.
Pour les **896 valeurs G manquantes**, le moteur suppose explicitement 0,15.
Une valeur H absente laisse la magnitude apparente inconnue.

## Accès responsable

Le programme, les générateurs et les tests ordinaires ne téléchargent aucune
orbite. Pour acquérir une nouvelle réponse, respecter la [politique d'accès JPL](https://ssd-api.jpl.nasa.gov/doc/index.php).
Utiliser des requêtes séquentielles et un cache local.
Fournir un en-tête User-Agent identifiant réellement l'application, sa version et un contact.
Temporiser en cas d'erreur.
Ne pas interroger l'API pour chaque astéroïde ou à chaque lancement.

Les limites scientifiques et les comparaisons indépendantes sont décrites dans
[le guide astéroïdes](../../../docs/ASTEROIDS.md).
