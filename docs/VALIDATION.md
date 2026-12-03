# Validation

[English version](VALIDATION.en.md)

Ce journal conserve les résultats historiques et les états intermédiaires.
Ils décrivent l'étape consignée, sans prouver une nouvelle exécution des mêmes contrôles aujourd'hui.
La CI désigne les contrôles automatiques d'intégration continue sur GitHub.
Une wheel est une archive d'installation Python. Une sdist est une archive des sources.
Les tables IERS décrivent l'orientation terrestre. ERFA fournit des routines de calcul astronomique.
Les tests synthétiques utilisent des exemples construits, pas des observations réelles.

## DOC-PUB — Publication DITA sans LaTeX, 3 décembre 2026

Plan enregistré avant code : `ba4f2ba`. Les 18 rubriques de chaque langue alimentent les quatre formats.
Les notices conservent les limites scientifiques, les droits et la licence des polices.
Les anciens chapitres LaTeX n'avaient pas de contenu éditorial indépendant à transférer.
Le moteur et les fichiers LaTeX du manuel sont retirés; l'ancien nom de commande reste un relais.
Les rapports astronomiques et leurs calculs restent inchangés. Aucun support Seestar réel n'est utilisé.

### Tests applicatifs et de publication

Python 3.11.9 et 3.13.6 : 909 tests réussis, 12 ignorés et 15 avertissements par environnement.
Couverture : 90,51 %; les planchers globaux et critiques passent.
Après les derniers styles HTML, les 45 tests ciblés passent dans chaque environnement, avec un ignoré.
Ruff, le typage des deux modules configurés, les liens et la recherche ciblée de secrets passent.

### Documents générés et lecteurs

Les 42 XML passent les grammaires officielles RELAX NG DITA 1.3 Base.
PDF2/FOP produit 82 pages françaises et 78 pages anglaises.
Les pages, accents, signets, liens internes et 26 illustrations distinctes par langue sont contrôlés.
Les liens locaux des 19 pages HTML de chaque langue sont vérifiés.
Les parcours essayés fonctionnent hors ligne, au clavier et sur 390 pixels de largeur.
GNU Info ouvre Top, une entrée de menu et un renvoi dans chaque langue.
Les quatre pages man s'ouvrent avec man-db sans avertissement.
Les résultats, fichiers et empreintes sont dans [le bilan versionné](publication/validation.json).

Les essais débutants, les audits complets d'accessibilité et la revue ISO formelle restent ouverts.
Les liens externes complémentaires ne sont pas suivis pendant l'essai HTML hors ligne.
Aucun push, PR, réglage GitHub ou validation scientifique externe n'est réalisé.


## DOC-R à DOC-V — Bilan local du 3 décembre 2026

Plans enregistrés avant réalisation : `03dee68`, `9229cdd`, `23dfec3`,
`17bf431`, `52e91dd`, `0d24203` et `61c32ac`.
Les 59 documents initiaux sont suivis dans l'inventaire de migration.
Le README progressif conserve son ancienne référence dans le guide utilisateur.
La règle de présentation graduée fait partie du mandat de documentation.

### Tests du logiciel et des générateurs

Python 3.11.9 et 3.13.6 : 886 tests réussis, 11 ignorés et 15 avertissements chacun.
La couverture est de 90,51 %; les planchers globaux et critiques passent.
Après la correction du sommaire, les 23 tests LaTeX ciblés passent dans les deux environnements.
Ruff, le typage progressif des deux modules configurés et la recherche ciblée de secrets passent.

### Contrôles documentaires

Paires bilingues, liens locaux, ancres et reconstructions vérifiés.
Les 38 XML passent la grammaire RELAX NG officielle DITA 1.3 Base.
Les quatre pages man reconstruites se rendent sans avertissement avec groff UTF-8.
Les PDF issus de XeLaTeX comptent 113 pages FR et 109 pages EN.
Toutes les pages ont un rendu contrôlé; aucun texte ne sort des pages.
Le dernier journal ne signale ni débordement ni caractère manquant.
Les preuves sont dans `docs/dita/validation.json` et `docs/latex/validation.json`.

Les essais avec des débutants, les audits complets d'accessibilité et la revue ISO formelle restent ouverts.
Les contrôles locaux ne prouvent ni publication GitHub ni validation scientifique externe.
Aucun accès au disque Seestar réel; aucun changement au calcul astronomique.


## DOC-M — Revue bilingue du lot catalogues et livraison, 3 décembre 2026

Ce lot révise onze documents français et ajoute leurs onze traductions anglaises complètes.
Il couvre CHANGELOG, astéroïdes, comètes, actualisations, cache, versionnage, livraison, reproductibilité, qualité, validation et guide des verrous.
Les historiques restent complets. Les titres de versions et leurs dates restent dans leur ordre initial.
Les commandes et identifiants gardent leur orthographe. Les explications anglaises ne promettent pas une interface anglaise.

Contrôle local ciblé : vingt-deux documents, liens de paire, 64 liens locaux et 21 blocs de code originaux vérifiés.
Les titres et les identifiants techniques ont aussi été comparés.
Le contrôle de politique, versions et fragments réussit. Ruff et le contrôle d'espacement des différences réussissent.
Le contrôle global du dépôt signale encore des liens vers les guides DITA et les nouveaux dossiers du manuel.
Ces fichiers relèvent d'autres lots documentaires. Ce relevé ne déclare pas le dépôt entier validé.

La revue vise des phrases courtes et sépare les actions de livraison.
Les listes techniques historiques conservent leurs détails; les formules et commandes restent exactes, même longues.
Cette vérification compare les textes. Elle ne réexécute pas les résultats astronomiques ou les tests applicatifs historiques.
Aucun essai débutant, audit d'accessibilité rendu, certification STE ou revue ISO formelle n'est revendiqué.
Ces vérifications restent à consigner séparément. Aucun code, verrou de dépendances ou support Seestar réel n'a été modifié par ce lot.

