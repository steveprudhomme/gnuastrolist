# Comprendre le certificat d'origine des contributions

[English version](DCO.en.md)

## Portée de cette explication

Le DCO signifie *Developer Certificate of Origin*, ou certificat d'origine des contributions.
Cette page explique le [document DCO conservé dans le dépôt](DCO.md), sans le modifier ni le remplacer.
La référence officielle est le [Developer Certificate of Origin 1.1](https://developercertificate.org/).
Cette explication n'est pas une traduction juridique certifiée.
Le projet utilise le DCO plutôt qu'un accord de cession de droits, ou CLA.

## Ce que signifie l'attestation

Avec `git commit -s`, la personne ajoute `Signed-off-by: Nom <adresse>` à son commit.
Elle atteste les conditions du DCO : pouvoir soumettre le travail sous la licence indiquée.
Elle accepte aussi la conservation publique de cette attestation.
Les mots `Nom` et `adresse` sont des repères explicatifs, pas une identité à copier.

Le DCO ne transfère pas les droits d'auteur.
Il n'autorise pas une relicenciation globale automatique.
Une attestation DCO est distincte d'une signature cryptographique de commit ou de version.
Une signature cryptographique utilise des clés; `git commit -s` ajoute un texte d'attestation.

## Avant d'attester

1. Lire le [document du dépôt](DCO.md).
2. Lire les conditions de la [référence officielle DCO 1.1](https://developercertificate.org/).
3. Vérifier son droit de soumettre la contribution sous la licence indiquée.
4. Si ces conditions sont remplies, ajouter sa propre attestation avec `git commit -s`.

Résultat attendu : le commit porte uniquement une attestation autorisée par la personne concernée.
Ne jamais attester à la place d'une autre personne.
Ne jamais ajouter une attestation sans son consentement.
Les coordonnées de l'attestation sont publiques : en tenir compte avant de contribuer.
