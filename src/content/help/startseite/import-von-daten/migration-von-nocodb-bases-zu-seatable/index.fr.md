---
title: 'Migration des bases NocoDB vers SeaTable'
date: 2026-11-19
lastmod: '2026-12-17'
categories:
    - 'import-von-daten'
author: 'bha'
url: '/fr/aide/migrer-bases-nocodb-seatable'
aliases:
    - '/fr/aide/migration-von-nocodb-bases-zu-seatable'
seo:
    title: 'Migrer une base NocoDB vers SeaTable avec un script'
    description: 'Transférez une base NocoDB vers SeaTable, liens, lookups et formules compris, grâce à un script Python de migration et à un script de vérification.'
---

Vous souhaitez transférer vos bases NocoDB vers SeaTable ? Avec le script de migration présenté dans cet article, vous pouvez transférer une base NocoDB vers SeaTable, **liens compris**, directement depuis l'éditeur de scripts de SeaTable. Des connaissances de base en Python sont utiles, mais pas indispensables.

Pour savoir en quoi SeaTable et NocoDB se distinguent au quotidien, consultez notre page [SeaTable, l'alternative à NocoDB]({{< relref "pages/landing-pages/alternatives/nocodb-alternative" >}}) et notre [comparatif de Baserow, NocoDB et SeaTable]({{< relref "pages/landing-pages/compare/baserow-nocodb-seatable" >}}).

## Comment migrer une base de NocoDB vers SeaTable à l'aide d'un script

Le script de migration lit votre base NocoDB via l'API NocoDB et recrée ses tableaux, colonnes, lignes, liens, lookups, rollups et formules dans une base SeaTable. Un second script compare ensuite NocoDB et SeaTable pour que vous puissiez vérifier que rien n'a été perdu en chemin.

Seuls quelques **détails manuels** sont nécessaires pour rendre les scripts opérationnels. Dans cet article, nous expliquons comment procéder. Les vues, les formulaires et les automatisations ne sont en revanche pas transférés : vous devrez les recréer vous-même après la migration.

{{< warning  type="warning" headline="Remarque importante"  text="Les deux scripts ne font que lire votre base NocoDB, sans jamais la modifier. Le script de migration est fonctionnel, mais encore bêta : il n'a été testé que sur une base de test, qui ne couvre probablement pas tous les cas. Les scripts sont fournis en l'état, sans aucune garantie, et vous les utilisez à vos propres risques. Vérifiez toujours vos données après la migration. En cas de problème, veuillez laisser un message sur le [forum SeaTable](https://forum.seatable.com/)." />}}

### 1\. Créer une base

Créez une [nouvelle base]({{< relref "help/startseite/bases/eine-neue-base-erstellen" >}}) dans SeaTable. Le nom de la base SeaTable ne doit pas nécessairement correspondre au nom de la base NocoDB à importer. Vous pouvez choisir librement le nom.

### 2\. Insérer le script

Dans la nouvelle base, ouvrez la [barre latérale des scripts]({{< relref "help/skripte/allgemein/anlegen-und-loeschen-eines-skriptes" >}}) en cliquant sur l'icône des scripts {{< seatable-icon icon="dtable-icon-script" >}} dans l'en-tête de la base, en haut à droite. Sélectionnez ensuite **Ajouter un script**. Le script de migration est écrit dans le langage de programmation Python. Par conséquent, sélectionnez **Python**.

Cliquez maintenant sur **Copier le script**, puis collez le script dans la fenêtre gauche de l'éditeur de scripts :

{{< code-file file="nocodb_to_seatable_editor.py" >}}

Vous n'avez pas besoin de lire tout le code : seule la section **CONFIGURATION**, au début du script, est à modifier. Les **commentaires dans le code** expliquent chaque paramètre. Les commentaires sont toutes les lignes précédées d'un signe dièse ('#'). Ces lignes ne sont pas prises en compte lors de l'exécution du script, ce qui signifie que vous pouvez modifier, supprimer ou ajouter des commentaires sans influencer le fonctionnement du script.

Contrairement aux commentaires, les **indentations dans le code** sont très importantes lors de l'exécution du script. Ne les modifiez pas.

Vous n'avez pas besoin de saisir de jeton API SeaTable : lorsque le script s'exécute dans l'éditeur de scripts, il utilise automatiquement la base dans laquelle il est enregistré.

### 3\. Saisir le jeton API NocoDB et l'ID de la base

Renseignez les paramètres suivants au début de la section CONFIGURATION. Les valeurs doivent être placées entre guillemets simples.

- `NOCODB_TOKEN` : un **jeton API** de votre compte NocoDB. Dans NocoDB, ouvrez le menu du compte, sélectionnez **Account settings** puis **Tokens** pour en créer un.
- `NOCODB_BASE_ID` : l'**ID de la base NocoDB** que vous souhaitez migrer. Ouvrez la base dans NocoDB : l'ID est la partie de l'URL qui commence par un « p », par exemple `https://app.nocodb.com/#/wxxxxxxx/pxxxxxxxxxxxxxx/...`.
- `NOCODB_URL` : conservez `https://app.nocodb.com` si vous utilisez NocoDB Cloud. Si vous utilisez un autre serveur NocoDB, saisissez son URL.

Voilà à quoi cela devrait ressembler, vos valeurs étant bien sûr différentes :

```
NOCODB_URL = 'https://app.nocodb.com'
NOCODB_TOKEN = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
NOCODB_BASE_ID = 'pxxxxxxxxxxxxxx'
```

### 4\. Ajuster les options (facultatif)

Les autres paramètres de la section CONFIGURATION sont facultatifs. Leurs valeurs par défaut conviennent à la plupart des bases.

| **Paramètre** | **Valeur par défaut** | **Effet** |
| ------------- | --------------------- | --------- |
| `SIMULATION` | `True` | `True` : le script se contente de lire NocoDB et journalise ce qu'il ferait, sans rien modifier dans SeaTable. `False` : le script effectue la migration. |
| `ONLY_TABLES` | `None` | Noms des tableaux à migrer, par exemple `['Customers', 'Orders']`. `None` migre tous les tableaux. Les liens vers des tableaux non migrés sont ignorés. |
| `TABLE_PREFIX` | `''` | Préfixe ajouté au nom des tableaux créés dans SeaTable, par exemple `'NocoDB - '`. |
| `ID_COLUMN` | `'NocoDB ID'` | Nom d'une colonne qui conserve l'ID de chaque enregistrement NocoDB, pour que vous puissiez retrouver l'origine de chaque ligne dans NocoDB. `None` ne crée pas cette colonne. |
| `IMPORT_ATTACHMENTS` | `True` | `True` : les fichiers des colonnes de pièces jointes sont téléchargés depuis NocoDB, puis chargés dans SeaTable. `False` : les colonnes de pièces jointes sont créées, mais restent vides. |
| `PERCENT_AS_FRACTION` | `True` | NocoDB enregistre 50 pour 50 %, alors que SeaTable attend 0,5. `True` convertit les valeurs. |
| `PREFER_LINK_FORMULA` | `True` | `True` : les lookups et les rollups sont créés comme [colonnes Formule pour les liens]({{< relref "help/base-editor/spaltentypen/die-spalte-formel-fuer-verknuepfungen" >}}). `False` : ils sont créés comme [colonnes de formules]({{< relref "help/base-editor/spaltentypen/die-formel-spalte" >}}). |
| `NOCODB_MAX_REQUESTS_PER_SECOND` | `4` | NocoDB Cloud autorise 5 requêtes API par seconde : conservez une valeur inférieure. |

En excluant les pièces jointes (`IMPORT_ATTACHMENTS = False`), vous pouvez réduire considérablement le temps d'exécution du script. C'est particulièrement utile pour un test de migration.

### 5\. Exécuter le script en mode simulation

Exécutez toujours le script d'abord avec `SIMULATION = True`. Dans ce mode, le script lit toute la base NocoDB, mais ne modifie rien dans SeaTable.

Exécutez maintenant le script en cliquant sur **Exécuter le script**. Pendant l'exécution, vous voyez sur le côté droit de l'éditeur les étapes effectuées : les tableaux, colonnes, lignes et liens qui seraient créés. À la fin, un **rapport** liste tout ce qui demande votre attention, par exemple des formules à vérifier ou des colonnes qui ne peuvent pas être importées.

{{< warning  headline="Remarque importante"  text="Ne fermez pas la fenêtre pendant l'exécution du script, sinon le processus sera interrompu. Vous saurez que le script est terminé lorsqu'un résultat s'affichera dans le panneau de droite." />}}

### 6\. Vérifier la simulation

Vérifiez maintenant dans le journal que

- tous les tableaux et toutes les colonnes sont présents,
- les types de colonnes sont corrects et
- les liens entre les tableaux sont corrects.

Comme les types de colonnes de NocoDB et de SeaTable ne se correspondent pas toujours exactement, certains types de colonnes de la base SeaTable seront différents de ceux de la base NocoDB. Le tableau suivant montre comment les types de colonnes de NocoDB sont transférés dans SeaTable.

| **Type de colonne NocoDB** | **Type de colonne SeaTable à l'importation** |
| -------------------------- | -------------------------------------------- |
| Attachment | Fichier |
| AutoNumber | Nombre |
| Barcode | – |
| Button | – |
| Checkbox | Case à cocher |
| Count | – |
| CreatedBy | Texte (adresse e-mail) |
| CreatedTime | Date (avec l'heure) |
| Currency | Nombre (format monétaire) |
| Date | Date |
| DateTime | Date (avec l'heure) |
| Decimal | Nombre (mêmes décimales) |
| Duration | Durée |
| Email | E-mail |
| Formula | Formule (traduite) |
| GeoData | Texte |
| JSON | Texte mis en forme |
| LastModifiedBy | Texte (adresse e-mail) |
| LastModifiedTime | Date (avec l'heure) |
| Links | Lien vers d'autres entrées |
| LongText | Texte mis en forme |
| Lookup | Formule pour les liens (lookup) |
| MultiSelect | Sélection multiple (avec options et couleurs) |
| Number | Nombre |
| Percent | Nombre (format pourcentage) |
| PhoneNumber | Texte |
| QrCode | – |
| Rating | Classement (même maximum et même couleur ; les cercles NocoDB deviennent des étoiles) |
| Rollup | Formule pour les liens (rollup) |
| SingleLineText | Texte |
| SingleSelect | Sélection unique (avec options et couleurs) |
| Time | Texte |
| URL | URL |
| User | Texte (adresse e-mail) |
| Year | Nombre |

Les colonnes de formules et les types de colonnes NocoDB Lookup et Rollup jouent un rôle particulier :

- Les **formules** sont traduites automatiquement en formules SeaTable. Certaines fonctions NocoDB n'ont toutefois pas d'équivalent exact dans SeaTable. Chaque formule est donc listée dans le rapport pour que vous puissiez la vérifier.
- Les **lookups et rollups** sont créés comme colonnes Formule pour les liens. Si SeaTable refuse une telle colonne, le script crée une colonne de formule à la place et le signale dans le rapport.
- Si une colonne calculée ne peut pas du tout être recréée, par exemple à cause d'une fonction de rollup non prise en charge, ses **valeurs sont importées comme valeurs statiques** (nombres ou texte). Ces colonnes sont elles aussi listées dans le rapport.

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
== Reading NocoDB
Customers: 7 columns
4 records
Products: 8 columns
5 records
Orders: 12 columns
5 records
Order Items: 7 columns
9 records
links Orders.Customer -> Customers
links Order Items.Product -> Products
links Order Items.Order -> Orders
== Creating tables
Customers
Products
Orders
Order Items
== Inserting rows
Customers: 4 rows
Products: 5 rows
Orders: 5 rows
Order Items: 9 rows
== Links
Orders.Customer <-> Customers (mo): 5 linked rows
Order Items.Product <-> Products (mo): 9 linked rows
Order Items.Order <-> Orders (mo): 9 linked rows
== Computed columns
Orders.Customer Email: link-formula (lookup)
Order Items.Product SKU: link-formula (lookup)
! Order Items.Line Total: formula to be checked → round({Quantity} * {Unit Price}, 2)
Orders.Order Total: link-formula (rollup)
== Report
- Order Items.Line Total: formula to be checked → round({Quantity} * {Unit Price}, 2)
```

Les lignes qui commencent par un point d'exclamation (`!`) signalent des colonnes qui demandent votre attention. Elles sont toutes reprises dans le rapport final.

Si le script s'arrête parce que des tableaux portant les mêmes noms existent déjà dans la base, supprimez ces tableaux ou définissez un `TABLE_PREFIX`. Si vous n'êtes pas satisfait du résultat final, [supprimez les tableaux]({{< relref "help/base-editor/tabellen/loeschen-einer-tabelle-aus-einer-base" >}}) créés par le script et recommencez à partir de l'étape 4.

### 8\. Vérifier le résultat

Pour vous assurer que toutes les données ont été transférées correctement, un second script compare la base NocoDB avec la base SeaTable. Comme le script de migration, il se contente de lire les données : il ne modifie rien, ni dans NocoDB, ni dans SeaTable.

Pour chaque tableau importé, le script de vérification compare

- le nombre de lignes (lignes manquantes et lignes en trop),
- chaque colonne simple, valeur par valeur (nombres, dates, sélections, cases à cocher, textes, pièces jointes…),
- les liens : les enregistrements liés exacts du côté « many to one », le nombre de liens de l'autre côté,
- les colonnes calculées (formules, lookups, rollups) : la valeur calculée par SeaTable et celle calculée par NocoDB. C'est ce contrôle qui détecte les formules mal traduites, les décalages de fuseau horaire et les conversions de pourcentages erronées.

Ajoutez un second script Python à la base et collez-y le script suivant :

{{< code-file file="verify_migration_editor.py" >}}

Renseignez `NOCODB_URL`, `NOCODB_TOKEN` et `NOCODB_BASE_ID` comme à l'étape 3. Si vous avez modifié `ONLY_TABLES`, `TABLE_PREFIX`, `ID_COLUMN` ou `PERCENT_AS_FRACTION` dans le script de migration, utilisez ici **les mêmes valeurs**. Cliquez ensuite sur **Exécuter le script**.

Pour chaque tableau, le journal affiche `ok` pour chaque colonne sans différence et `!!` pour chaque colonne présentant des différences, avec quelques exemples. Un résumé final liste tous les problèmes trouvés. Les formats d'affichage (devise, pourcentage, format de date) ne sont pas vérifiés.

Voici à quoi ressemble le journal d'une vérification réussie (raccourci) :

```
== Reading NocoDB
4 table(s), 23 record(s)
== Customers
rows: NocoDB 4, SeaTable 4, matched 4
== Products
rows: NocoDB 5, SeaTable 5, matched 5
== Orders
rows: NocoDB 5, SeaTable 5, matched 5
== Order Items
rows: NocoDB 9, SeaTable 9, matched 9
== Customers: columns
ok Customer Name (SingleLineText -> text)
ok Email (Email -> email)
ok Joined On (Date -> date)
ok Orders (LinkToAnotherRecord -> link)
== Products: columns
ok Product Name (SingleLineText -> text)
ok Unit Price (Currency -> number)
ok Product Image (Attachment -> file)
ok Order Items (LinkToAnotherRecord -> link)
== Orders: columns
ok Order Number (SingleLineText -> text)
ok Ordered At (DateTime -> date)
ok Customer (LinkToAnotherRecord -> link)
ok Order Items (LinkToAnotherRecord -> link)
ok Customer Email (Lookup -> link-formula)
ok Order Total (Rollup -> link-formula)
== Order Items: columns
ok Quantity (Number -> number)
ok Unit Price (Currency -> number)
ok Order (LinkToAnotherRecord -> link)
ok Product (LinkToAnotherRecord -> link)
ok Product SKU (Lookup -> link-formula)
ok Line Total (Formula -> formula)
== Summary
4 table(s), 34 column(s) checked
No difference found.
Not checked: display formats (currency, percent, date format), views, column order.
```

### 9\. Terminer la migration

Le script de migration a transféré les données, mais votre base n'est pas encore prête à l'emploi. **Prévoyez suffisamment de temps pour cette étape** : si votre base est conséquente, recréer toutes les vues, tous les formulaires et toutes les automatisations représente un travail important.

D'une part, vérifiez les formules et les colonnes listées dans le rapport du script de migration, ainsi que les différences trouvées par le script de vérification.

D'autre part, vous devez recréer vous-même les éléments suivants, car ils ne sont pas transférés depuis la base NocoDB :

- les vues, avec leurs filtres, tris et colonnes masquées,
- les formulaires,
- les automatisations, webhooks, scripts et extensions,
- les collaborateurs et les autorisations,
- les commentaires et l'historique des enregistrements,
- les valeurs par défaut et les règles de validation,
- l'ordre des colonnes.

Les lignes reçoivent une nouvelle date de création dans SeaTable. Si vos tableaux NocoDB contiennent des colonnes CreatedTime ou LastModifiedTime, leurs valeurs sont importées comme des colonnes de dates ordinaires.

Enfin, **supprimez le jeton API NocoDB des deux scripts** : les collaborateurs de la base peuvent lire les scripts qui y sont enregistrés. Si vous n'avez plus besoin de la colonne `NocoDB ID`, vous pouvez la supprimer.

## Section FAQ

{{< faq "Le script modifie-t-il des données dans ma base NocoDB ?" >}}Non. Les deux scripts se contentent de lire votre base NocoDB. Les données de la base NocoDB ne sont pas modifiées.
{{< /faq >}}

{{< faq "Comment réagir aux messages d'erreur ?" >}}Un message d'erreur lors de la première exécution n'est pas du tout improbable. Il y a suffisamment de raisons pour cela, par exemple un jeton erroné, un ID de base incorrect, un guillemet manquant ou une indentation incorrecte. Une seule erreur peut entraîner l'arrêt de l'exécution du script.  
Si vous recevez un message d'erreur, ce n'est en principe pas un problème. Aucune donnée ne peut être perdue dans NocoDB. Procédez comme suit pour trouver la cause de l'erreur :

- Dans la plupart des cas, le message d'erreur vous donne une indication sur l'endroit où se trouve l'erreur. Suivez-la, corrigez les paramètres saisis et exécutez à nouveau le script.
- Si la migration a été interrompue, supprimez les tableaux déjà créés par le script (ou définissez un autre `TABLE_PREFIX`) avant de l'exécuter à nouveau.
- Si le message d'erreur est incompréhensible, vérifiez que toutes les données saisies sont correctes et essayez à nouveau.
- Si aucun de ces conseils ne vous aide, demandez de l'aide sur le [forum SeaTable](https://forum.seatable.com/).

> **Remarque importante** : veuillez supprimer le jeton API NocoDB et l'ID de base avant de poster des captures d'écran ou des scripts sur le forum.

{{< /faq >}}

{{< faq "Est-il possible de migrer des bases NocoDB de n'importe quelle taille ?" >}}En principe, oui. La procédure présentée dans cet article avec l'éditeur Python intégré est toutefois soumise à une limite maximale d'exécution de 15 minutes, ce qui signifie que les scripts qui s'exécutent pendant plus de 15 minutes sont interrompus. Cette limite peut jouer un rôle pour les bases comportant beaucoup d'enregistrements ou de nombreux fichiers joints. Dans ce cas, vous pouvez réduire la durée d'exécution en excluant les pièces jointes (`IMPORT_ATTACHMENTS = False`). Sinon, lancez le script depuis un environnement Python externe, par exemple un IDE installé sur votre ordinateur : la durée d'exécution n'y est pas limitée. Dans ce cas, installez les bibliothèques `seatable-api` et `requests`, puis saisissez dans `SEATABLE_API_TOKEN` un [jeton API]({{< relref "help/integrationen/seatable-api/erzeugen-eines-api-tokens" >}}) de la base SeaTable disposant des autorisations de lecture et d'écriture. Si vous n'utilisez pas SeaTable Cloud, saisissez aussi l'URL de votre serveur dans `SEATABLE_SERVER_URL`.
{{< /faq >}}

{{< faq "Est-il possible d'importer des tableaux dans une base existante ?" >}}Oui. Le script n'exige pas qu'une base soit vide, mais il s'arrête si un tableau portant le même nom qu'un tableau NocoDB existe déjà. Dans ce cas, utilisez le paramètre `TABLE_PREFIX`. Une nouvelle base vide reste toutefois le choix le plus sûr.
{{< /faq >}}

{{< faq "Puis-je migrer une base depuis un serveur NocoDB auto-hébergé ?" >}}Oui. Saisissez l'URL de votre serveur NocoDB dans `NOCODB_URL`. Le script utilise la version 2 de l'API NocoDB.
{{< /faq >}}
