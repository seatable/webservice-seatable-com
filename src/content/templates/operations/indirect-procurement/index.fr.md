---
title: 'Achats indirects'
description: 'Modèle achats indirects gratuit : commandes par formulaire web, catalogue produits et fournisseurs liés pour les achats et les services généraux.'
date: '2024-08-24'
lastmod: '2026-12-22'
url: '/fr/modele/achats-indirects'
aliases:
    - '/fr/modele/indirect-procurement'
category: 'operations'
functions:
seo:
    title: 'Modèle achats indirects : gratuit et en ligne | SeaTable'
    description: 'Modèle achats indirects : optimiser les achats indirects avec formulaire web, catalogue produits et fournisseurs liés.'

type: pages

sections:
    - name: hero-5
      weight: 1
      title: 'Modèle achats indirects : commandes, catalogue et fournisseurs reliés'
      text: 'Le modèle gratuit de SeaTable pour les achats indirects vous aide à optimiser les achats indirects : commandes, catalogue produits et fournisseurs sont réunis dans trois tables liées d’une base de données en ligne. Il s’adresse aux services achats des PME et des grandes entreprises ainsi qu’aux services généraux des petites structures qui achètent encore fournitures de bureau, accessoires informatiques et petits consommables par e-mail, sur demande orale ou via un tableur. Les collaborateurs commandent par formulaire web, SeaTable complète prix, catégorie et fournisseur, et un clic envoie la commande. Copiez le modèle et adaptez-le sans programmer.'
      classes:
          - bg-white
      template: 'd0e2ed7353734084ba94'
      buttons:
          - label: Inscrivez-vous gratuitement et utilisez le modèle
            link_to_template: true
            style: primary

    - name: "content-4"
      weight: 2
      title: 'Organiser les achats indirects : que permet ce modèle ?'
      subtitle: Achats hors production
      text:
      items:
        - icon: 'check'
          headline: 'Commandes centralisées'
          text: 'Chaque demande d’achat arrive dans la table « Orders » : produit, quantité et service suffisent. SeaTable ajoute catégorie, prix, référence article et adresse e-mail du fournisseur grâce aux colonnes liées, et le coût total s’affiche aussitôt.'
        - icon: 'bars'
          headline: 'Catalogue de produits'
          text: 'Le catalogue recense chaque article commandable, de l’essuie-mains au fauteuil de bureau en passant par l’ordinateur. Les collaborateurs choisissent seulement dans le catalogue, et toute modification d’un article apparaît dans les tables liées.'
        - icon: 'chart-line'
          headline: 'Statut et responsable'
          text: 'Des automatisations passent chaque nouvelle commande au statut « ouvert » et attribuent le bon responsable selon le produit choisi. Une vue kanban par responsable montre d’un coup d’œil à votre équipe achats les commandes encore à traiter.'
        - icon: 'lock'
          headline: 'Ses commandes en vue'
          text: 'Chaque collaborateur dispose d’une vue partagée individuellement qui n’affiche que ses propres commandes. Les demandeurs suivent eux-mêmes le statut au lieu de relancer les achats. Le partage de vues est disponible à partir de l’offre Plus.'
        - icon: 'pencil'
          headline: 'Commandes par e-mail'
          text: 'Un clic sur le bouton « send email » envoie la commande avec les informations produit et la quantité directement à l’adresse du fournisseur. La commande est alors terminée, et personne ne recopie plus les bons de commande à la main dans un e-mail.'
        - icon: 'bell'
          headline: 'Fournisseurs connectés'
          text: 'Dans la table « Suppliers », vous gérez vos fournisseurs et leurs coordonnées et reliez chacun aux produits qu’il livre. Si une adresse e-mail change, elle s’applique automatiquement à tous les articles du catalogue et aux nouvelles commandes.'

    - name: "customer-1"
      weight: 4
      title: "Des entreprises leaders dans le monde entier font confiance à SeaTable"
      subtitle: "Qui utilise SeaTable ?"
      marquee_rows: 2
      items:
      - stat: "downloads"
      - stat: "daily_users"
      - review: "capterra"
      - review: "omr"
      badges: true
      buttons:
        - link: "categories/customer-story"
          label: "SeaTable en action – témoignages clients"
          id: fr-homepage-customer-1

    - name: "content-12"
      weight: 5
      classes:
        - curved
        - [bg-gray-200, bg-seatable-blue]
      title: 'À qui s’adresse ce modèle d’achats indirects ?'
      subtitle: 'Vos avantages en un coup d’œil'
      description: 'Le modèle s’adresse à tous ceux qui veulent regrouper les commandes de fournitures et de services hors production et rendre le processus d’achat traçable, sans déployer un système supplémentaire. Avec SeaTable, la base de données no-code avec IA, vous pouvez optimiser les achats indirects : demandes d’achat, catalogue et fournisseurs sont reliés, plusieurs personnes travaillent en même temps et chaque vue n’affiche que l’essentiel. Vous voyez quel service commande quoi et repérez des économies par catégorie et par fournisseur. Comment réduire les coûts des achats indirects et limiter les achats sauvages, notre guide sur les [achats indirects]({{< relref "posts/indirekter-einkauf" >}}) l’explique.'
      items:
      - text: '**Direction achats et acheteurs :** vous centralisez toutes les demandes d’achat hors production, les répartissez par automatisation et négociez vos contrats-cadres à partir de données de commande réelles.'
      - text: '**Contrôle de gestion et comptabilité fournisseurs :** chaque commande contient produit, catégorie, prix, quantité, service et fournisseur. Les données de commande sont réunies au lieu d’être dispersées dans des e-mails.'
      - text: '**Services généraux des petites entreprises :** organiser les achats indirects sans service achats devient simple. Fournitures, boissons ou accessoires informatiques sont demandés par formulaire et classés dans une table.'
      - text: '**Demandeurs dans les services :** les collaborateurs commandent dans le catalogue via un formulaire et voient à tout moment dans leur propre vue si leur commande est encore ouverte ou déjà traitée.'
      image_position: [left]
      image: '/images/template_page_indirekter_einkauf_01.png'
      image_alt: 'Modèle achats indirects dans SeaTable : table Orders avec des vues par catégorie comme Foods, Office supplies et Office equipment'

    - name: "content-25"
      weight: 10
      title: 'Comment fonctionne le modèle achats indirects'
      subtitle: 'Un exemple concret'
      items:
      - headline: 'Structurer le processus de commande'
        text: 'La table « Orders » (commandes) recueille chaque commande entrante. Les collaborateurs choisissent seulement le produit et la quantité et indiquent leur service. Grâce au lien avec la table « Catalogue », la catégorie, le prix en euros, la référence article et l’adresse e-mail du fournisseur s’affichent automatiquement, tout comme le coût total. L’e-mail du fournisseur provient de la table « Suppliers » et transite par le catalogue : aucun lien supplémentaire n’est nécessaire.'
        image: '/images/template_page_indirekter_einkauf_02.png'
        image_alt: 'Commande dans la table Orders avec catégorie, produit lié avec référence et prix, quantité, coût total et statut'
      - headline: 'Formulaire web et automatisations pour les demandes'
        text: 'Avec le formulaire web, les collaborateurs déposent une demande d’achat sans ouvrir la table : produit, quantité et service, et c’est tout. Les automatisations font le reste. Une règle passe chaque nouvelle commande au statut « ouvert », d’autres règles attribuent le responsable selon le produit choisi. Dans sa vue kanban, chaque responsable suit ses commandes. Pour adapter vos formulaires, consultez le guide du [formulaire web]({{< relref "help/base-editor/webformulare/anlegen-eines-webformulars" >}}).'
        image: '/images/template_page_indirekter_einkauf_03.png'
        image_alt: 'Formulaire web « Material request » du modèle achats indirects dans SeaTable avec champs obligatoires produit et quantité'
      - headline: 'Catalogue produits pour les achats hors production'
        text: 'La table « Catalogue » est votre catalogue produits et la base de chaque commande. Elle contient chaque article commandable, de l’essuie-mains à l’ordinateur, avec catégorie, prix et référence. Chaque produit est relié à son fournisseur, et la colonne « Orders » affiche toutes les commandes de cet article. Comme chaque commande est liée à son article, vous voyez dans le catalogue les produits les plus demandés et où le regroupement des besoins aide à optimiser les achats indirects.'
        image: '/images/template_page_indirekter_einkauf_04.png'
        image_alt: 'Table Catalogue dans SeaTable servant de catalogue produits, groupée par catégorie, avec câbles, casques et écrans de bureau'
      - headline: 'Relier les fournisseurs et envoyer la commande'
        text: 'Dans la table « Suppliers », vous saisissez vos fournisseurs avec leurs coordonnées et leur adresse e-mail. Grâce au lien avec le catalogue, chaque fournisseur est associé aux produits qu’il livre. Dès qu’un produit est choisi dans « Orders », toutes les informations du catalogue et des fournisseurs sont disponibles. Le bouton « send email » envoie la commande avec produit et quantité au fournisseur. Il suffit de configurer une fois un [compte e-mail]({{< relref "help/base-editor/schaltflaechen/eine-e-mail-per-schaltflaeche-verschicken" >}}) dans la base.'
        image: '/images/template_page_indirekter_einkauf_05.png'
        image_alt: 'Fournisseur Deutsche Post AG dans la table Suppliers avec produits liés, références, prix et commandes'

    - name: "content-6"
      weight: 12
      classes:
        - curved
        - bg-gray-100
      title: 'Votre application d’achats indirects'
      subtitle:
      items:
      - text: 'Vous souhaitez aller plus loin dans vos processus d’achat ? Adaptez le modèle sans programmer. Ajoutez par exemple des colonnes pour le centre de coûts, le budget ou la date de livraison, une validation par le responsable d’équipe ou une table pour les contrats-cadres avec durée et conditions. Avec le no-code app builder intégré, vous en faites une application d’achats interactive : une page avec le catalogue en galerie, un formulaire pour les nouvelles demandes d’achat et des listes filtrées par service ou par responsable. Via Make, n8n, Zapier ou l’API REST, vous reliez SeaTable à votre comptabilité ou à votre ERP, et les droits d’accès définissent qui peut modifier les prix.'
      image: '/images/template_page_indirekter_einkauf_06.png'
      image_alt: 'Vue kanban du modèle achats indirects avec commandes par statut open, ordered et done, produit, quantité et demandeur'

    - name: "banner-3"
      weight: 15
      title: 'Optimiser les achats indirects : commandes, catalogue et fournisseurs dans SeaTable'
      buttons:
        - label: Utiliser le modèle achats indirects
          link: pages/registration

    - name: "content-9"
      weight: 16
      title: 'Achats indirects assistés par l’IA'
      subtitle: 'Automatisation intelligente'
      description: 'L’IA aide à optimiser les achats indirects, surtout pour les tâches répétitives. Grâce aux [fonctions d’IA]({{< relref "pages/landing-pages/use-cases/ai-automations" >}}) de SeaTable, vous classez les commandes par catégorie, reprenez des informations de devis dans le catalogue et résumez de longs échanges avec les fournisseurs, directement dans les tables du modèle. Au lieu de recopier des données, vous vérifiez simplement le résultat. L’IA est intégrée à SeaTable et se décompte en crédits mensuels par utilisateur.'
      items:
      - headline: 'Classer par catégorie'
        text: 'La fonction d’IA Classify attribue automatiquement les commandes et les nouveaux articles à des catégories comme fournitures de bureau, informatique, mobilier ou entretien. Votre catalogue reste structuré, et vous voyez plus vite où le regroupement des besoins est rentable.'
        icon: table
      - headline: 'Lire les données de devis'
        text: 'Avec Extract, l’IA lit des informations comme la référence, le prix, la quantité minimale ou le délai de livraison dans des textes de devis collés ou des e-mails fournisseurs et les inscrit dans les bonnes colonnes. Vous enrichissez le catalogue plus vite, sans faute de frappe.'
        icon: layer-group
      - headline: 'Lire les bons par OCR'
        text: 'La fonction OCR lit le texte d’une image dans la colonne image, par exemple la photo d’un bon de livraison ou d’une facture. Une image est traitée par ligne : créez donc une ligne par document. Vous associez ensuite fournisseur, date et montants à la commande correspondante.'
        icon: image
      - headline: 'Résumer les échanges'
        text: 'Summarize condense en quelques phrases de longs fils d’e-mails avec les fournisseurs, des réclamations ou des notes d’entretien. Les acheteurs et leurs remplaçants saisissent immédiatement où en est une commande, sans devoir relire tout l’historique depuis le début.'
        icon: circle-info
      - headline: 'Définir vos règles d’IA'
        text: 'Avec Custom Prompt, vous donnez vos propres instructions à l’IA. Faites par exemple vérifier si une demande d’achat est complète, rédiger une demande de prix à un fournisseur ou rapprocher la description libre d’un besoin de l’article correspondant du catalogue.'
        icon: wand-magic-sparkles
      - headline: 'Vues de statut par IA'
        text: 'Les vues de statut assistées par l’IA analysent vos commandes automatiquement. À partir du statut, du responsable et de la date de création, l’IA repère les commandes ouvertes depuis trop longtemps, les responsables surchargés et les points qui demandent une action rapide.'
        icon: arrow-right

    - name: "content-13"
      weight: 18
      class:
       - curved
       - bg-gray-100
      title: 'Achats indirects : Excel ou logiciel achats ?'
      subtitle: 'Entre liste et logiciel'
      description: 'SeaTable, la base de données no-code avec IA, automatisations et app builder, comble l’écart entre les tableurs Excel et un logiciel achats. Excel n’offre ni formulaires, ni liens, ni droits par personne. Une solution spécialisée gère validations, catalogues connectés et rapprochement des factures, mais elle est souvent coûteuse et longue à déployer. Le modèle n’inclut ni validation à plusieurs niveaux, ni contrôle budgétaire, ni rapprochement des factures. Au besoin, combinez SeaTable avec un outil spécialisé.'
      box-position: [right!]
      items:
      - headline: Alternative à Excel avec formulaire
        text: 'Avec Excel, vous recevez les commandes par e-mail et les recopiez à la main dans une liste. Avec SeaTable, elles arrivent par formulaire web directement dans la table, et prix et fournisseurs se complètent seuls. Plus d’informations sur notre page [alternative à Excel]({{< relref "pages/landing-pages/alternatives/excel-alternative" >}}).'
      - headline: Plus souple qu’un outil spécialisé
        text: 'Vous reproduisez vos propres processus d’achat : vos champs, vues et automatisations plutôt que des écrans figés. Une solution spécialisée se justifie surtout pour de gros volumes, des catalogues punchout et une intégration ERP poussée. Pour les achats directs, voyez notre modèle [chaîne d’approvisionnement]({{< relref "templates/operations/supply-chain-management" >}}).'
      - headline: RGPD et hébergement en Europe
        text: 'Les données de commande et de fournisseurs contiennent des noms, des coordonnées et des conditions tarifaires. SeaTable Cloud et l’IA intégrée fonctionnent sur des serveurs en Allemagne, conformément au RGPD. Vous pouvez aussi auto-héberger SeaTable gratuitement.'
      - headline: Connexion sécurisée par 2FA et SSO
        text: 'L’authentification à deux facteurs, que l’administrateur peut rendre obligatoire pour tous, protège chaque compte en plus du mot de passe. Avec l’authentification unique (SSO) de l’offre Enterprise, vos collaborateurs se connectent avec leur compte d’entreprise, et les accès se retirent de façon centralisée.'

    - name: "faq"
      weight: 20
      title: 'Questions fréquentes : optimiser les achats indirects avec le modèle'
      subtitle:
      items:
      - q: "Existe-t-il un modèle gratuit pour les achats indirects ?"
        a: 'Oui, le modèle achats indirects de SeaTable est gratuit. Avec un compte gratuit, vous copiez le modèle et pouvez optimiser les achats indirects tout de suite. Les vues partagées individuellement avec chaque collaborateur sont disponibles dès l’offre Plus, le SSO avec l’offre Enterprise.'
      - q: "Comment les achats et les autres services collaborent-ils dans le modèle ?"
        a: 'Demandeurs, acheteurs et contrôle de gestion travaillent dans la même base SeaTable et optimisent ensemble les achats indirects. Les collaborateurs commandent par formulaire web, les automatisations répartissent les commandes entre les responsables, et chacun ne voit dans sa vue que ce qui le concerne.'
      - q: "Comment organiser les achats indirects sans service achats ?"
        a: 'Dans les petites entreprises, ce sont souvent les services généraux qui organisent les achats indirects. Avec le modèle SeaTable, vous créez une fois un catalogue d’articles standard et de fournisseurs, puis tous les collègues commandent via un formulaire. Chaque commande part chez le fournisseur en un clic.'
      - q: "Le modèle aide-t-il à limiter les achats sauvages ?"
        a: 'En partie. Le modèle crée un circuit de commande clair : les collaborateurs choisissent dans le catalogue et commandent par formulaire, et chaque commande est documentée. SeaTable ne peut pas empêcher techniquement les achats hors circuit : il faut aussi une politique achats claire.'
      - q: "Puis-je analyser les dépenses et les commandes avec le modèle ?"
        a: 'Le modèle fournit les données de base : chaque commande contient produit, catégorie, prix, quantité, service et fournisseur. Il ne propose pas d’analyses prêtes à l’emploi, mais vous pouvez ajouter vos propres vues. Importez les données fournisseurs de la comptabilité dans une table supplémentaire.'
      - q: "Peut-on ajouter une validation par le responsable du budget ?"
        a: 'Oui, ajoutez dans la table « Orders » une colonne de validation et une automatisation qui prévient le responsable pour toute nouvelle commande au-delà d’un certain montant. Un circuit de validation à plusieurs niveaux avec contrôle budgétaire n’est pas inclus, mais se construit pas à pas.'
      - q: "Puis-je importer un catalogue produits existant depuis Excel ?"
        a: 'Oui, importez votre liste d’articles avec prix et références sous forme de fichier Excel ou CSV dans la table « Catalogue », puis reliez les produits à leurs fournisseurs. Vous trouverez la marche à suivre dans notre [centre d’aide]({{< relref "help/startseite/import-von-daten/import-von-excel-dateien-in-seatable" >}}).'
      - q: "Puis-je connecter mes processus d’achat à d’autres outils ?"
        a: 'Oui, pour organiser vos processus d’achat et déléguer les tâches répétitives, reliez SeaTable via Make, n8n ou Zapier à la comptabilité, à un ERP ou à une messagerie d’équipe. L’API REST permet vos propres intégrations. Le modèle ne se connecte pas aux catalogues punchout.'
      - q: "Le modèle est en anglais. Puis-je le passer en français ?"
        a: 'Oui, vous renommez tables, colonnes et options en un clic, par exemple « Orders » en « Commandes », « Catalogue » en « Catalogue produits » ou « Suppliers » en « Fournisseurs ». Les liens entre les tables sont conservés, et l’interface de SeaTable est de toute façon disponible en français.'

---
