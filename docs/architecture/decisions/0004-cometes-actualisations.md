# 0004 — Comètes mobiles et générations de catalogues au démarrage

[English version](0004-cometes-actualisations.en.md)

L’excentricité indique combien une orbite diffère d’un cercle. V désigne la bande photométrique visuelle.
Une époque est l’instant de référence des données orbitales.
Un cache conserve des copies locales réutilisables. Une génération rassemble un ensemble cohérent de ces copies.
La publication atomique active cet ensemble en un seul remplacement.
Une wheel est un format de paquet Python installable.

Statut : accepté localement, 2026-11-17.

Les comètes ont des orbites ouvertes ou très excentriques. Leur luminosité
totale ne doit pas être étiquetée V. Le MPC fournit un fichier orbital public;
les mesures CBAT/ICQ sont des observations datées, pas un second modèle orbital.

Le moteur partage sa géométrie avec les astéroïdes et conserve un solveur
cométaire universel pour ellipse, parabole et hyperbole. La validité exige
une époque connue proche de la plage; les exclusions sont annoncées. Les
observations CBAT autorisées sont importées dans un CSV local documenté et
restent séparées, sans téléchargement d'abonnement ni faux format officiel.

Les mises à jour sont explicites au démarrage, pour tous les catalogues évolutifs.
Le mode jamais est le défaut; `--offline` interdit toute connexion. Les sources
partagées sont réutilisées dans une commande, avec délais réglables par catalogue
ou fournisseur. Les générateurs doivent fonctionner dans une installation wheel,
d'où leur déplacement dans `data_builders/` avec conservation des scripts compatibles.

Une génération de cache contient données reconstruites, réponses sources et
métadonnées d'intégrité/provenance. Elle est validée avant publication atomique.
Les anciens caches restent disponibles, les ressources embarquées intactes.
Un échec réseau est explicite et ne détruit pas une copie valide. Les caches
mémoire sont isolés entre commandes pour éviter une réutilisation silencieuse
d'une autre génération. Les protections Seestar précèdent toute écriture.

Conséquences : aucune actualisation lorsque le logiciel est fermé. L’historique local demande une gestion manuelle.
Les versions de schéma sont contrôlées. Les évolutions importantes demandent un examen avant intégration. L'âge de récupération ne prouve ni l'âge des
mesures ni la précision d'une orbite. CBAT reste local faute d'interface validée.

Voir [les comètes](../../COMETS.md) et [les réglages](../../CATALOG_UPDATES.md).
