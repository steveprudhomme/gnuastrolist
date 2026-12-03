# Charte de rédaction de GNU Astrolist

[English version](README.en.md)

## Règles requises et état actuel

Cette charte définit les règles de rédaction désormais requises dans le projet.
Elle couvre les textes destinés aux utilisateurs et aux contributeurs.
Elle ne prouve pas que les contenus existants respectent déjà toutes les règles.
Le corpus initial est révisé et traduit; l'[inventaire](migration.json) décrit les contrôles réalisés et ceux encore ouverts.
Le logiciel présente actuellement une interface en français.
Cette charte ne signifie pas qu'une interface anglaise est déjà livrée.

## Textes concernés

Appliquer la charte aux README, au manuel, aux tutoriels et aux guides techniques.
Inclure les notes de version, les formulaires GitHub et les textes de dépannage.
Inclure l'aide des commandes, les messages d'erreur et les rapports écran, TXT et PDF.
Les licences originales, citations normatives et identifiants conservent leur texte exact.
Ajouter une explication simple séparée lorsque leur lecture demande des connaissances particulières.

## Lecteurs et vocabulaire

Viser une compréhension dès le début du secondaire pour la documentation générale.
Maintenir le parcours spécial du tutoriel compréhensible dès 10 ans.
Définir chaque terme technique lors de son premier emploi dans le parcours concerné.
Employer le même mot pour désigner la même notion ou la même commande.
Reprendre exactement les libellés que le lecteur voit dans l'interface.
Ne pas traduire les noms de commandes, les options réelles ou les identifiants Python.
Par exemple, conserver `--max-altitude` dans les deux langues.

## Phrases et étapes

Privilégier les verbes concrets et la voix active.
Placer la condition avant l'action qu'elle détermine.
Viser au maximum 20 mots par phrase de procédure et 25 par phrase explicative.
Ces seuils sont des cibles du projet, pas une certification de lisibilité.
Expliquer les exceptions nécessaires pendant la revue.
Numéroter les étapes et donner une seule action par étape.
Annoncer les prérequis, puis indiquer un résultat que le lecteur peut vérifier.
Séparer les explications longues du déroulement de la procédure.

## Français et anglais dans la même modification

Créer ou réviser les versions française et anglaise dans la même modification.
Maintenir les mêmes exemples, unités, avertissements et résultats attendus.
Vérifier les deux parcours avec le même cas d'essai.
Traduire les explications sans changer le comportement décrit.
Présenter les messages français actuels tels qu'ils apparaissent dans le logiciel.
Dans le guide anglais, expliquer ces messages en anglais sans inventer une interface traduite.
Signaler les pages encore sans traduction dans le suivi de migration.

## Exemple parallèle de procédure

Objectif : repérer l'option qui limite la hauteur des objets.
Prérequis : disposer d'une installation fonctionnelle de GNU Astrolist.

1. Dans le terminal du projet, exécuter `gnu-astrolist --help`.
2. Repérer l'option `--max-altitude` dans l'aide affichée.

Résultat attendu : l'aide présente l'option `--max-altitude`.
Une valeur comme `80` représente un plafond de 80 degrés.
Cet exemple explique une option; il ne prédit aucun objet astronomique.

## Accessibilité selon le format

WCAG 2.2 niveau AA constitue la cible pour les formats auxquels ses critères s'appliquent.
Ajouter le critère 3.1.5 de niveau AAA pour le niveau de lecture.
Ce choix ne constitue pas une déclaration de conformité globale au niveau AAA.
Accompagner chaque passage complexe d'une explication simple ou d'un schéma décrit en texte.
Donner des titres descriptifs et des liens qui annoncent leur destination.
Pour le HTML, vérifier notamment le clavier, le contraste et la lecture sur écran étroit.
Pour le PDF, évaluer notamment la structure, l'ordre de lecture et les alternatives aux images.
Pour le terminal et le TXT, vérifier notamment l'ordre, les retours à la ligne et l'absence de dépendance à la couleur.
Documenter les contrôles possibles, leurs résultats et les limites propres à chaque format.
Ne pas déclarer un PDF accessible au seul motif que son texte est sélectionnable.

## Images, exemples et données

