---
title: 'Migration des bases de données Baserow vers SeaTable'
date: 2026-12-17
lastmod: '2026-12-17'
categories:
    - 'import-von-daten'
author: 'bha'
url: '/fr/aide/migrer-bases-baserow-seatable'
aliases:
    - '/fr/aide/migration-von-baserow-bases-zu-seatable'
seo:
    title: 'Migrer une base de données Baserow vers SeaTable avec un script'
    description: 'Transférez une base de données Baserow vers SeaTable, liens, lookups et formules compris, grâce à un script Python de migration et à un script de vérification.'
---

Vous souhaitez transférer vos bases de données Baserow vers SeaTable ? Avec le script de migration présenté dans cet article, vous pouvez transférer une base de données Baserow vers SeaTable, **liens compris**, directement depuis l'éditeur de scripts de SeaTable. Des connaissances de base en Python sont utiles, mais pas indispensables.

Pour savoir en quoi SeaTable et Baserow se distinguent au quotidien, consultez notre page [SeaTable, l'alternative à Baserow]({{< relref "pages/landing-pages/alternatives/baserow-alternative" >}}) et notre [comparatif de Baserow, NocoDB et SeaTable]({{< relref "pages/landing-pages/compare/baserow-nocodb-seatable" >}}).

## Comment migrer une base de Baserow vers SeaTable à l'aide d'un script

Le script de migration lit votre base de données Baserow via l'API Baserow et recrée ses tableaux, colonnes, lignes, liens, lookups, rollups et formules dans une base SeaTable. Un second script compare ensuite Baserow et SeaTable pour que vous puissiez vérifier que rien n'a été perdu en chemin.

Seuls quelques **détails manuels** sont nécessaires pour rendre les scripts opérationnels. Dans cet article, nous expliquons comment procéder. Les vues, les formulaires et les automatisations ne sont en revanche pas transférés : vous devrez les recréer vous-même après la migration.

{{< warning  type="warning" headline="Remarque importante"  text="Les deux scripts ne font que lire votre base de données Baserow, sans jamais la modifier. Le script de migration est fonctionnel, mais encore bêta : il n'a été testé que sur une base de test, qui ne couvre probablement pas tous les cas. Les scripts sont fournis en l'état, sans aucune garantie, et vous les utilisez à vos propres risques. Vérifiez toujours vos données après la migration. En cas de problème, veuillez laisser un message sur le [forum SeaTable](https://forum.seatable.com/)." />}}

### 1\. Créer une base

Créez une [nouvelle base]({{< relref "help/startseite/bases/eine-neue-base-erstellen" >}}) dans SeaTable. Le nom de la base SeaTable ne doit pas nécessairement correspondre au nom de la base de données Baserow à importer. Vous pouvez choisir librement le nom.

### 2\. Insérer le script

Dans la nouvelle base, ouvrez la [barre latérale des scripts]({{< relref "help/skripte/allgemein/anlegen-und-loeschen-eines-skriptes" >}}) en cliquant sur l'icône des scripts {{< seatable-icon icon="dtable-icon-script" >}} dans l'en-tête de la base, en haut à droite. Sélectionnez ensuite **Ajouter un script**. Le script de migration est écrit dans le langage de programmation Python. Par conséquent, sélectionnez **Python**.

Cliquez maintenant sur **Copier le script**, puis collez le script dans la fenêtre gauche de l'éditeur de scripts :

{{< code-file file="baserow_to_seatable.py" >}}

Vous n'avez pas besoin de lire tout le code : seule la section **CONFIGURATION**, au début du script, est à modifier. Les **commentaires dans le code** expliquent chaque paramètre. Les commentaires sont toutes les lignes précédées d'un signe dièse ('#'). Ces lignes ne sont pas prises en compte lors de l'exécution du script, ce qui signifie que vous pouvez modifier, supprimer ou ajouter des commentaires sans influencer le fonctionnement du script.

Contrairement aux commentaires, les **indentations dans le code** sont très importantes lors de l'exécution du script. Ne les modifiez pas.

Vous n'avez pas besoin de saisir de jeton API SeaTable : lorsque le script s'exécute dans l'éditeur de scripts, il utilise automatiquement la base dans laquelle il est enregistré.

### 3\. Saisir le jeton Baserow et l'ID de la base de données

Renseignez les paramètres suivants au début de la section CONFIGURATION. Les valeurs doivent être placées entre guillemets simples.

- `BASEROW_TOKEN` : un **jeton de base de données** (*database token*) de votre compte Baserow. Dans Baserow, cliquez sur le nom de votre espace de travail en haut à gauche, sélectionnez **Settings** puis **Database tokens** pour en créer un. L'autorisation de **lecture** suffit. Copiez le jeton immédiatement, car Baserow ne l'affiche plus par la suite.
- `BASEROW_DATABASE_ID` : l'**ID de la base de données Baserow** que vous souhaitez migrer. Ouvrez un tableau de la base de données dans Baserow : l'ID est le nombre qui suit `/database/` dans l'URL, par exemple `123456` dans `https://baserow.io/database/123456/table/...`.
- `BASEROW_URL` : conservez `https://api.baserow.io` si vous utilisez Baserow Cloud. Si vous utilisez un autre serveur Baserow, saisissez son URL.

Voilà à quoi cela devrait ressembler, vos valeurs étant bien sûr différentes :

```
BASEROW_URL = 'https://api.baserow.io'
BASEROW_TOKEN = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
BASEROW_DATABASE_ID = '123456'
```

### 4\. Ajuster les options (facultatif)

Les autres paramètres de la section CONFIGURATION sont facultatifs. Leurs valeurs par défaut conviennent à la plupart des bases.

| **Paramètre** | **Valeur par défaut** | **Effet** |
| ------------- | --------------------- | --------- |
| `SIMULATION` | `True` | `True` : le script se contente de lire Baserow et journalise ce qu'il ferait, sans rien modifier dans SeaTable. `False` : le script effectue la migration. |
| `ONLY_TABLES` | `None` | Noms des tableaux à migrer, par exemple `['Customers', 'Orders']`. `None` migre tous les tableaux. Les liens vers des tableaux non migrés sont ignorés. |
| `TABLE_PREFIX` | `''` | Préfixe ajouté au nom des tableaux créés dans SeaTable, par exemple `'Baserow - '`. |
| `ID_COLUMN` | `'Baserow ID'` | Nom d'une colonne qui conserve l'ID de chaque ligne Baserow, pour que vous puissiez retrouver l'origine de chaque ligne dans Baserow. `None` ne crée pas cette colonne. |
| `IMPORT_FILES` | `True` | `True` : les fichiers des colonnes de fichiers sont téléchargés depuis Baserow, puis chargés dans SeaTable. `False` : les colonnes de fichiers sont créées, mais restent vides. |
| `PERCENT_AS_FRACTION` | `True` | Baserow enregistre 50 pour 50 %, alors que SeaTable attend 0,5. `True` convertit les valeurs. |
| `PREFER_LINK_FORMULA` | `True` | `True` : les lookups et les rollups sont créés comme [colonnes Formule pour les liens]({{< relref "help/base-editor/spaltentypen/die-spalte-formel-fuer-verknuepfungen" >}}). `False` : ils sont créés comme [colonnes de formules]({{< relref "help/base-editor/spaltentypen/die-formel-spalte" >}}). |

En excluant les fichiers (`IMPORT_FILES = False`), vous pouvez réduire considérablement le temps d'exécution du script. C'est particulièrement utile pour un test de migration.

### 5\. Exécuter le script en mode simulation

Exécutez toujours le script d'abord avec `SIMULATION = True`. Dans ce mode, le script lit toute la base de données Baserow, mais ne modifie rien dans SeaTable.

Exécutez maintenant le script en cliquant sur **Exécuter le script**. Pendant l'exécution, vous voyez sur le côté droit de l'éditeur les étapes effectuées : les tableaux, colonnes, lignes et liens qui seraient créés. À la fin, un **rapport** liste tout ce qui demande votre attention, par exemple des formules à vérifier ou des colonnes qui ne peuvent pas être importées.

{{< warning  headline="Remarque importante"  text="Ne fermez pas la fenêtre pendant l'exécution du script, sinon le processus sera interrompu. Vous saurez que le script est terminé lorsqu'un résultat s'affichera dans le panneau de droite." />}}

### 6\. Vérifier la simulation

Vérifiez maintenant dans le journal que

- tous les tableaux et toutes les colonnes sont présents,
- les types de colonnes sont corrects et
- les liens entre les tableaux sont corrects.

Comme les types de colonnes de Baserow et de SeaTable ne se correspondent pas toujours exactement, certains types de colonnes de la base SeaTable seront différents de ceux de la base de données Baserow. Le tableau suivant montre comment les types de colonnes de Baserow sont transférés dans SeaTable.

| **Type de colonne Baserow** | **Type de colonne SeaTable à l'importation** |
| -------------------------- | -------------------------------------------- |
| AI prompt | Texte mis en forme (valeurs statiques) |
| Autonumber | Nombre (valeurs statiques) |
| Boolean | Case à cocher |
| Button | – |
| Count | Formule pour les liens (nombre de liens) |
| Created by | Texte (noms) |
| Created on | Date (valeurs statiques) |
| Date | Date (avec l'heure le cas échéant) |
| Duration | Durée |
| Email | E-mail |
| File | Fichier |
| Formula | Formule (traduite) |
| Last modified | Date (valeurs statiques) |
| Last modified by | Texte (noms) |
| Link to table | Lien vers d'autres entrées |
| Long text | Texte mis en forme |
| Lookup | Formule pour les liens (lookup) |
| Multiple collaborators | Texte (noms) |
| Multiple select | Sélection multiple (avec options et couleurs) |
| Number | Nombre (mêmes décimales ; format monétaire, unité ou pourcentage) |
| Password | – |
| Phone number | Texte |
| Rating | Classement (même maximum) |
| Rollup | Formule pour les liens (rollup) |
| Single line text | Texte |
| Single select | Sélection unique (avec options et couleurs) |
| URL | URL |
| UUID | Texte |

Certaines colonnes jouent un rôle particulier :

- Les **formules** sont traduites automatiquement en formules SeaTable. Certaines fonctions Baserow n'ont toutefois pas d'équivalent exact dans SeaTable. Chaque formule est donc listée dans le rapport pour que vous puissiez la vérifier.
- Les **lookups, rollups et comptages** (Count) sont créés comme colonnes Formule pour les liens. Si SeaTable refuse une telle colonne, le script crée une colonne de formule à la place et le signale dans le rapport.
- Si une colonne calculée ne peut pas du tout être recréée, par exemple à cause d'une fonction de rollup non prise en charge, ses **valeurs sont importées comme valeurs statiques** (nombres ou texte). Ces colonnes sont elles aussi listées dans le rapport.
- Les **champs remplis automatiquement** (Autonumber, UUID, Created on, Last modified…) sont importés comme valeurs statiques : SeaTable ne les met pas à jour.
- Les **liens** ont toujours deux côtés dans SeaTable. Si un champ Baserow pointe vers un autre tableau sans champ associé dans celui-ci, SeaTable a tout de même besoin d'une seconde colonne de liens : le script l'ajoute et le signale dans le rapport.
- Les **noms de colonnes** contenant un point ou des accolades sont simplifiés, car ils seraient inutilisables dans les formules SeaTable. Le script le signale également dans le rapport.

Si quelque chose ne va pas, ajustez les paramètres de l'étape 4 et exécutez à nouveau la simulation. Vous pouvez exécuter la simulation aussi souvent que vous le souhaitez.

### 7\. Migrer la base

Si vous êtes satisfait du contrôle effectué à l'étape 6, la base peut être migrée.

Dans le script, remplacez `SIMULATION = True` par `SIMULATION = False` :

```
SIMULATION = False
```

Exécutez à nouveau le script en cliquant sur **Exécuter le script**. Vous pouvez à nouveau observer l'exécution du script sur le côté droit et voir les tableaux et les colonnes se créer en arrière-plan. Le script

1. crée les tableaux et les colonnes simples, puis insère les lignes,
2. crée les colonnes de liens et relie les lignes,
3. crée les colonnes calculées : formules, lookups et rollups.

{{< warning  headline="Remarque importante"  text="Ne fermez pas la fenêtre pendant l'exécution du script, sinon le processus sera interrompu." />}}

À la fin, lisez attentivement le rapport : il liste les colonnes et les formules que vous devez vérifier. Voici à quoi ressemble le journal d'une migration (raccourci) :

```
== Reading Baserow
Customers: 5 fields, 4 rows
Products: 7 fields, 5 rows
Orders: 10 fields, 5 rows
Order items: 6 fields, 9 rows
== Creating tables
Customers
Products
Orders
Order items
== Inserting rows
Customers: 4 rows
Products: 5 rows
Orders: 5 rows
Order items: 9 rows
== Links
Customers.Orders <-> Orders.Customer: 4 linked rows
Products.Order items <-> Order items.Product: 5 linked rows
Orders.Order items <-> Order items.Order: 5 linked rows
== Computed columns
Orders.Customer email: link-formula (lookup)
Orders.Items: link-formula (count_links)
Orders.Delivery days: formula → if(and(not(isempty("Ordered at")), not(isempty("Due date"))), rounddown(dateDif({Ordered at}, {Due date}, "S") / 86400))
Order items.SKU: link-formula (lookup)
Order items.Line total: formula → {Quantity} * rollup("Product", "Unit price", "sum")
Orders.Order total: link-formula (rollup)
== Report
- Orders.Delivery days: formula to be checked → if(and(not(isempty("Ordered at")), not(isempty("Due date"))), rounddown(dateDif({Ordered at}, {Due date}, "S") / 86400))
- Order items.Line total: formula to be checked → {Quantity} * rollup("Product", "Unit price", "sum")
```

Les lignes qui commencent par un point d'exclamation (`!`) signalent des colonnes qui demandent votre attention. Elles sont toutes reprises dans le rapport final.

Si le script s'arrête parce que des tableaux portant les mêmes noms existent déjà dans la base, supprimez ces tableaux ou définissez un `TABLE_PREFIX`. Si vous n'êtes pas satisfait du résultat final, [supprimez les tableaux]({{< relref "help/base-editor/tabellen/loeschen-einer-tabelle-aus-einer-base" >}}) créés par le script et recommencez à partir de l'étape 4.

### 8\. Vérifier le résultat

Pour vous assurer que toutes les données ont été transférées correctement, un second script compare la base de données Baserow avec la base SeaTable. Comme le script de migration, il se contente de lire les données : il ne modifie rien, ni dans Baserow, ni dans SeaTable.

Pour chaque tableau importé, le script de vérification compare

- le nombre de lignes (lignes manquantes et lignes en trop),
- chaque colonne simple, valeur par valeur (nombres, dates, sélections, cases à cocher, textes, fichiers…),
- les liens : les lignes liées exactes, des deux côtés de chaque relation,
- les colonnes calculées (formules, lookups, rollups, comptages) : la valeur calculée par SeaTable et celle calculée par Baserow. C'est ce contrôle qui détecte les formules mal traduites, les décalages de fuseau horaire et les conversions de pourcentages erronées.

Ajoutez un second script Python à la base et collez-y le script suivant :

{{< code-file file="verify_baserow_migration.py" >}}

Renseignez `BASEROW_URL`, `BASEROW_TOKEN` et `BASEROW_DATABASE_ID` comme à l'étape 3. Si vous avez modifié `ONLY_TABLES`, `TABLE_PREFIX`, `ID_COLUMN` ou `PERCENT_AS_FRACTION` dans le script de migration, utilisez ici **les mêmes valeurs**. Cliquez ensuite sur **Exécuter le script**.

Pour chaque tableau, le journal affiche `ok` pour chaque colonne sans différence et `!!` pour chaque colonne présentant des différences, avec quelques exemples. Un résumé final liste tous les problèmes trouvés. Les formats d'affichage (devise, pourcentage, format de date) ne sont pas vérifiés.

Voici à quoi ressemble le journal d'une vérification réussie (raccourci) :

```
== Reading Baserow
4 table(s), 23 row(s)
== Customers
rows: Baserow 4, SeaTable 4, matched 4
== Products
rows: Baserow 5, SeaTable 5, matched 5
== Orders
rows: Baserow 5, SeaTable 5, matched 5
== Order items
rows: Baserow 9, SeaTable 9, matched 9
== Customers: columns
ok  Name (text -> text)
ok  Email (email -> email)
ok  Phone (phone_number -> text)
ok  Joined on (date -> date)
ok  Orders (link_row -> link)
== Products: columns
ok  Product (text -> text)
ok  SKU (text -> text)
ok  Category (single_select -> single-select)
ok  Unit price (number -> number)
ok  VAT (number -> number)
ok  Picture (file -> file)
ok  Order items (link_row -> link)
== Orders: columns
ok  Order number (text -> text)
ok  Ordered at (date -> date)
ok  Due date (date -> date)
ok  Status (single_select -> single-select)
ok  Customer (link_row -> link)
ok  Order items (link_row -> link)
ok  Customer email (lookup -> link-formula)
ok  Items (count -> link-formula)
ok  Order total (rollup -> link-formula)
ok  Delivery days (formula -> formula)
== Order items: columns
ok  Item (text -> text)
ok  Quantity (number -> number)
ok  Order (link_row -> link)
ok  Product (link_row -> link)
ok  SKU (lookup -> link-formula)
ok  Line total (formula -> formula)
== Summary
4 table(s), 28 column(s) checked
No difference found.
Not checked: display formats (currency, percent, date format), views, column order.
```

### 9\. Terminer la migration

Le script de migration a transféré les données, mais votre base n'est pas encore prête à l'emploi. **Prévoyez suffisamment de temps pour cette étape** : si votre base est conséquente, recréer toutes les vues, tous les formulaires et toutes les automatisations représente un travail important.

D'une part, vérifiez les formules et les colonnes listées dans le rapport du script de migration, ainsi que les différences trouvées par le script de vérification.

D'autre part, vous devez recréer vous-même les éléments suivants, car ils ne sont pas transférés depuis la base de données Baserow :

- les vues, avec leurs filtres, tris et colonnes masquées,
- les formulaires,
- les automatisations, webhooks, applications et tableaux de bord,
- les collaborateurs et les autorisations,
- les commentaires et l'historique des enregistrements,
- les valeurs par défaut et les règles de validation,
- l'ordre des colonnes.

Les lignes reçoivent une nouvelle date de création dans SeaTable. Si vos tableaux Baserow contiennent des champs Created on ou Last modified, leurs valeurs sont importées comme des colonnes de dates ordinaires.

Enfin, **supprimez le jeton Baserow des deux scripts** : les collaborateurs de la base peuvent lire les scripts qui y sont enregistrés. Si vous n'avez plus besoin de la colonne `Baserow ID`, vous pouvez la supprimer.

## Section FAQ

{{< faq "Le script modifie-t-il des données dans ma base de données Baserow ?" >}}Non. Les deux scripts se contentent de lire votre base de données Baserow. Les données de la base de données Baserow ne sont pas modifiées.
{{< /faq >}}

{{< faq "Comment réagir aux messages d'erreur ?" >}}Un message d'erreur lors de la première exécution n'est pas du tout improbable. Il y a suffisamment de raisons pour cela, par exemple un jeton erroné, un ID de base de données incorrect, un guillemet manquant ou une indentation incorrecte. Une seule erreur peut entraîner l'arrêt de l'exécution du script.  
Si vous recevez un message d'erreur, ce n'est en principe pas un problème. Aucune donnée ne peut être perdue dans Baserow. Procédez comme suit pour trouver la cause de l'erreur :

- Dans la plupart des cas, le message d'erreur vous donne une indication sur l'endroit où se trouve l'erreur. Suivez-la, corrigez les paramètres saisis et exécutez à nouveau le script.
- Si la migration a été interrompue, supprimez les tableaux déjà créés par le script (ou définissez un autre `TABLE_PREFIX`) avant de l'exécuter à nouveau.
- Si le message d'erreur est incompréhensible, vérifiez que toutes les données saisies sont correctes et essayez à nouveau.
- Si aucun de ces conseils ne vous aide, demandez de l'aide sur le [forum SeaTable](https://forum.seatable.com/).

> **Remarque importante** : veuillez supprimer le jeton Baserow et l'ID de la base de données avant de poster des captures d'écran ou des scripts sur le forum.

{{< /faq >}}

{{< faq "Est-il possible de migrer des bases de données Baserow de n'importe quelle taille ?" >}}En principe, oui. La procédure présentée dans cet article avec l'éditeur Python intégré est toutefois soumise à une limite maximale d'exécution de 15 minutes, ce qui signifie que les scripts qui s'exécutent pendant plus de 15 minutes sont interrompus. Cette limite peut jouer un rôle pour les bases comportant beaucoup d'enregistrements ou de nombreux fichiers. Dans ce cas, vous pouvez réduire la durée d'exécution en excluant les fichiers (`IMPORT_FILES = False`). Sinon, lancez le script depuis un environnement Python externe, par exemple un IDE installé sur votre ordinateur : la durée d'exécution n'y est pas limitée. Dans ce cas, installez les bibliothèques `seatable-api` et `requests`, puis saisissez dans `SEATABLE_API_TOKEN` un [jeton API]({{< relref "help/integrationen/seatable-api/erzeugen-eines-api-tokens" >}}) de la base SeaTable disposant des autorisations de lecture et d'écriture. Si vous n'utilisez pas SeaTable Cloud, saisissez aussi l'URL de votre serveur dans `SEATABLE_SERVER_URL`.
{{< /faq >}}

{{< faq "Est-il possible d'importer des tableaux dans une base existante ?" >}}Oui. Le script n'exige pas qu'une base soit vide, mais il s'arrête si un tableau portant le même nom qu'un tableau Baserow existe déjà. Dans ce cas, utilisez le paramètre `TABLE_PREFIX`. Une nouvelle base vide reste toutefois le choix le plus sûr.
{{< /faq >}}

{{< faq "Puis-je migrer une base depuis un serveur Baserow auto-hébergé ?" >}}Oui. Saisissez l'URL de votre serveur Baserow dans `BASEROW_URL`. Ce serveur doit être accessible depuis votre serveur SeaTable, car c'est là que le script est exécuté. Si ce n'est pas le cas, exécutez le script localement sur un ordinateur qui a accès aux deux serveurs. Les scripts ont été testés avec Baserow 3.0.
{{< /faq >}}
