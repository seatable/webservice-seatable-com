---
title: 'SeaTable On-Premises : la base de données no-code auto-hébergée, conforme au RGPD'
description: "SeaTable Server sur vos propres serveurs : base de données IA no-code auto-hébergée, gratuite jusqu'à 3 utilisateurs, avec toutes les fonctions Enterprise. Hébergement, RGPD, SecNumCloud et IA expliqués."
date: '2025-03-30'
lastmod: 2026-12-14
url: '/fr/on-premises'
seo:
    title: 'Base de données no-code auto-hébergée et conforme au RGPD | SeaTable Server'
    description: "Hébergez SeaTable sur vos propres serveurs : base de données no-code avec App Builder, automatisations et IA, gratuite jusqu'à 3 utilisateurs. RGPD, SecNumCloud et hébergement expliqués."


sections:
    - name: hero-5
      weight: 1
      title: 'La base de données no-code auto-hébergée, conforme au RGPD'
      subtitle: SeaTable Server
      text: "Installez SeaTable sur vos propres serveurs ou chez l'hébergeur de votre choix : vos données ne quittent pas votre infrastructure. SeaTable Server contient toutes les fonctions de SeaTable, de l'App Builder aux automatisations et à l'IA, et il est gratuit jusqu'à 3 utilisateurs."
      classes:
          - bg-gray-100

    - name: content-11
      weight: 2
      classes:
          - curved
          - bg-white
      title: Un grand pouvoir implique de grandes responsabilités
      subtitle: Indépendance géographique
      items:
          - text: "SeaTable existe dans le cloud et sous forme de logiciel serveur, avec les mêmes fonctions."
          - text: "Vous obtenez une licence SeaTable Enterprise Server et installez le logiciel avec Docker Compose où vous le souhaitez : dans votre centre de données, sur un cloud privé ou chez un hébergeur européen."
          - text: 'Profitez de toutes les fonctionnalités de SeaTable tout en conservant votre indépendance : vous décidez du niveau de support que vous attendez de nous.'
      image: '/images/Product-Page-SeaTable-Server-700x450-1.png'
      image_position: left
      image_alt: 'Interface SeaTable Server pour déploiement on‑premises avec contrôle complet des données'
      buttons:
          - label: Voir le manuel d'administration
            link: https://admin.seatable.com

    - name: content-11
      weight: 3
      title: Les avantages de votre propre serveur SeaTable
      subtitle: Contrôle total
      items:
          - text: Avec votre système SeaTable Enterprise, vous pouvez utiliser votre propre URL, modèles, codes couleur personnalisés ainsi que rôles et permissions.
          - text: "Parallèlement, SeaTable prend en charge toutes les techniques d'authentification courantes comme SAML, OAuth, Shibboleth, Active Directory et LDAP. Il permet l'authentification à deux facteurs et le single sign-on, et supporte les backends clusterisables comme Ceph et S3."
          - text: "Dans votre système, vous déterminez quelles limites d'API appliquer ou si aucune ne doit l'être."
      image: '/images/Product-Page-Server_750x500.png'
      image_alt: 'Architecture système SeaTable on‑premises avec infrastructure serveur dédiée'
      buttons:
          - label: Voir les tarifs
            link: pages/prices

    - name: content-3
      weight: 5
      title: Où hébergez-vous SeaTable ?
      subtitle: Hébergement et RGPD
      description: Vous choisissez l'endroit où vos données sont stockées.
      items:
          - headline: SeaTable Cloud
            text: "Prêt à l'emploi, exploité par SeaTable dans des centres de données d'Exoscale à Francfort et Munich, en Allemagne. Formules Gratuit, Plus et Entreprise."
            image: /images/template-projektplan.png
            image_alt: 'SeaTable Cloud avec modèle de plan de projet'
          - headline: SeaTable Server
            text: "Vous exploitez SeaTable vous-même, dans votre centre de données ou chez l'hébergeur de votre choix, y compris un prestataire qualifié SecNumCloud. Vos données restent sur votre infrastructure."
            image: "/images/template-massnahmenplan.jpg"
            image_alt: "SeaTable Server avec modèle de plan d'action, exploité sur vos propres serveurs"

    - name: content-4
      weight: 6
      title: Vous avez le contrôle de votre serveur.
      subtitle: Support et services
      text: Vous pouvez néanmoins faire appel à notre aide quand vous le souhaitez.
      items:
          - icon: medal
            headline: Installation
            text: "Évitez d'avoir à apprendre les particularités de SeaTable. Nous nous chargeons de l'installation initiale pour vous."
          - icon: terminal
            headline: Maintenance et support
            text: "Nous pouvons également vous accompagner pendant l'exploitation. Des petites mises à jour aux mises à jour complètes du système d'exploitation, nous gérons tout."
          - icon: circle-question
            headline: Conseil, formation et ateliers
            text: "Bénéficiez de notre vaste expérience dans l'utilisation de SeaTable."
          - icon: medal
            headline: Développement personnalisé
            text: 'Nous pouvons également vous aider à développer des plugins, scripts ou modèles. Contactez-nous.'
          - icon: terminal
            headline: Support Entreprise
            text: 'Sur demande, nous proposons des temps de réponse améliorés et un support premium.'
          - icon: circle-question
            headline: "Qu'attendez-vous ?"
            text: Contactez-nous
          # Créer un bouton en dessous et remplir le cadre blanc avec du contenu

    - name: product-comparison-table
      weight: 7
      title: Les trois produits SeaTable en un coup d'œil
      subtitle: Comparaison de nos produits

    - name: faq
      weight: 8
      title: FAQ – SeaTable sur vos propres serveurs
      items:
          - q: 'Quelles bases de données no-code peut-on héberger sur ses propres serveurs ?'
            a: "Plusieurs bases de données no-code s'auto-hébergent, notamment SeaTable, Baserow, NocoDB, Grist et Teable. SeaTable Server se distingue par l'App Builder, les automatisations, les scripts Python et l'IA inclus. Il est gratuit jusqu'à 3 utilisateurs, toutes fonctions Enterprise comprises. Notre comparatif [Baserow vs NocoDB vs SeaTable]({{< relref \"pages/landing-pages/compare/baserow-nocodb-seatable\" >}}) détaille les différences."
          - q: 'SeaTable est-il conforme au RGPD ?'
            a: "Oui. SeaTable GmbH est une entreprise allemande soumise au RGPD. SeaTable Cloud est hébergé en Allemagne chez Exoscale, et un contrat de sous-traitance est disponible. Avec SeaTable Server, vos données restent entièrement sur votre propre infrastructure."
          - q: 'SeaTable est-il qualifié SecNumCloud ?'
            a: "Non. SeaTable Cloud ne dispose pas de la qualification SecNumCloud. Si vos données l'exigent, vous pouvez installer SeaTable Server dans votre propre centre de données ou sur l'infrastructure d'un prestataire qualifié SecNumCloud. La qualification porte alors sur l'hébergement, pas sur le logiciel SeaTable."
          - q: "Peut-on utiliser l'IA de SeaTable sur ses propres serveurs ?"
            a: "Oui. Avec SeaTable Server, vous choisissez le modèle de langage : un fournisseur pris en charge par LiteLLM ou tout service compatible avec l'API d'OpenAI, y compris un modèle que vous exploitez vous-même. Les données n'ont ainsi pas besoin de quitter votre infrastructure."
          - q: "SeaTable est-il gratuit en auto-hébergement ? Est-ce un logiciel open source ?"
            a: "SeaTable n'est pas open source : l'édition Enterprise est sous licence propriétaire. Elle est gratuite jusqu'à 3 utilisateurs, avec toutes les fonctions ; vous demandez la licence par e-mail lors de l'installation, elle est valable deux ans et peut être renouvelée à tout moment. Il existe aussi une édition Developer sans licence, destinée à l'usage de SeaTable comme base de données via l'API et les scripts : elle est limitée à 200 connexions simultanées et ne comprend pas les fonctions Enterprise (droits avancés, App Builder, SSO). Le [comparatif des éditions]({{< relref \"posts/editionsvergleich\" >}}) détaille les différences."
          - q: 'Combien coûte SeaTable Server ?'
            a: "SeaTable Server est gratuit jusqu'à 3 utilisateurs, avec toutes les fonctions Enterprise. Au-delà, la licence est annuelle et dépend du nombre d'utilisateurs ; les prix figurent sur notre page de tarifs."
          - q: 'Comment installer SeaTable Server ?'
            a: "SeaTable Server s'installe avec Docker Compose sur un serveur Linux. Le [manuel d'administration](https://admin.seatable.com) décrit la configuration requise, l'installation et les mises à jour. Sur demande, nous nous chargeons de l'installation."
---