Conserver les images utiles dans les fichiers versionnés du projet.
Fournir un texte de remplacement et une description textuelle de chaque schéma utile.
Identifier clairement les exemples et schémas synthétiques.
Ne fabriquer aucune photographie, capture d'écran, mesure ou valeur astronomique.
Utiliser uniquement des archives synthétiques pour les exemples et illustrations Seestar.
Les supports Seestar réels restent des sources strictement en lecture seule.
Préserver les sources, dates, licences et méthodes de reconstruction des données.
Présenter les valeurs inconnues et les limites des estimations sans les masquer.

## Organisation du manuel et validation

Suivre Diátaxis : tutoriel pour apprendre, guide pratique pour agir, référence pour vérifier et explication pour comprendre.
Ajouter un accès direct au dépannage par symptôme observable.
La structure actuelle reste en migration; aucune revue complète n'est annoncée comme terminée.
Faire essayer chaque procédure à un lecteur débutant.
Lui demander de réaliser les étapes et d'expliquer le résultat avec ses propres mots.
Consigner la date, le document, les difficultés observées et les corrections, sans données personnelles inutiles.
Si cet essai manque, l'indiquer comme restant à faire.
Ne pas présenter un contrôle automatique comme un essai avec un lecteur.

## Références et limites de leur application

- [WCAG 2.2](https://www.w3.org/TR/WCAG22/) : cible d'accessibilité, selon le format.
- [Critère 3.1.5 : niveau de lecture](https://www.w3.org/WAI/WCAG22/Understanding/reading-level.html) : explications adaptées aux passages complexes.
- [CAN-ASC-3.1:2025 — Langage clair](https://accessibilite.canada.ca/normes-et-guides-techniques/base-de-donnees-des-normes-et-des-guides-techniques/can-asc-312025-langage-clair) : information facile à trouver, comprendre et utiliser.
- Simple French et les repères scolaires du Québec : repères distincts pour choisir le vocabulaire français.
- [ASD-STE100, édition 9](https://asd-ste100.org/STE_faq.html) : référence pour l'anglais, sans certification ni reproduction du dictionnaire.
- [Diátaxis](https://diataxis.fr/) : quatre besoins documentaires, complétés ici par le dépannage.
- [ISO/IEC/IEEE 26514:2022](https://www.iso.org/standard/77451.html) : objectif de revue du contenu du manuel utilisateur.
- [Guide de GNU Rebuild The Sky](https://github.com/steveprudhomme/GNU-Rebuild-the-sky/blob/main/docs/redaction/README.md) : inspiration des règles adoptées.

La revue formelle ISO reste ouverte : le texte intégral de la norme n'est pas disponible au projet.
Cette charte paraphrase les règles du projet; elle ne reproduit pas les textes protégés des normes.
Le kit de ressources fourni est un inventaire de liens, pas une collection de publications normatives.

## Suivi et documents associés

Le README principal suit [la présentation graduée](README_FORMAT.md).
Il présente d'abord mission, licence et exemple, puis oriente vers le manuel.

Le manuel utilise aussi [OASIS DITA 1.3](DITA.md).
Diátaxis organise les besoins du lecteur. DITA structure les rubriques et les cartes du manuel.
La [publication du manuel](../PUBLICATION.md) produit PDF, HTML5, pages man et GNU Info depuis les mêmes rubriques.
PDF2/FOP et HTML5 passent par DITA-OT. GNU Info passe par Texinfo, sans LaTeX.
Les pages `man` utilisent des sources DITA canoniques, puis un export roff.
Ne pas modifier directement les fichiers générés.
Après modification des guides Markdown, reconstruire les rubriques DITA et les cartes de publication.
Le contrôle des sources sans outils de rendu ne prouve pas la réussite des quatre sorties.
Consigner séparément génération, inspection et accessibilité pour chaque format et langue.
Préserver les anciennes preuves comme des états historiques.
Les outils portables exigent une autorisation explicite; aucun script ne les installe automatiquement.
Maintenir les deux langues et leurs liens dans la même modification.
Vérifier les fichiers avec les grammaires officielles avant toute affirmation de validation DITA.

- [Liste de revue en français](REVIEW.md) et [en anglais](REVIEW.en.md).
- [Sources en français](SOURCES.md) et [en anglais](SOURCES.en.md).
- [Migration en français](MIGRATION.md) et [en anglais](MIGRATION.en.md).

Consigner les écarts et les essais manquants dans le suivi avant de déclarer un parcours vérifié.
