---
title: 'Airtable : limites d’enregistrements en 2026 – que faire quand votre base est pleine et vers quel outil passer'
description: 'Airtable limite le nombre d’enregistrements par base : 1 000 en Free, 50 000 en Team, 125 000 en Business. Ce qui se passe à la limite, vos options et quelle alternative n’a aucune limite de lignes.'
date: 2026-12-08
lastmod: 2026-12-08
author: 'cdb'
url: '/fr/limites-enregistrements-airtable'
color: '#c7bfff'
categories:
    - 'best-practice'
tags:
    - 'Outils & plugins'
    - 'Quand Excel ne suffit plus'
seo:
    title: 'Airtable : limites d’enregistrements 2026, options et alternatives'
    description: 'Limites d’enregistrements Airtable par formule, ce qui se passe quand la base est pleine, cinq solutions et comment SeaTable Big Data supprime la limite de lignes. Avec sources.'
register:
   show: true
---

**État : 8 décembre 2026.** Nous avons vérifié toutes les limites et tous les prix sur les sites officiels des éditeurs le 8 décembre 2026. Les sources sont indiquées à la fin de cet article.

> **À propos de cet article :** Nous sommes l'éditeur de SeaTable. Nous expliquons les limites d'Airtable et toutes vos options, y compris celles qui ne passent pas par SeaTable.

Airtable limite le nombre d'enregistrements par base, et cette limite compte ensemble toutes les tables de la base. Une fois la limite atteinte, vous ne pouvez plus ajouter d'enregistrements ni de pièces jointes. Vos données existantes sont conservées, mais votre base ne peut plus grandir. Cet article présente les limites de chaque formule, ce que vous pouvez faire et quels outils accueillent davantage de données.

## En bref

- **Les limites d'Airtable :** 1 000 enregistrements par base en Free, 50 000 en Team, 125 000 en Business. Au-delà, seule la formule Enterprise Scale avec HyperDB, à un prix sur demande.
- **Si vous atteignez régulièrement ces limites, passez à SeaTable.** SeaTable fonctionne comme Airtable, coûte 14 € au lieu de 45 $ par utilisateur pour davantage de capacité et supprime la limite de lignes : avec le stockage Big Data de la formule Enterprise, une base contient des millions de lignes. Vous importez vos bases Airtable en quelques clics.
- **Autres options :** Baserow, NocoDB et Teable relèvent la limite à un million de lignes par espace de travail ou par espace. Archiver les anciens enregistrements ou diviser la base permet de gagner du temps sur Airtable.

## Les limites d'Airtable par formule

| | Free | Team | Business | Enterprise Scale |
|---|---|---|---|---|
| Enregistrements par base | 1 000 | 50 000 | 125 000 | non publié |
| Pièces jointes par base | 1 Go | 20 Go | 100 Go | non publié |
| Appels API par mois | 1 000 par espace de travail | 100 000 par espace de travail | illimités | non publié |
| Exécutions d'automatisations par mois | 100 | 25 000 | 100 000 | non publié |
| Prix par utilisateur et par mois (paiement annuel) | 0 $ | 20 $ | 45 $ | sur demande |

La limite d'enregistrements s'applique par base, et non par table. Une base comptant cinq tables de 10 000 enregistrements chacune a atteint la limite de la formule Team.

**HyperDB pour les très grands volumes de données :** Avec la formule Enterprise Scale, Airtable propose HyperDB, une couche de stockage en dehors de la base pouvant contenir jusqu'à 100 millions d'enregistrements par table. Les données de systèmes comme Snowflake ou Databricks y sont synchronisées et peuvent ensuite être intégrées dans des bases. HyperDB a des limites nettes : les modifications effectuées dans une base ne sont pas resynchronisées, les tables HyperDB ne prennent en charge que quelques types de champs (texte, nombre, date, sélection unique), Enterprise Scale inclut cinq tables HyperDB par organisation, et HyperDB n'est pas disponible avec la résidence des données en Europe.

## Que se passe-t-il quand vous atteignez la limite ?

Vous ne pouvez plus ajouter d'enregistrements ni téléverser de pièces jointes dans la base. Airtable ne supprime aucune donnée. Les automatisations et intégrations qui créent de nouveaux enregistrements échouent, ce que l'on remarque souvent seulement lorsqu'un import ou un formulaire cesse de fonctionner.

## Cinq solutions avant de changer d'outil