## Coordonnées satellitaires SATPOS — validation locale

Plan commité avant code : `4b1e6e9`.
Les tests géométriques synthétiques vérifient que l'azimut et la hauteur proviennent du même échantillon accepté.
Ils écartent le maximum hors champ azimutal.
Ils appliquent le filtre solaire et le plafond avant sélection. Les azimuts diffèrent entre les instants afin de détecter une
confusion avec la position initiale. Aucun nouveau modèle orbital n'est ajouté.

Cinq nouveaux cas testent les sorties publiques écran/TXT/PDF et le formatage.
Ils vérifient deux décimales, zéro distinct d'une absence et les coordonnées partiellement ou totalement absentes.
Ils vérifient aussi l'heure locale avec secondes et la sélection mixte avec un objet fixe.
Le TXT est identique à l'écran et le PDF contient les mêmes coordonnées.
Les vérifications géométriques et du plafond existantes sont enrichies.

Windows, Python 3.11.9 et 3.13.6 : **800 tests réussis, huit ignorés et
15 avertissements** chacun, couverture combinée **90,51 %**, planchers globaux
et critiques respectés. Ruff, typage progressif sur les deux modules configurés,
liens et recherche ciblée de secrets passent. Archives contrôlées et wheel
installée hors réseau. Le PDF synthétique et le schéma explicatif sont inspectés
visuellement : libellés et coordonnées lisibles, sans chevauchement.

Cette validation est locale, sans accès aux archives Seestar réelles. Aucun
nouveau jeu de données astronomiques, aucune validation observationnelle,
aucune préparation effective de livraison pour ce lot. Après ces contrôles
locaux, le propriétaire autorise la publication GitHub. Les cinq contrôles
distants seront vérifiés sur le commit de la PR avant d'annoncer leur réussite;
la publication ne constitue pas une fusion dans main.

## Versionnage SemVer — validation locale

Plan local enregistré avant code : `b508c05`. Les 46 tests nouveaux couvrent
les trois catégories, leur priorité, les ruptures, les versions et dates
invalides, les fragments, les commandes publiques et la cohérence des PR
simulées dans des dépôts Git synthétiques. Ils vérifient aussi les liens,
modifications concurrentes, erreurs et interruptions pendant le remplacement
et la restauration. Les sauvegardes restent présentes si la restauration échoue.

Windows, Python 3.11.9 et 3.13.6 : **795 tests réussis, huit ignorés,
15 avertissements** chacun; couverture combinée **90,49 %**. L'outil de
versionnage atteint **93,99 % des lignes et 87,04 % des branches**. Les
planchers globaux et ceux des chemins critiques passent dans les deux cas.
Ruff, typage progressif sur les deux modules configurés, liens locaux et
recherche ciblée de secrets passent. Wheel et archive source contrôlées;
wheel installée hors réseau dans l'environnement de contrôle, version et
catalogues vérifiés hors des sources. Le script extrait de l'archive source
valide la politique et prépare un aperçu sans installation de l'application.
Le schéma explicatif du tutoriel est inspecté visuellement.

Une première exécution générale sous accès restreint a rencontré des refus
Windows sur les dossiers temporaires. Les résultats ci-dessus viennent de
deux exécutions complètes avec l'accès local nécessaire et des fichiers de
couverture distincts. Aucun résultat en échec n'est présenté comme réussi.

Les tests n'utilisent que des copies synthétiques. Aucun accès au support
Seestar réel, aucune préparation effective de version dans le projet courant,
aucun tag ou publication. La version reste 0.11.0; l'aperçu propose 0.12.0.
Les contrôles CI ajoutés sont testés localement; leur exécution distante reste
à faire lors d'une future publication autorisée.

Publication puis intégration autorisées : la PR nº 15 passe ses cinq contrôles
Linux/Windows et distribution sur `e25c041`. Le propriétaire demande ensuite
la fusion dans main. Après validation des cinq contrôles de la PR nº 14 sur
`ae13c05`, celle-ci est fusionnée par `cc6c670`. La PR nº 15 est replacée
sur main et actualisée avec cette base; ses contrôles doivent être revérifiés
sur le nouveau commit avant fusion. Ce journal ne préjuge pas de leur résultat.

## Plafond de hauteur ALTMAX — validation locale

Plan local enregistré avant code : `3d84a0b`. La nouvelle option a été testée
avant implémentation, puis 33 régressions passent : bornes incluses, intervalles
extrêmes/ponctuels, types et valeurs invalides, précontrôle sans effets,
compatibilité de `--fov-v` et de l’ancien centre, service et écran/TXT/PDF.
Les géométries des nouveaux tests sont explicitement synthétiques.

Windows, environnements isolés Python 3.11.9 et 3.13.6 : **749 tests réussis,
huit ignorés, 15 avertissements** par environnement; couverture combinée
**90,38 %**, avec les planchers séparés lignes/branches respectés. Les deux
avertissements supplémentaires proviennent des lectures cométaires des nouveaux
cas synthétiques; aucune alerte n’est masquée. Ruff, typage progressif et liens
réussis. Wheel/sdist contrôlées, y compris le nouveau schéma et les régressions.
Le schéma du tutoriel et le PDF de la wheel ont été inspectés visuellement.
La wheel installée hors des sources affiche 20°–80° et produit TXT/PDF avec
objets. La note d'inclusion partielle figure dès la première page du PDF;
après cet ajustement de présentation, 38 tests ciblés passent sous chacune
des deux versions Python. Aucun fichier source du disque Seestar n'est utilisé.

La validation ci-dessus est locale. La publication GitHub est ensuite autorisée
par le propriétaire; les résultats Linux et GitHub doivent être vérifiés sur
le dernier commit de la PR avant tout compte rendu de validation distante.
Le plafond porte sur les échantillons retenus, pas toute la trajectoire ni la
durée d’une pose. Les dates de franchissement existantes concernent la borne
basse; elles ne donnent pas une fenêtre complète sous le plafond. Aucun
pilotage matériel ni validation mécanique du télescope n’est ajouté.


