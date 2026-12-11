---
title: "Outils numériques de l'État pour les collectivités : le guide"
description: "L'État met à disposition des collectivités plusieurs outils numériques : Grist, Démarche numérique, la Suite territoriale. Ce guide montre ce que chacun couvre, à qui il s'adresse et quand SeaTable, base de données IA no-code, est la meilleure alternative pour les applications métier."
seo:
    title: "Outils numériques de l'État pour les collectivités : le guide"
    description: "Grist, Démarche numérique, Suite territoriale, La Suite numérique : ce que couvrent les outils de l'État, pour qui, et quand SeaTable est la meilleure alternative pour les applications métier."
date: 2026-12-10
author: 'cdb'
url: '/fr/outils-numeriques-etat-collectivites'
categories:
    - 'best-practice'
tags:
    - 'Administration publique'
    - 'Transformation numérique'
color: '#ebdddc'
register:
   show: true
---

L'État français a construit en quelques années une véritable offre numérique pour le secteur public. La direction interministérielle du numérique (DINUM) développe La Suite numérique et la plateforme Démarche numérique, l'Agence nationale de la cohésion des territoires (ANCT) propose la Suite territoriale aux petites collectivités et accompagne celles qui adoptent Grist. Pour une mairie, un département ou un établissement public, la question n'est donc plus de savoir s'il existe des outils, mais lequel utiliser pour quel besoin et où leurs limites commencent.

Ce guide présente les principaux outils, à qui ils s'adressent et ce qu'ils couvrent. Il montre ensuite dans quels cas une collectivité a besoin d'un outil complémentaire, et pourquoi SeaTable, une base de données IA no-code, est alors une bonne alternative pour les applications métier. Nous avons vérifié les informations le 10 décembre 2026 sur les sites officiels ; les liens figurent à la fin de l'article.

> **À propos de ce guide :** Nous sommes l'éditeur de SeaTable, une base de données IA no-code utilisée notamment dans l'administration. Nous présentons les outils de l'État de manière factuelle et recommandons de les utiliser là où ils répondent au besoin.

## Les outils en un coup d'œil