1. **Archiver les anciens enregistrements.** Exportez au format CSV les enregistrements avec lesquels vous ne travaillez plus, ou déplacez-les dans une base d'archive séparée. La base active reste ainsi petite, mais les données archivées ne sont plus liées au reste.
2. **Diviser la base.** Répartissez les données par année, région ou équipe dans plusieurs bases et reliez-les avec Airtable Sync. Cela fonctionne, mais les rapports portant sur l'ensemble des données deviennent plus compliqués.
3. **Passer à Business.** 125 000 au lieu de 50 000 enregistrements par base, pour 45 $ au lieu de 20 $ par utilisateur et par mois.
4. **Enterprise Scale avec HyperDB.** Pour les très grands volumes de données synchronisés depuis des entrepôts de données, à un prix sur demande.
5. **Passer à un outil avec des limites plus élevées ou sans limite.** Voir le comparatif ci-dessous.

## Les alternatives à Airtable et leurs limites d'enregistrements

La plupart des alternatives repoussent la limite plus haut. SeaTable la supprime : avec le stockage Big Data, une base peut contenir un nombre illimité de lignes dans la formule Enterprise standard.

| Outil | Limite la plus élevée dans le cloud | Formule et prix par utilisateur et par mois (annuel) | À quoi s'applique la limite | Auto-hébergement |
|---|---|---|---|---|
| **SeaTable** | **illimitée** avec Big Data ; 100 000 lignes par base dans les vues normales | Enterprise, 14 € | par base ; aucune limite par équipe | oui |
| Baserow | 1 000 000 de lignes | Enterprise, sur demande | par espace de travail | oui, sans limite de lignes |
| NocoDB | 1 000 000 d'enregistrements | Scale, 45 $ | par espace de travail | oui, illimité |
| Teable | 1 000 000 de lignes | Business, 20 $ | par espace | oui |
| SmartSuite | 400 000 enregistrements | Enterprise, sur demande | par table (solution) | non |
| Grist | 150 000 enregistrements | Business, 24 $ | par document | oui |
| Airtable | 125 000 enregistrements ; HyperDB jusqu'à 100 millions | Business, 45 $ ; HyperDB uniquement avec Enterprise Scale | par base | non |

Dans les formules gratuites, les limites sont les suivantes : SeaTable 10 000 lignes et 25 utilisateurs, Grist 5 000 enregistrements par document, Baserow 3 000 lignes, NocoDB et Teable 1 000 chacun, Airtable 1 000 enregistrements par base. SmartSuite n'a pas de formule gratuite.

## Aucune limite de lignes avec SeaTable Big Data

Dans SeaTable, une base contient jusqu'à 100 000 lignes dans son stockage normal avec la formule Enterprise, et jusqu'à 200 000 avec SeaTable Dedicated. Le nombre de bases et le nombre total de lignes de votre équipe ne sont pas limités. Pour encore plus de données, vous activez le [stockage Big Data]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}) dans une base. À partir de là, la base peut contenir des millions de lignes.

**Comment cela fonctionne :**
- Les lignes sont créées comme d'habitude dans les vues normales, puis déplacées dans le stockage Big Data, soit manuellement, soit automatiquement grâce à une automatisation qui archive les lignes selon un calendrier.
- Dans une vue Big Data, vous filtrez, triez, regroupez et analysez toutes les lignes, y compris les lignes archivées.
- Si vous devez de nouveau travailler avec des lignes archivées, vous les replacez dans le stockage normal.

**Usages typiques :** historiques de commandes et de transactions, journaux et données de capteurs, archives de projets ou de tickets clôturés, et toutes les données qui doivent rester consultables sans être modifiées chaque jour.

**Les limitations à connaître.** Le stockage Big Data est conçu pour stocker et analyser de grands volumes de données, et non pour les modifier ensemble en temps réel ([toutes les limitations]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})) :
- Les modifications apportées aux lignes Big Data ne sont pas synchronisées en temps réel ; les autres utilisateurs les voient après avoir rechargé la page.
- Les vues Big Data ne peuvent pas être partagées.
- Les nouvelles lignes ne peuvent être créées que dans les vues normales.
- Les liens dans les lignes Big Data ne peuvent pas être modifiés.

**Ce qui aide aussi avec de grands volumes de données dans SeaTable :** des scripts Python et JavaScript pour les modifications et imports en masse, 50 000 appels API par utilisateur et par mois avec Enterprise, et la possibilité d'exploiter SeaTable sur vos propres serveurs.

