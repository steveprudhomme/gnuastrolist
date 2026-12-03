# Gouvernance

[English version](GOVERNANCE.en.md)

Le mainteneur principal est [Steve Prud'homme](https://github.com/steveprudhomme).
Les contributions, discussions et décisions passent par les issues et demandes
d'intégration du dépôt. Aucun délai de réponse n'est garanti.

Le cycle de contribution suit Goal / Produce / Submit / Wait / Repeat décrit
dans le [guide de contribution](CONTRIBUTING.md). Une évolution d'architecture, de méthode scientifique,
de licence ou de contrat de données demande une décision documentée dans
`docs/architecture/decisions/`. Une décision précise contexte, options, choix,
conséquences et validation.
Un contrat de données définit les informations attendues et leurs règles d'échange.

Les modifications non triviales doivent être revues avant fusion. Le mainteneur
documente sa propre revue lorsqu'aucun autre relecteur n'est disponible. Une CI
verte ne constitue pas à elle seule une validation scientifique.
La CI est l'exécution automatique des contrôles logiciels.

Avant publication, vérifier séparément les protections de branche, les contrôles requis et le signalement privé de vulnérabilités.
Ces fichiers ne garantissent pas les réglages GitHub.
Les tags `vMAJOR.MINOR.PATCH` désignent uniquement les versions réellement publiées.
Un tag est un repère nommé dans l'historique Git.

Les numéros suivent la [politique SemVer versionnée](docs/VERSIONNAGE.md).
La CI contrôle les fragments et la cohérence des préparations de livraison.
Le calcul et la préparation locale n'autorisent ni fusion, ni tag, ni Release;
ces actions restent des instructions distinctes du mainteneur.
Une Release est une livraison publiée sur GitHub.

Le [relevé ECC-I du 17 novembre 2026](docs/GOUVERNANCE_VERIFIEE.md) indique
les réglages réellement observés, leurs limites et les décisions du propriétaire
encore nécessaires. La publication du lot autonome n’autorise aucune fusion.

Lire l'[explication du DCO](DCO.fr.md) pour comprendre l'attestation des contributions.
Appliquer la [charte de rédaction bilingue](docs/redaction/README.md) aux documents du projet.