## Bilan ECC-D à ECC-I — avant le plafond ALTMAX

Windows isolé Python 3.11.9 et 3.13.6 : **716 tests réussis, huit ignorés,
13 avertissements** chacun; couverture combinée **90,34 %**, seuils séparés
respectés. Quatre audits sans avis connu, Ruff, typage progressif, liens,
archives/installations et six schémas contrôlés. PDF avec objets/statuts Seestar
synthétiques inspecté, simulation du cache sans création de verrou vérifiée.

Les cinq contrôles GitHub de `a3804fe` passent sur Windows/Linux 3.11/3.13
et la livraison. Plans publiés avant code : `a814a49`, puis `1f2745c` pour
Python 3.11 minimum. La PR nº 12 est replacée sur main après ECC-B nº 10 et ECC-C nº 11;
le cycle de fusion nº 10 → nº 11 → nº 12 est ensuite autorisé explicitement.
Les sections suivantes conservent le journal technique
et ses mesures intermédiaires; elles ne remplacent pas cet état courant.

## ECC-C — Paramètres et budgets avant traitement

Plan commité et publié avant les tests nouveaux et le code : `d9545c5`, avec
empreinte distante vérifiée. ECC-C part de la branche ECC-B encore ouverte
(PR nº 10), sans fusion implicite. Méthodes ECC : `python-testing`,
`python-patterns`, `security-review`, `verification-loop`; schéma inspecté
avec Chrome DevTools du plugin ECC dans un contexte isolé et refermé après usage.

Windows/Python 3.13.6 : **564 tests réussis, trois ignorés, 27 avertissements**,
dont **108 nouveaux tests réussis**. Les cas ignorés et avertissements IERS/ERFA
restent ceux documentés pour ECC-B; aucun avertissement n'a été masqué.
Les régressions initiales ont prouvé que altitude et magnitude NaN atteignaient
l'actualisation avant contrôle. Le correctif vérifie aussi les pas infimes ou extrêmes et les budgets exacts 2 000/20 000, y compris leur dépassement.
Il vérifie les fenêtres et changements d'heure, ainsi que les types et priorités de configuration.
Il vérifie aussi les API vides des objets fixes, petits corps, satellites et Lune.

Les tests interdisent l'appel aux actualisations, météo et calculs lorsqu'un
réglage est invalide. Ils vérifient la préservation du réglage IERS, des rapports
existants et des archives Seestar synthétiques, sans création de cache.
Ruff, liens/structure/versions, XML SVG et différences sans erreurs d'espacement
réussissent. Wheel/sdist construites sans téléchargement et contenu contrôlé;
wheel installée sans dépendances dans `.wheel-check`, environnement distinct
sans paquets système, avec `pip check` réussi.

Exécutée hors des sources, la version installée refuse cinq commandes invalides
avec demande d'actualisation forcée sans réseau réel, sans cache, sans changement
IERS et avec empreintes des fichiers témoins inchangées. Une commande valide
produit un TXT/PDF et les dix catalogues combinés fonctionnent hors ligne. Le
schéma du tutoriel et la page du PDF de démonstration sont rendus et inspectés.
Aucun disque USB réel n'a été lu ni modifié.

Les limites de ce précontrôle et la distinction avec la validité scientifique
des données sont dans [PARAMETRES.md](PARAMETRES.md). Couverture supplémentaire
et typage restent au lot ECC-E. Les contrôles distants de la PR du dernier
commit doivent être vérifiés avant toute fusion, après intégration d'ECC-B.

