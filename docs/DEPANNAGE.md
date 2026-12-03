# Trouver une solution à partir du problème

[English](DEPANNAGE.en.md) · [Documentation](README.md)

## Aucun objet ne correspond aux critères

Le message affiché est `Aucun objet du catalogue ne satisfait les critères.`
Il peut décrire un résultat normal. Un objet doit respecter plusieurs conditions au même instant calculé.

1. Vérifie la date et la plage horaire de ta commande.
2. Vérifie les limites d'azimut et de hauteur.
3. Si une magnitude manque, consulte les notes du catalogue.
4. Pour examiner le filtre de luminosité, relance avec `--all-magnitudes`.

Résultat attendu : le rapport indique les objets retenus ou confirme une liste vide.
`--all-magnitudes` change la sélection. Ce n'est pas une correction d'erreur.
Un résultat vide ne prouve pas qu'aucun objet céleste existe dans cette direction.

## Les directions semblent ignorer mes limites

Avec `--az-min 0 --az-max 360`, toutes les directions sont autorisées.
Un azimut indique la direction autour de l'horizon : nord 0°, est 90°, sud 180°, ouest 270°.

1. Lis la ligne `Champ de vision` du rapport.
2. Compare cette ligne aux limites demandées.
3. Pour examiner le sud-ouest, essaie `--az-min 180 --az-max 270`.

Résultat attendu : la zone horizontale va du sud vers l'ouest.
Ce réglage ne garantit pas qu'un objet sera trouvé.
Les positions au début et à la fin peuvent être hors du champ.
Pour un satellite, les coordonnées à l'instant retenu doivent respecter le champ.

## Certaines informations météo sont absentes

Le mode `--offline` désactive les connexions du programme.
Un fournisseur peut aussi manquer de données pour la date demandée.

1. Vérifie si la commande contient `--offline`.
2. Lis les avertissements météo du rapport.
3. Vérifie la date couverte par la prévision disponible.

Résultat attendu : tu distingues une donnée absente d'une mauvaise condition météo.
Une valeur absente ne signifie pas zéro.
Le [guide météo](METEO.md) explique les sources et les limites.

## Le satellite n'apparaît pas

Les éléments orbitaux peuvent être trop anciens. Un filtre de magnitude peut aussi exclure un satellite sans luminosité connue.

1. Lis les notes d'exclusion du rapport.
2. Vérifie la date des éléments orbitaux utilisés.
3. Pour conserver les magnitudes inconnues, utilise `--all-magnitudes`.

Résultat attendu : les exclusions restantes sont expliquées dans les notes.
Le [guide satellite](SATELLITES.md) décrit les actualisations et leurs limites.
Ne supprime pas un blocage fournisseur pour relancer des requêtes en boucle.

## Un avertissement ERFA apparaît

ERFA est une bibliothèque utilisée pour certains calculs astronomiques.
Le message `dubious year` demande une vérification de la conversion temporelle.
Il ne prouve pas, seul, que le résultat vide est incorrect.

1. Copie le message sans chemin personnel.
2. Note la version du logiciel et la date demandée.
3. Vérifie si le programme termine le rapport.
4. Consulte le [ticket ERFA nº 17](https://github.com/steveprudhomme/gnuastrolist/issues/17).

Résultat attendu : le signalement distingue l'avertissement d'un arrêt du programme.
Ne masque pas toutes les alertes pour faire disparaître ce message.

## Le rapport ou le support Seestar pose problème

Le [guide des exports](EXPORTS.md) décrit les refus de remplacement et les chemins protégés.
Le [guide Seestar](SEESTAR.md) explique les statuts d'acquisition.
Conserve les sorties sur l'ordinateur. Ne crée aucun rapport ni cache sur le support Seestar.

Si le problème reste présent, prépare une commande minimale sans données privées.
Utilise des données publiques ou synthétiques pour le signalement.