| Outil | Opérateur | Pour qui | À quoi il sert |
|---|---|---|---|
| La Suite numérique | DINUM | agents de la fonction publique d'État et leurs partenaires invités | espace de travail : messagerie Tchap, visioconférence, documents, fichiers, Grist |
| Grist | DINUM et ANCT | agents publics (instance interministérielle via ProConnect) ; collectivités (instance et accompagnement de l'ANCT) | tableur collaboratif et base de données relationnelle |
| Démarche numérique (anciennement demarches-simplifiees.fr) | DINUM | organismes publics | formulaires en ligne pour les usagers et instruction des dossiers |
| Suite territoriale | ANCT | communes de moins de 3 500 habitants, EPCI de moins de 15 000 habitants, collectivités adhérentes d'une structure de mutualisation partenaire | socle de services : identité ProConnect, nom de domaine, messagerie, stockage de fichiers, prise de rendez-vous, annuaire, adresses |
| **SeaTable** (alternative pour les applications métier) | SeaTable GmbH | collectivités, établissements et entreprises, sans condition d'éligibilité | base de données IA no-code : applications de saisie, automatisations, IA ; cloud en Allemagne ou sur vos propres serveurs |

## La Suite numérique : l'espace de travail des agents de l'État

La Suite numérique regroupe des outils open source pour collaborer : Tchap pour la messagerie instantanée, Visio pour les réunions, Docs pour l'édition collaborative, Fichiers, la messagerie et FranceTransfert, ainsi que Grist. Selon la DINUM, elle est utilisée chaque mois par plus de 500 000 agents dans 15 ministères.

L'accès est réservé aux agents de la fonction publique d'État ainsi qu'aux collaborateurs et partenaires invités dans le cadre d'une mission de service public. Les entreprises peuvent y être invitées pour une mission donnée, mais La Suite numérique « n'est pas destinée à un usage interne aux entreprises privées ». Les organisations non éligibles peuvent déployer leur propre instance des logiciels open source.

## Grist : le tableur collaboratif de l'administration

Grist associe un tableur et une base de données : les tables sont reliées entre elles, les formules s'écrivent en Python et les droits d'accès peuvent être définis jusqu'au niveau de la cellule. La Suite numérique présente Grist comme « l'outil no-code de gestion de données de l'administration » et cite comme usages la gestion d'équipe, la gestion de tâches, la collecte d'informations, l'événementiel et la gestion budgétaire.

Deux instances publiques existent :

- **L'instance interministérielle**, hébergée en France par la DINUM, est ouverte aux agents de la fonction publique après une première connexion via ProConnect.
- **L'instance de l'ANCT** s'adresse aux collectivités territoriales, que l'équipe Données et Territoires accompagne dans la prise en main.

Pour partager des tableaux, suivre des listes et construire des tableaux de bord simples, Grist est donc souvent le premier choix dans une collectivité. Ses limites apparaissent lorsqu'il faut construire de véritables applications de saisie pour différents rôles ou faire tourner des processus automatisés : les automatisations de Grist (e-mails et webhooks) font partie de la version complète ou de la formule cloud Business ([aide Grist : automatisations](https://support.getgrist.com/automations/)). De nombreuses équipes combinent alors Grist avec un outil d'automatisation comme n8n et un outil de création d'interfaces. Nous comparons ces approches en détail dans notre [comparatif Grist vs SeaTable]({{< relref "pages/landing-pages/compare/grist-seatable" >}}).

## Démarche numérique : les formulaires pour les usagers

La plateforme demarches-simplifiees.fr s'appelle désormais Démarche numérique (demarche.numerique.gouv.fr). Elle permet de « dématérialiser des démarches administratives grâce à un générateur de formulaires et une plateforme d'instruction de dossiers ». Développée, hébergée et maintenue par la DINUM, elle est mise à disposition des organismes publics.

Démarche numérique est l'outil adapté lorsqu'un usager doit déposer un dossier en ligne et que vos agents l'instruisent : demandes de subvention, inscriptions, autorisations. Elle n'est pas conçue pour gérer les données internes d'un service, comme un inventaire, un patrimoine ou un suivi de projets.

## La Suite territoriale : le socle numérique des petites collectivités

La Suite territoriale de l'ANCT est une plateforme de services mutualisés pour les communes de moins de 3 500 habitants et les EPCI de moins de 15 000 habitants. Elle est aussi accessible aux collectivités adhérentes d'une structure de mutualisation partenaire, les opérateurs publics de services numériques (OPSN), qui participent à son déploiement.

Elle fournit un socle : identité ProConnect, nom de domaine institutionnel, messagerie professionnelle, un espace de stockage de fichiers, la prise de rendez-vous avec RDV Service Public, l'annuaire des collectivités et la gestion des adresses avec Mes Adresses. Il s'agit d'outils de base pour travailler ; les applications métier ne font pas partie de ce socle.

## Quand une collectivité a-t-elle besoin d'un outil complémentaire ?

Les outils de l'État couvrent la collaboration, les tableaux partagés et les démarches en ligne des usagers. Un outil complémentaire devient utile dans les cas suivants :

- **Applications métier internes :** gestion du patrimoine communal, attribution des places en crèche, suivi des cartes de stationnement résident, inventaire informatique. Il faut des tables reliées, des masques de saisie par rôle, des tableaux de bord et des droits par service.
- **Processus automatisés :** notifications lors d'un changement de statut, validations en plusieurs étapes, création de documents PDF, classement des demandes entrantes par l'IA.
- **Organisations non éligibles :** communes et EPCI plus grands sans structure de mutualisation, sociétés d'économie mixte, associations ou entreprises délégataires d'un service public.
- **Exploitation dans votre propre centre de données** avec un éditeur qui s'engage par contrat, un support et une licence.

## SeaTable : l'alternative pour les applications métier

Dans ces cas, SeaTable, une base de données IA no-code, permet aux services de construire eux-mêmes leurs applications : les données dans des tables reliées, des [applications de saisie]({{< relref "pages/landing-pages/use-cases/no-code-app-builder" >}}) pour chaque rôle, des automatisations et des scripts Python, dans le cloud ou sur votre propre serveur. Les outils de l'État restent utilisés là où ils sont adaptés, par exemple Démarche numérique pour les dossiers des usagers.

- **App Builder dans toutes les formules :** masques de saisie, tableaux de bord et portails avec des droits par page.
- **Automatisations dès la version gratuite :** notifications, validations, documents PDF, scripts Python.
- **IA hébergée en Allemagne :** dans SeaTable Cloud, le chat IA et les actions IA utilisent un modèle de langage que SeaTable exploite lui-même chez Exoscale, un point important pour le RGPD.
- **Sans condition d'éligibilité :** SeaTable est accessible à toutes les collectivités, aux établissements publics et aux entreprises, gratuitement jusqu'à 25 utilisateurs dans le cloud.

Notre [comparatif Grist vs SeaTable]({{< relref "pages/landing-pages/compare/grist-seatable" >}}) détaille les différences avec Grist.

Des modèles prêts à l'emploi montrent à quoi cela ressemble : [patrimoine communal]({{< relref "templates/public-sector/municipal-property-management" >}}), [navigateur de crèches]({{< relref "templates/public-sector/childcare-center-management" >}}), [carte résident]({{< relref "templates/public-sector/resident-parking-permit" >}}) et [gestion smart city]({{< relref "templates/public-sector/smart-city" >}}).

## Exemples dans l'administration française

Le [Conseil départemental de la Manche]({{< relref "posts/20241021-customer-story-fr-la-manche" >}}) a remplacé ses tableaux Excel par SeaTable. La direction des systèmes d'information a d'abord testé l'outil dans un environnement de test, puis l'a déployé sur son propre serveur de production pour l'inventaire informatique, le pilotage de projets et les rapports, avec des droits finement gradués.

Le [Hcéres]({{< relref "posts/20241021-customer-story-hceres" >}}), l'autorité indépendante chargée de l'évaluation de l'enseignement supérieur et de la recherche, a commencé par un pilote dans un département. Aujourd'hui, plusieurs départements d'évaluation utilisent SeaTable pour constituer les comités d'experts et préparer les évaluations.

## Protection des données et hébergement

Quel que soit l'outil, la collectivité reste responsable des traitements de données personnelles. La CNIL a publié un [guide pratique RGPD pour les collectivités territoriales](https://www.cnil.fr/sites/default/files/2026-11/guide_pratique_rgpd_collectivites_territoriales.pdf). Pour les données sensibles, vérifiez aussi les exigences d'hébergement qui s'appliquent à votre collectivité, par exemple une qualification SecNumCloud.

SeaTable Cloud fonctionne dans des centres de données d'Exoscale à Francfort et Munich. SeaTable ne dispose pas de qualification SecNumCloud ; si vos données l'exigent, vous pouvez exploiter [SeaTable Server]({{< relref "pages/product/seatable-server" >}}) dans votre propre centre de données ou chez l'hébergeur de votre choix. Plus d'informations sur notre page [SeaTable pour l'administration numérique]({{< relref "pages/landing-pages/industry-solutions/public-service" >}}).

## Quel outil pour quel besoin ?

- **Partager des tableaux et des listes entre agents :** Grist.
- **Formulaires en ligne pour les usagers avec instruction des dossiers :** Démarche numérique.
- **Socle de messagerie, fichiers et rendez-vous pour une petite commune :** la Suite territoriale.
- **Applications métier avec rôles, automatisations et IA, ou organisation sans accès à l'offre de l'État :** SeaTable.

## FAQ

{{< faq "Les outils de l'État sont-ils accessibles à toutes les collectivités ?" >}}
Non, cela dépend de l'outil. La Suite numérique s'adresse aux agents de la fonction publique d'État. La Suite territoriale vise les communes de moins de 3 500 habitants, les EPCI de moins de 15 000 habitants et les collectivités adhérentes d'une structure de mutualisation partenaire. Pour Grist, l'ANCT accompagne les collectivités sur sa propre instance. Démarche numérique est mise à disposition des organismes publics.
{{< /faq >}}

{{< faq "Grist ou Démarche numérique : lequel choisir ?" >}}
Ils ne font pas la même chose. Démarche numérique sert aux formulaires que les usagers remplissent et à l'instruction des dossiers par les agents. Grist sert à gérer et analyser des données en interne, comme dans un tableur relié à une base de données.
{{< /faq >}}

{{< faq "Une collectivité peut-elle numériser ses processus sans développeurs ?" >}}
Oui, pour une grande partie des processus internes. Les outils no-code comme Grist ou SeaTable permettent aux services de créer eux-mêmes des tables, des formulaires et des tableaux de bord. Pour des applications de saisie par rôle et des automatisations dans un seul outil, SeaTable propose un App Builder et des automatisations dès la version gratuite.
{{< /faq >}}

{{< faq "SeaTable remplace-t-il les outils de l'État ?" >}}
Non, il les complète. SeaTable convient aux applications métier internes avec des rôles, des automatisations et des portails. Pour la messagerie, la visioconférence ou les démarches en ligne des usagers, les outils de l'État restent adaptés.
{{< /faq >}}

## Sources

Vérifiées le 10 décembre 2026.

- La Suite numérique : [Accueil et FAQ](https://lasuite.numerique.gouv.fr/), [Grist](https://lasuite.numerique.gouv.fr/produits/grist)
- ANCT : [Suite territoriale](https://suiteterritoriale.anct.gouv.fr/), [Services de la Suite territoriale](https://suiteterritoriale.anct.gouv.fr/services), [Données et Territoires : Grist](https://donnees.incubateur.anct.gouv.fr/toolbox/grist/)
- DINUM : [Démarche numérique](https://demarche.numerique.gouv.fr/), [Documentation](https://doc.demarches-simplifiees.fr/)
- Grist Labs : [Tarifs](https://www.getgrist.com/pricing/), [Automatisations](https://support.getgrist.com/automations/)
- CNIL : [Guide pratique RGPD pour les collectivités territoriales](https://www.cnil.fr/sites/default/files/2026-11/guide_pratique_rgpd_collectivites_territoriales.pdf)
