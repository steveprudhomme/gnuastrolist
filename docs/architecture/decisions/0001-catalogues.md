# ADR 0001 — Catalogues du ciel profond et magnitudes absentes

[English version](0001-catalogues.en.md)

Une ADR consigne une décision d’architecture. La magnitude mesure la luminosité; V désigne la bande photométrique visuelle.
Une empreinte est un identifiant calculé du contenu d’un fichier.

Statut : implémenté localement, soumis à revue.

Extension NGC : le modèle commun et les conventions de magnitude absente sont
réutilisés pour 8 098 entrées OpenNGC exploitables. Les composants conservent leur
identifiant distinct; IC, les doublons déclarés et les entrées inexistantes sont
exclus. Le générateur NGC travaille uniquement depuis un fichier local dont
l'empreinte est contrôlée. Aucun enrichissement SIMBAD NGC n'est ajouté.

## Contexte

L'ajout Caldwell réutilise la sélection et les sorties Messier, mais plusieurs
nébuleuses et amas n'ont pas de magnitude V exploitable dans les sources retenues.

## Décision

Utiliser un modèle commun `DeepSkyObject`, en conservant `MessierObject` comme
alias compatible.
Charger les catalogues locaux séparément, avec leurs noms, désignations, coordonnées et provenance.
Une magnitude absente vaut `None`. Elle apparaît « non disponible » et passe après les valeurs connues au tri.
Elle est exclue d’un filtre numérique. Sans filtre, l’objet reste sélectionnable.

Conserver OpenNGC comme base Caldwell et consulter SIMBAD en lot pour les V
absentes. Écarter les qualités D/E du complément. Ne pas substituer une bande B,
une magnitude d'étoile centrale ou une estimation sans bande documentée.

## Conséquences

Les consommateurs du modèle doivent gérer l'absence de V. Les sorties TXT/PDF
partagent le formatage de cette absence. Les tests doivent démontrer sélection,
tri et export d'un objet sans V. L'enrichissement SIMBAD reste un outil explicite
de préparation des données; il n'ajoute aucune connexion au mode hors ligne.