Le correctif `3eb2da9` est publié dans la
[PR nº 11](https://github.com/steveprudhomme/gnuastrolist/pull/11), basée sur la
branche ECC-B. Ses cinq contrôles ont réussi sous Windows/Linux en Python
3.10/3.13 et pour les distributions/essais installés hors des sources :
[exécution vérifiée](https://github.com/steveprudhomme/gnuastrolist/actions/runs/44139484042).
Ces résultats ne remplacent pas la vérification de la base et du dernier commit
lorsqu'ECC-B aura été intégré dans `main`.

## ECC-B — Réponses météo et rosée alignée

Plan commité et publié avant les nouveaux tests et le code : `af9a639`, avec
vérification de l'empreinte distante. Méthodes ECC utilisées : `python-testing`
(régressions initialement en échec), `python-patterns`, `security-review` et
`verification-loop`, adaptées aux contrôles disponibles dans le projet.

Windows/Python 3.13.6 : **456 tests réussis, trois ignorés, 27 avertissements**,
dont **71 nouveaux tests réussis**. Les trois cas ignorés restent ceux des liens
symboliques non autorisés localement et de la FIFO POSIX. Les avertissements
sont de type IERS/ERFA déjà documenté; un avertissement IERS supplémentaire vient
du nouveau test d'intégration météo qui exécute les calculs hors couverture.
Aucun avertissement astronomique n'a été masqué pour obtenir ces résultats.

Les régressions couvrent valeurs nulles, booléens, chaînes, nombres non finis, domaines et unités.
Elles couvrent les séries incohérentes, dates, chronologies, doublons et décalages UTC.
Elles couvrent aussi les heures civiles ambiguës ou inexistantes et les seuils de taille.
Elles vérifient JSON invalide ou à clés dupliquées, pannes de transport et propagation des erreurs inattendues.
La rosée est vérifiée avec valeurs manquantes décalées et absence de trio complet.
Les tests de rendu vérifient une vraie désignation Messier dans la liste produite
malgré une panne météo simulée, ainsi que les valeurs et avertissements partagés
par terminal, TXT et PDF. Les réponses sont toutes synthétiques et le réseau
réel reste bloqué par les fixtures globales.

Ruff, liens/structure/versions, XML du schéma et différences sans erreurs
d'espacement réussis. Wheel/sdist construites sans téléchargement, puis contenu
vérifié avec le contrôleur du projet dirigé en mémoire vers `local/ecc-b-dist/`.
La wheel a été installée sans dépendances ni réseau dans `.wheel-check`,
environnement distinct sans paquets système; `pip check` réussit.

L'installation exécutée hors des sources a produit les rapports partiels et
indisponibles avec transport HTTP simulé et connexions socket réelles interdites.
Les deux pages du PDF partiel, la page du PDF indisponible et le schéma SVG ont
été rendus et inspectés visuellement. Le mode hors ligne et les dix catalogues
combinés ont aussi été exercés. La lecture PDF utilise les outils de développement
déjà présents, sans ajout de dépendance à l'application installée.

Aucun fournisseur météo réel ni disque USB n'a été interrogé pendant ces tests.
Les limites d'acceptation et périodes de repli sont dans [METEO.md](METEO.md).
Ces contrôles ne prouvent ni disponibilité actuelle des services, ni précision
météorologique sur le terrain. Couverture et typage supplémentaires restent au
lot ECC-E.

Le correctif `3a17ac2` est publié dans la
[PR nº 10](https://github.com/steveprudhomme/gnuastrolist/pull/10). Ses cinq contrôles
distants ont réussi : Windows/Linux en Python 3.10/3.13, distributions et essais
installés hors des sources. Voir l'[exécution vérifiée](https://github.com/steveprudhomme/gnuastrolist/actions/runs/44062418859).
Avant toute fusion, vérifier les contrôles du dernier commit de la PR; le succès
d'un commit précédent ne remplace pas cette vérification.

## ECC-A — Entrées protégées et exports atomiques

Le plan détaillé a été commité et publié avant les nouveaux tests et le code :
`8276bb4`, empreinte distante vérifiée. Les méthodes ECC `python-testing`,
`python-patterns`, `security-review` et `verification-loop` ont guidé les
régressions, les contrôles partagés des fichiers et la revue finale locale.

Windows/Python 3.13.6 : **385 tests réussis, trois ignorés, 26 avertissements**.
Les 35 nouveaux tests réussis couvrent les sept entrées × deux sorties et les chemins équivalents.
Ils couvrent liens physiques et jonctions simulées, refus avant effets et protection Seestar malgré `--overwrite`.
Ils vérifient aussi remplacement explicite, pannes d'écriture TXT/PDF et de publication, et créations concurrentes avant ou pendant publication.
Les trois cas ignorés sont les deux créations de liens symboliques non
autorisées localement et le test de FIFO réservé à POSIX. Les avertissements
IERS/ERFA sont ceux des modèles/dates déjà documentés, sans nouveau masquage.

Ruff, contrôle du dépôt, différences sans erreurs d'espacement et XML du schéma
réussis. Wheel et sdist construites sans téléchargement, puis vérifiées avec le
contrôleur existant dirigé en mémoire vers `local/ecc-a-dist/`. La wheel a été
réinstallée sans dépendances ni réseau dans `.wheel-check`, environnement distinct
sans paquets système; `pip check` y réussit. Cette opération ne corrige pas
l'environnement de développement principal, objet du futur lot ECC-D.

Exécutée hors des sources, cette installation produit un TXT/PDF de trois objets,
refuse leur remplacement implicite, accepte `--overwrite`, protège le fichier de
configuration et exécute les dix sélections ensemble hors ligne. L'empreinte de
l'acquisition Seestar synthétique reste identique. Le schéma du tutoriel et les
deux pages du PDF de démonstration ont été rendus et inspectés visuellement.
Aucun disque USB réel n'a été parcouru ni modifié.

L'atomicité est par fichier, pas pour la paire TXT/PDF. Les limites de panne
matérielle, d'arrêt brutal et de changement malveillant de chemin sont explicites
dans [EXPORTS.md](EXPORTS.md). Couverture et typage statique supplémentaires
restent au lot ECC-E; leur réussite n'est pas revendiquée ici. Le correctif
`f37c3c0` et ses documents sont publiés dans la
[PR nº 9](https://github.com/steveprudhomme/gnuastrolist/pull/9). Pour le commit
`97b7671`, les cinq contrôles distants ont réussi : Windows/Linux en Python
3.10 et 3.13, puis distributions et essais installés hors des sources. Voir
l'[exécution vérifiée](https://github.com/steveprudhomme/gnuastrolist/actions/runs/44057483487).
Avant toute fusion, vérifier également les contrôles du dernier commit de la PR;
la réussite d'un commit précédent ne remplace pas cette vérification.

## Publication GitHub — compatibilité des époques GP

La première CI de la PR nº 7 a détecté trois échecs sous Python 3.10 pour les
fractions de neuf chiffres, alors que Python 3.13 et les paquets réussissaient.
Le calendrier est désormais validé sans la fraction dans une copie temporaire;
la chaîne originale complète reste transmise à Astropy. Les tests couvrent
également les fractions de 1, 3, 5 et 6 chiffres. Aucune valeur orbitale de la
source n'est modifiée. Le plan du correctif a été commité avant le code.

Après le correctif `9cc0d57`, **350 tests locaux réussissent, un est ignoré**,
avec 26 avertissements IERS/ERFA documentés. Les cinq contrôles de la
[PR nº 7](https://github.com/steveprudhomme/gnuastrolist/pull/7) ont réussi :
tests Windows/Linux en Python 3.10 et 3.13, puis construction et vérification
des distributions. Voir l'[exécution GitHub](https://github.com/steveprudhomme/gnuastrolist/actions/runs/44045350000).
Cette publication et sa fusion dans main ont été explicitement demandées par
le propriétaire; la consigne de travail local reste le défaut des autres lots.

## Satellites artificiels, SATCAT et registre ONU

Validation Windows/Python 3.13.6 : **338 tests réussis, un ignoré**, avec
26 avertissements IERS/ERFA déjà liés aux dates des autres catalogues.
Les 38 tests des actualisations satellitaires passent également avec des
réponses CSV reconstruites depuis les seules valeurs versionnées : aucun
dossier `local/` privé n'est nécessaire à leur exécution dans la CI.

Les cas Vallado livrés avec SGP4 vérifient les vecteurs TEME et la propagation.
Les tests contrôlent le rayon topocentrique, les formats GP/OMM, les conventions
de temps et repère, les numéros NORAD étendus, les erreurs SGP4 et les critères
champ/éclairage/hauteur solaire appliqués au même instant. Ils ne représentent
pas une validation observationnelle de chaque objet réel.

La sélection embarquée est contrôlée : 737 GP, 1 873 SATCAT, jointures
NORAD/COSPAR cohérentes, types PAY/R/B/DEB préservés. Les époques trop éloignées,
rentrées et types non choisis sont exclus explicitement. Les tests UNOOSA sont
synthétiques et couvrent sources, dates, contradictions, pièces distinctes et
statut inconnu. Les rapports terminal/TXT/PDF sont vérifiés avec un inventaire
Seestar synthétique, sans modification des fichiers sources.

L'actualisation partagée est testée pour compression HTTP, limites de taille,
délais GP/SATCAT, blocages 3xx/4xx, pause après panne, cache corrompu, repli,
publication atomique et protections avant écriture. Une protection globale
dans `tests/conftest.py` bloque les connexions réelles au niveau socket : elle
couvre aussi les clients HTTP qui ne passent pas par `urlopen`.

Ruff, liens et structure réussis. Wheel et sdist contiennent moteur, données,
notices, tests et illustration. La dépendance SGP4 2.25 a été installée depuis
une wheel locale dans l'environnement isolé, sans modification des dépendances
existantes. La version installée a exécuté, hors du dépôt, le rapport satellitaire
TXT/PDF et les dix sélections avec `--offline --update-catalogs force`.
Le contrôle des dépendances est réussi; aucun cache n'est créé hors ligne.
Les deux pages du PDF d'exemple et le schéma SVG ont été rendus et inspectés.

Les réponses publiques CelesTrak ont été récupérées dans `local/` et leurs
empreintes sont documentées. Aucun extrait réel UNOOSA n'a été téléchargé ni
redistribué : l'index a refusé l'accès automatisé. Aucun accès au disque Seestar
réel ni publication GitHub n'a été nécessaire.

## Comètes MPC/CBAT et actualisations au démarrage

Sur Windows, Python 3.13.6 / Astropy 7.2 / ReportLab 4.4 : **202 tests réussis,
un ignoré**, 26 avertissements (tables IERS prédictives et conversions de dates
historiques volontairement présentes dans les éléments cométaires). Le test
ignoré exige la création de liens symboliques Windows. Les 55 tests des mises
à jour et options de démarrage passent aussi après la revue du signalement
des générations corrompues.

Les coniques sont vérifiées par équation de Barker, hyperbole analytique,
équivalence avec le moteur elliptique et continuité autour de e=1. Quatre
positions JPL Horizons indépendantes pour 67P et C/2023 A3 sont figées avec
paramètres et empreintes : écarts inférieurs à 10″. La photométrie MPC/JPL
n'est pas forcée à concorder lorsque les paramètres sources diffèrent.

Les tests CBAT sont synthétiques et contrôlent date/fuseau, attribution,
bande, observations futures, doublons, fragments et séparation de la prévision.
Aucune mesure CBAT réelle n'a été récupérée : les pages publiques ont échoué
en TLS/passerelle. Le fichier MPC public a été récupéré localement et son
empreinte est documentée dans COMET_SOURCE.md.

Le registre de mise à jour couvre les huit catalogues évolutifs avec un réseau simulé.
Les cas vérifient les modes never/if-stale/force, âges par catalogue/fournisseur, configuration et priorité des options.
Ils vérifient délais invalides, pannes, tailles limites, générations tronquées ou corrompues et intégrité.
Ils vérifient aussi publication atomique, repli, dates de provenance et isolation des caches mémoire. Les générateurs réels sont exercés
sur sources synthétiques; les protections Seestar refusent le cache avant écriture.
`--offline --update-catalogs force` est testé sur les huit catalogues sans connexion.

Un essai supplémentaire reconstruit le cache cométaire avec la copie MPC déjà
récupérée, sans réseau, puis produit un rapport de trois comètes et le relit hors
ligne. Les deux pages PDF et les deux schémas SVG du tutoriel sont rendus et
vérifiés visuellement. Ruff, liens/versions et contenu wheel/sdist réussis.
Les essais ne prouvent pas la disponibilité future de chaque service réseau.
Le disque Seestar réel et GitHub n'ont reçu aucune modification de ce lot.

La wheel finale a été installée dans un environnement distinct, avec Astropy 8 et ReportLab 4.5.
Elle a été exécutée hors du dossier source.
L'essai sélectionne huit catalogues avec mise à jour forcée, mais le mode hors ligne reste prioritaire.
Il produit ensuite un rapport de trois comètes avec exports TXT/PDF. Aucun cache n'a été créé en mode hors ligne;
l'extraction du PDF confirme la magnitude totale et l'état des actualisations.

## Lot astéroïdes

Validation locale Windows/Python 3.13.6 : **125 tests réussis, un ignoré**.
Les 15 avertissements comprennent les tables IERS prédictives hors couverture
et une date volontairement ancienne du test de borne. Le test ignoré concerne
la création d'un lien symbolique Windows, indisponible dans cet environnement.

Les nouveaux tests vérifient les 1 000 orbites, les schémas et éléments refusés,
les doublons, une orbite circulaire synthétique et une forte excentricité,
la magnitude H-G, H absent, G supposé, l'expiration et les filtres simultanés.
Ils couvrent la sélection mixte, les imports locaux immuables, la génération
déterministe, les rapports terminal/TXT/PDF et l'identité Seestar sur copie
synthétique. Aucun disque Seestar réel n'est consulté.

Six positions indépendantes JPL Horizons (Ceres, Vesta, Eros) sont figées avec
paramètres et empreintes. L'écart angulaire maximal est de 13,12″ sous Astropy 7.2;
l'écart de magnitude reste inférieur à 0,001. Voir [le protocole](ASTEROIDS.md).
Ces cas ne garantissent pas la précision de toutes les orbites.

Ruff et contrôle des liens/versions réussis. Construction locale sans
téléchargement avec `python -m build --no-isolation`; contrôle du contenu wheel/sdist,
y compris orbites, notice, fixture et illustration. Les deux pages du PDF
d'exemple et l'illustration SVG ont été rendues et vérifiées visuellement.
La CI locale est enrichie d'un essai du catalogue installé; son exécution
distante et toute publication restent différées.

La wheel installée dans un environnement distinct a aussi exécuté, hors du
dossier source, une sélection astéroïdes/Messier et ses exports TXT/PDF avec
Astropy 8 et ReportLab 4.5. Les sources du projet n'interviennent pas dans cet essai.

## Lot Bayer et Flamsteed

Validation locale : **102 tests réussis, un ignoré**, treize avertissements IERS.
Les tests contrôlent les 1 537 fiches Bayer et 2 737 Flamsteed, l'union de 3 321
clés HYG, les noms/coordonnées de référence, les composants partagés et les filtres.
Le générateur est testé sur des données synthétiques pour la reproductibilité,
les valeurs absentes, les noms ambigus et les empreintes incorrectes.

Les rapports terminal/TXT/PDF sont testés dans les trois modes Bayer seul,
Flamsteed seul et combinés, avec une archive Seestar synthétique. La reconnaissance
accepte les variantes explicites des lettres et préserve leurs indices. Une
désignation partagée ne devient pas une acquisition certaine de tous les composants.
Les 24 lettres grecques et les chiffres en exposant sont exigés dans les deux
polices PDF; l'extraction doit conserver `α Lyr`.

Ruff, structure et contenu des distributions réussis. La wheel installée hors
du dossier source a produit un rapport Bayer/Flamsteed et son PDF avec les polices
embarquées, sans dépendance à Matplotlib. Le disque Seestar réel n'a pas été
consulté pendant ce lot; les tests de lecture seule précédents restent inclus.
La source HYG a été téléchargée dans `local/`, puis les générateurs et contrôles
ont utilisé les copies locales. Aucune publication ou CI distante du lot.

## Finalisation de la PR nº 6

La première CI a réussi sur Linux et pour les distributions. Les tests Windows
Seestar ont révélé que les fichiers temporaires pytest étaient sur C: tandis
que le logiciel était sur D:. La protection du volume source a correctement
refusé les exports sur C:, ce qui ne correspondait pas au scénario synthétique
prévu par ces tests. La CI utilise désormais `--basetemp=.pytest_cache/ci-tmp`
sur le volume du logiciel. La protection applicative reste inchangée.

Un test Windows supplémentaire vérifie explicitement que les exports sur un
volume source distinct restent refusés, tandis qu'une copie locale permet un
rapport hors de son propre dossier. Le tutoriel commence par un guide illustré
accessible dès 10 ans, distinct du journal technique. Une nouvelle CI est requise
sur le commit contenant ces corrections avant la fusion autorisée.
Les contrôles locaux de cette finalisation ont réussi : 90 tests réussis,
un test de lien symbolique ignoré faute de permission Windows, dix avertissements
IERS; Ruff et contrôle de structure réussis.

Sur une copie GitHub neuve, le parent `.pytest_cache` n'existe pas encore.
La préparation de la CI le crée explicitement avant d'utiliser `--basetemp`;
pytest crée ensuite son dossier de tests. Cette étape ne touche que la copie
de travail, jamais les archives Seestar. Le test local précédent utilisait un
cache existant; un nouvel essai local part d'un parent dédié nouvellement créé.
Le chemin plus long de cet essai a également révélé un retour à la ligne dans
le texte extrait du PDF. Le test normalise les espaces avant de chercher les
libellés; la comparaison exacte entre sortie terminal et TXT reste inchangée.

## Lot Seestar S50 en lecture seule

Résultats locaux : **89 tests réussis, un test ignoré**, dix avertissements IERS.
Le test ignoré nécessite la création d'un lien symbolique, non autorisée dans
l'environnement Windows courant. Un test indépendant simule les attributs de
jonction Windows et vérifie qu'aucune descente n'est effectuée.

Les tests Seestar utilisent des acquisitions synthétiques : empilement, brutes,
fichiers vides, vignettes, motifs non reconnus, alias et composants distincts.
Ils vérifient les erreurs de lecture, les statuts incomplets, les sorties
terminal/TXT/PDF et les archives sources inchangées. Un test interdit toute
ouverture de fichier et les opérations d'écriture du scanner; les protections
d'export couvrent chemins relatifs, liens physiques et création temporaire PDF.

Ruff et contrôles de structure/distributions réussis. La wheel installée hors
du dossier source a exécuté l'option sur une archive synthétique locale, sans
téléchargement. Le contrôle exige `seestar.py` dans les paquets et l'illustration
dans l'archive source. La CI distante du lot n'a pas été exécutée.

Un essai manuel autorisé a consulté le véritable dossier MyWorks sans ouvrir
les images ni écrire sur son volume; les rapports personnels TXT/PDF restent
dans `local/`, ignoré par Git. Les statuts du PDF ont aussi été vérifiés par
extraction de texte. Ces vérifications ne constituent pas un audit matériel
du disque ni une validation scientifique des images.

## Lot sélection multiple

Résultats locaux : **75 tests réussis**, huit avertissements IERS, Ruff et
contrôles de structure/distributions réussis. Les tests couvrent les noms et
options répétés, l'alias `messier_objects`, l'ordre indépendant de priorité,
M31/NGC224, C1/NGC188, les composants distincts et les désignations absentes.
Ils vérifient aussi la priorité avant filtre, la limite GCVS par défaut, les
limites explicites, `--all-magnitudes` et les sorties terminal/TXT/PDF mixtes.

La wheel et l'archive source incluent `selection.py`; le schéma multicatalogue
est exigé dans l'archive source. Une installation de la wheel sans téléchargement
a exécuté la commande Messier/Caldwell/NGC hors du dossier source. Le résultat
de cette commande de contrôle (UTC, latitude 45°, seuil V=5) est de 10 entrées.
La CI distante de ce lot n'a pas été exécutée; aucun push n'est effectué.

## Lot NGC

Le générateur local exige l'empreinte de la copie OpenNGC documentée. Les tests
vérifient 8 098 identifiants uniques, 4 592 magnitudes absentes, NGC224 et
NGC1976, les composants NGC61A/B, le filtre de magnitude, l'ordre numérique,
les exclusions, la reproductibilité et le rejet des doublons et sources altérées.
Les tests d'intégration vérifient les rapports TXT/PDF non vides et vides hors ligne.
Le contrôle des distributions exige le catalogue, sa notice et le schéma NGC
dans l'archive source. Les résultats CI du précédent lot Caldwell ne valent pas
validation distante du nouveau lot NGC.

Résultats locaux NGC : 65 tests réussis, cinq avertissements IERS, Ruff et
contrôles des liens/structure/distributions réussis. Construction sans isolation
ni téléchargement avec les outils présents. La wheel installée hors des sources
charge 8 098 entrées et exécute la commande NGC hors ligne. Le tutoriel consigne
un essai complet sans filtre V (1 975 entrées sélectionnées pour l'exemple de
Laval). Aucun nouveau résultat CI distant n'est revendiqué pour ce lot.

## Correctif de la première CI

Python 3.10 sur Windows et Linux a révélé une dépendance du test de tri Caldwell
à la configuration IERS laissée par d'autres tests. Le test fixe maintenant ses
paramètres dans des contextes temporaires qui les restaurent en sortie. Les
avertissements de précision restent visibles. Les résultats CI précédents ne
doivent pas être présentés comme tous réussis; une nouvelle exécution est requise.
Le test isolé, les 61 tests locaux, Ruff et le contrôle de structure ont réussi
après le correctif sous Windows/Python 3.13.6.

Exécuter depuis un environnement installé avec `pip install -e ".[dev]"` :

```text
python -m pytest
python -m ruff check .
python scripts/check_repository.py
python -m build
python scripts/check_distribution.py
```

Les tests couvrent les catalogues, filtres, limites du champ, heures civiles,
conventions lunaires, agrégations météo simulées, interface et exports TXT/PDF.
Les tests Caldwell vérifient la liste C1–C109, des identifications de référence,
les magnitudes absentes, le tri, la provenance et les sorties réelles.

Les tests ordinaires utilisent les catalogues publics et des cas synthétiques,
sans requête météo ni mise à jour IERS. Les avertissements IERS sur les dates
hors couverture des tables embarquées sont distincts des échecs de tests : ils
signalent une précision astronomique dégradée possible.

La CI définie dans `.github/workflows/quality.yml` vérifie Windows et Linux,
Python 3.10 et 3.13, et construit les archives sur Linux. Son résultat distant
ne peut être confirmé avant exécution sur GitHub. La vérification d'une archive
confirme son contenu et son installation; elle ne remplace pas une comparaison
astrométrique et photométrique avec des références indépendantes.

## Vérification locale du lot Caldwell

Sur Windows, Python 3.13.6 : **61 tests réussis**, Ruff et contrôle de structure
réussis. L'environnement de tests utilise Astropy 7.2.0 et ReportLab 4.4.7.
Quatre avertissements IERS sont émis sur les cas hors couverture prédictive.
Les sources OpenNGC épinglées reconstruisent exactement le gzip distribué.
La wheel et la sdist incluent les trois catalogues, la notice Caldwell et la GPL,
sans les anciens rapports d'exemple présents à la racine du dépôt.

Un environnement neuf a installé la wheel avec Astropy 8.0.2 et ReportLab 4.5.1;
la commande Caldwell hors ligne a fonctionné hors du répertoire des sources.
Le cas d'exemple de Laval trouve 35 objets, dont les trois premières lignes
sont C28, C13 et C16. La sortie Windows redirigée est également testée en UTF-8.

Les résultats Linux et Python 3.10 attendent l'exécution de la CI GitHub.
Le verrouillage des dépendances, le SBOM et l'audit des anciens avis de licence
restent des tâches de livraison explicites dans ROADMAP.md.

## Finalisation exclusivement locale

Après le commit de planification `f737e4d`, les 61 tests et les contrôles Ruff,
structure et distributions ont de nouveau réussi. La construction utilise
`--no-isolation` avec setuptools 84.2.1 récupéré dans le cache local, sans
téléchargement. Le contrôle de l'archive source exige aussi les deux images SVG
du tutoriel. Les opérations GitHub sont différées selon la consigne utilisateur.

La revue locale a confirmé la séparation du plan (`f737e4d`), de la fonctionnalité
(`8015cc8`) et du cadre/documentation (`f308106`), puis un arbre de travail propre.
Les 31 magnitudes V absentes, les avertissements IERS et la CI distante non
exécutée restent des limites explicites. L'archive météo n'est pas implémentée.


## ECC-D — Environnements isolés et livraison

Le plan `a814a49` a été publié avant le code. Windows Python 3.13.6 :
566 tests réussis, trois ignorés, 12 avertissements ERFA. Sous Python 3.10.16,
la suite initiale de 564 tests passe (trois ignorés, 87 avertissements IERS/ERFA);
les deux nouveaux contrats de livraison passent également.
Ruff, structure, verrous avec empreintes et contrôle des dépendances passent.
La wheel et la sdist contiennent les données, notices et quatre verrous.
La wheel installée dans un environnement distinct exécute les dix sélections
ensemble et produit TXT/PDF hors des sources. L'inventaire local enregistre
12 composants d'exécution et les empreintes des deux archives.
Voir [la procédure reproductible](LIVRAISON_REPRODUCTIBLE.md).
Ces essais Windows ne remplacent pas les contrôles Linux distants.


## ECC-G — Service et contexte

Après intégration sur ECC-D/E : 600 tests réussis, trois ignorés et
12 avertissements ERFA sous Python 3.13.6. Les tests vérifient restauration
IERS après succès/erreur, imbrication, appels successifs, service injectable et
cohérence du rapport. Ruff et liens passent; schéma ECC-G inspecté.
La copie du lot a également exécuté ses 597 tests de base sous Python 3.10.16.


## ECC-H — Comparaison indépendante des transformations

La copie dédiée a obtenu 604 tests réussis et trois ignorés sous Python 3.10
et 3.13. Les 40 nouveaux cas vérifient les références, leur intégrité et la
sortie publique près de l'horizon. Les calculs Skyfield ne remplacent pas des
observations; le propagateur SGP4 reste commun. Les conditions et budgets
mesurés sont dans [PERFORMANCES.md](PERFORMANCES.md), la provenance dans
[SCIENCE_SATELLITE_REFERENCES.md](SCIENCE_SATELLITE_REFERENCES.md).


## ECC-I — Documentation, confidentialité et métadonnées

Après ECC-D/E/G/H/I : 643 tests réussis, trois ignorés, 12 avertissements ERFA
sous Python 3.13.6; couverture combinée 90,45 %, seuils séparés vérifiés.
Les avis SPDX couvrent les 19 fichiers originaux sans avis; auteur vérifié dans
Git. La requête météo simulée annonce la version réelle. Le détecteur ciblé ne
trouve aucun format de secret reconnu dans 558 blobs textuels historiques;
ce résultat ne certifie pas l'absence de secrets ou de données personnelles.
Les anciens rapports restent sur le poste et dans l'historique, sans contenu
republié dans les documents. Les réglages GitHub ont été lus, jamais modifiés.
Ruff, liens et schéma ECC-I vérifiés. L'audit Python 3.10 reste distinct et en échec.


## ECC-F — Intégration et protection des caches

Après tous les modules intégrés : **691 tests réussis, cinq ignorés** sous
Python 3.13.6 (12 avertissements) et 3.10.16 (87 avertissements).
Couverture combinée 90,32 % sous 3.13, seuils lignes/branches distincts atteints.
Les 48 nouveaux tests passent, deux ignorés selon les capacités de liens/fork.
La revue indépendante a conduit à trois régressions corrigées : réponse GP
manquante, inventaire concurrent et validation avant création du verrou.
Ruff, typage de deux modules, liens, wheel/sdist et six schémas sont contrôlés.
La rétention ne vise que les générations reconnues d'un cache local explicite;
aucune archive Seestar réelle n'a été parcourue. Voir [CACHE.md](CACHE.md).


## Bilan intermédiaire avant Python 3.11 — PR nº 12

Après les corrections de revue : **714 tests réussis, huit ignorés** dans les
copies Windows isolées Python 3.13.6 et 3.10.16. Les avertissements restent
visibles : 13/88 selon Astropy et les tables. Couverture combinée 90,33 %, avec
planchers séparés lignes/branches vérifiés, Ruff, typage progressif et liens OK.
Les nouveaux cas de protection des outils scientifiques passent aussi; les
38 positions régénérées sont inchangées. Six schémas et les pages d'un PDF avec
objets/statuts Seestar synthétiques ont été inspectés.
Les dix sélections, TXT/PDF et `gnu-astrolist-cache --help` fonctionnent depuis
la wheel installée; les archives incluent les notices des références et guides.
Le manifeste utilise également la publication atomique locale protégée.

La première CI du brouillon a réussi les quatre jobs de tests Windows/Linux
3.10/3.13. Le job distribution échoue à l'audit Python 3.10 (59 avis sur deux
paquets), avant la construction; ce n'est pas un défaut d'archive démontré.
Les audits 3.13 Windows/Linux ne trouvent aucun avis connu. Aucun avis ignoré.
La PR reste en brouillon, dépendant d'ECC-C puis ECC-B; aucune fusion effectuée.
La décision de passer à Python 3.11 minimum est requise pour terminer ECC-E.
Les résultats de cette première CI ne prouvent pas ceux d'un commit ultérieur.


## ECC-E.6 — Version minimale approuvée et audit corrigé

Plan ajusté publié avant code : `1f2745c`. Support Python **3.11 minimum**,
matrice Windows/Linux 3.11/3.13. Environnements isolés Python 3.11.9 et 3.13.6 :
714 tests réussis, huit ignorés et 13 avertissements chacun. Couverture combinée
90,33 % et seuils séparés vérifiés. Python 3.11 emploie Astropy 8.0.2 et
NumPy 2.4.6; Python 3.13 emploie NumPy 2.5.5. Pillow 13.0.0/filelock 4.2.11.
Les quatre verrous complets passent pip-audit sans avis connu au 17 novembre
2026. Les verrous 3.10 sont retirés; aucun avis n'est ignoré. Le dernier passage
GitHub confirme ensuite les cinq contrôles au commit `a3804fe` (voir état courant).


## Cycle de fusion autorisé — 17 novembre 2026

La PR nº 10 est fusionnée après ses cinq contrôles verts; la CI main réussit
au commit `7f3b4d0`. La PR nº 11 est replacée sur main, actualisée localement
sans changement de fichiers, puis vérifiée par cinq nouveaux contrôles verts
sur `332276c` avant fusion `b75f5d7`.
La PR nº 12 reprend ce main dans une copie locale; les seules modifications
supplémentaires sont documentaires. Les cinq contrôles de sa nouvelle tête
sont exigés avant fusion, puis les contrôles de main sont vérifiés. Les bilans
antérieurs sans fusion restent des relevés historiques, pas l'état du cycle actuel.