**Passer d'Airtable à SeaTable :** Lors de la création d'une base, choisissez « Importer depuis Airtable » et saisissez l'ID de la base ainsi qu'un jeton d'accès personnel. Les tables, les lignes y compris les pièces jointes, et les vues sont transférées. Vous trouverez les détails dans le [guide de migration]({{< relref "help/startseite/import-von-daten/migration-von-airtable-bases-zu-seatable" >}}).

## Quand un autre outil est le meilleur choix

- **Vous avez besoin de plus de 100 000 lignes dans une seule table que de nombreuses personnes modifient en même temps :** Baserow Enterprise, NocoDB Scale ou Teable Business permettent jusqu'à un million de lignes avec une collaboration complète.
- **Vos données se trouvent déjà dans PostgreSQL ou MySQL :** NocoDB place une interface de type tableur directement au-dessus de votre base de données.
- **Vos grands volumes de données proviennent d'un entrepôt de données et vous utilisez déjà Airtable Enterprise Scale :** HyperDB peut être l'option la plus simple.

Un comparatif plus large des prix, de l'hébergement et des fonctionnalités se trouve dans notre article [Les 8 meilleures alternatives à Airtable]({{< relref "posts/airtable-alternativen" >}}).

{{< faq "Quelle est la limite d'enregistrements d'Airtable ?" >}}
1 000 enregistrements par base avec la formule Free, 50 000 avec Team et 125 000 avec Business (état : 8 décembre 2026). Airtable ne publie pas de chiffre pour Enterprise Scale. HyperDB, disponible uniquement avec Enterprise Scale, stocke jusqu'à 100 millions d'enregistrements par table en dehors de la base.
{{< /faq >}}

{{< faq "La limite s'applique-t-elle par table ou par base ?" >}}
Par base. Tous les enregistrements de toutes les tables d'une base comptent dans la limite.
{{< /faq >}}

{{< faq "Que se passe-t-il quand j'atteins la limite ?" >}}
Vous ne pouvez plus ajouter de nouveaux enregistrements ni de pièces jointes. Vos données existantes ne sont pas supprimées. Les formulaires, automatisations et intégrations qui créent des enregistrements cessent de fonctionner jusqu'à ce que vous libériez de la place ou passiez à une formule supérieure.
{{< /faq >}}

{{< faq "Quelle alternative à Airtable n'a pas de limite d'enregistrements ?" >}}
SeaTable. Avec le stockage Big Data de la formule Enterprise, une base peut contenir un nombre illimité de lignes. Jusqu'à 100 000 lignes par base sont modifiées dans les vues normales avec collaboration en temps réel ; au-delà, les lignes sont stockées, recherchées et analysées dans des vues Big Data. En auto-hébergement, Baserow et NocoDB n'ont pas non plus de limite de lignes.
{{< /faq >}}

{{< faq "Comment transférer une base Airtable pleine vers SeaTable ?" >}}
Utilisez « Importer depuis Airtable » lors de la création d'une base dans SeaTable. Vous avez besoin de l'ID de votre base Airtable et d'un jeton d'accès personnel. Toutes les tables, les lignes y compris les pièces jointes, les vues et la plupart des types de colonnes sont transférés. Les formules, automatisations et interfaces doivent être reconfigurées.
{{< /faq >}}

## Sources

Consultées le 8 décembre 2026.

- **Airtable :** [Formules Airtable](https://support.airtable.com/docs/airtable-plans), [Tarifs](https://airtable.com/pricing), [HyperDB](https://www.airtable.com/platform/hyperdb), [HyperDB dans Airtable](https://support.airtable.com/articles/3743959677-hyperdb-in-airtable)
- **Baserow :** [Tarifs](https://baserow.io/pricing)
- **NocoDB :** [Tarifs](https://nocodb.com/pricing)
- **Teable :** [Tarifs](https://teable.ai/pricing)
- **SmartSuite :** [Tarifs](https://www.smartsuite.com/pricing)
- **Grist :** [Tarifs](https://www.getgrist.com/pricing/)
- **SeaTable :** [Tarifs]({{< relref "pages/prices" >}}), [Big Data]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}), [Limitations de Big Data]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})

## Historique des modifications

- **8 décembre 2026 :** Première version.
