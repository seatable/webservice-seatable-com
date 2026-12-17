---
title: 'Migration from Baserow databases to SeaTable'
date: 2026-12-17
lastmod: '2026-12-17'
categories:
    - 'import-von-daten'
author: 'bha'
url: '/help/migrate-baserow-bases-to-seatable'
aliases:
    - '/help/migration-von-baserow-bases-zu-seatable'
seo:
    title: 'Migrate Baserow databases to SeaTable with a script'
    description: 'Learn how to transfer a Baserow database to SeaTable, links, lookups and formulas included, with a Python migration script and a verification script.'
---

You want to move your Baserow databases to SeaTable? With the migration script presented in this article, you can transfer a Baserow database to SeaTable, **links included**, directly from the SeaTable script editor. Basic Python knowledge is helpful, but not necessary.

To see how SeaTable and Baserow differ in everyday work, read our page [SeaTable as a Baserow alternative]({{< relref "pages/landing-pages/alternatives/baserow-alternative" >}}) and our [comparison of Baserow, NocoDB and SeaTable]({{< relref "pages/landing-pages/compare/baserow-nocodb-seatable" >}}).

## How to migrate a base from Baserow to SeaTable via script

The migration script reads your Baserow database through the Baserow API and recreates its tables, columns, rows, links, lookups, rollups and formulas in a SeaTable base. A second script then compares Baserow and SeaTable so you can check that nothing has been lost along the way.

Only a few **manual entries** are required to make the scripts ready for use. In this article, we explain how to do this. Views, forms and automations, however, are not transferred: you will have to recreate them yourself after the migration.

{{< warning  type="warning" headline="Important note"  text="Both scripts only read your Baserow database and never modify it. The migration script is functional, but still beta: it has only been tested on a test base, which probably does not cover every case. The scripts are provided as is, without any warranty, and you use them at your own risk. Always check your data after the migration. If you have any problems, please leave a post in the [SeaTable forum](https://forum.seatable.com/)." />}}

### 1\. Create base

Create a [new base]({{< relref "help/startseite/bases/eine-neue-base-erstellen" >}}) in SeaTable. The name of the SeaTable base does not have to be the same as the name of the Baserow database you want to import. You can choose the name freely.

### 2\. Insert script

In the new base, open the [script sidebar]({{< relref "help/skripte/allgemein/anlegen-und-loeschen-eines-skriptes" >}}) by clicking on the script icon {{< seatable-icon icon="dtable-icon-script" >}} in the base header at the top right. Then select **Add script**. The migration script is written in the Python programming language. Therefore, select **Python**.

Now click **Copy script** and paste the script into the left window of the script editor:

{{< code-file file="baserow_to_seatable.py" >}}

You don't need to read through the code: the only part you need to change is the **CONFIGURATION** section at the top of the script. The **comments in the code** explain each setting. Comments are all rows with a leading hash sign ('#'). These rows are not taken into account when the script is executed, i.e. you can change, delete or add comments without affecting the functionality of the script.

Unlike the comments, the **indentations in the code** are very important when running the script. Please do not change them.

You don't need to enter a SeaTable API token: when the script runs in the script editor, it automatically uses the base in which it is stored.

### 3\. Enter Baserow token and database ID

Fill in the following settings at the top of the CONFIGURATION section. The values must be enclosed in single quotation marks.

- `BASEROW_TOKEN`: a **database token** of your Baserow account. In Baserow, click on the name of your workspace at the top left, select **Settings** and then **Database tokens** to create one. The **read** permission is sufficient. Copy the token immediately, as Baserow does not show it again later.
- `BASEROW_DATABASE_ID`: the **ID of the Baserow database** you want to migrate. Open a table of the database in Baserow: the ID is the number after `/database/` in the URL, e.g. `123456` in `https://baserow.io/database/123456/table/...`.
- `BASEROW_URL`: keep `https://api.baserow.io` if you are using Baserow Cloud. If you are using a different Baserow server, enter its URL.

This is what it should look like, although your values will of course be different:

```
BASEROW_URL = 'https://api.baserow.io'
BASEROW_TOKEN = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
BASEROW_DATABASE_ID = '123456'
```

### 4\. Adjust the options (optional)

The other settings of the CONFIGURATION section are optional. Their default values are suitable for most bases.

| **Setting** | **Default value** | **Effect** |
| ----------- | ----------------- | ---------- |
| `SIMULATION` | `True` | `True`: the script only reads Baserow and logs what it would do, without changing anything in SeaTable. `False`: the script runs the migration. |
| `ONLY_TABLES` | `None` | Names of the tables to migrate, e.g. `['Customers', 'Orders']`. `None` migrates all tables. Links to tables that are not migrated are skipped. |
| `TABLE_PREFIX` | `''` | Prefix added to the names of the tables created in SeaTable, e.g. `'Baserow - '`. |
| `ID_COLUMN` | `'Baserow ID'` | Name of a column that keeps the ID of each Baserow row, so you can trace every row back to Baserow. `None` creates no such column. |
| `IMPORT_FILES` | `True` | `True`: the files of file columns are downloaded from Baserow and uploaded to SeaTable. `False`: the file columns are created, but stay empty. |
| `PERCENT_AS_FRACTION` | `True` | Baserow stores 50 for 50 %, while SeaTable expects 0.5. `True` converts the values. |
| `PREFER_LINK_FORMULA` | `True` | `True`: lookups and rollups are created as [link formula columns]({{< relref "help/base-editor/spaltentypen/die-spalte-formel-fuer-verknuepfungen" >}}). `False`: they are created as [formula columns]({{< relref "help/base-editor/spaltentypen/die-formel-spalte" >}}). |

Excluding files (`IMPORT_FILES = False`) can significantly reduce the runtime of the script. This is particularly useful for a migration test.

### 5\. Run the script in simulation mode

First, always run the script with `SIMULATION = True`. In this mode, the script reads the whole Baserow database, but does not change anything in SeaTable.

Now run the script by clicking **Run script**. During the execution you can see the executed steps on the right side in the editor: the tables, columns, rows and links that would be created. At the end, a **report** lists everything that needs your attention, e.g. formulas to be checked or columns that cannot be imported.

{{< warning  headline="Important note"  text="Do not close the window while the script is running, otherwise the process will be aborted. You will know that the script has ended when you see an output in the right-side panel." />}}

### 6\. Check the simulation

Now check in the log that

- all tables and all columns are listed,
- the column types are correct and
- the links between the tables are correct.

Since the column types of Baserow and SeaTable do not always match exactly, some column types in the SeaTable base will differ from those in the Baserow database. The following table shows how the column types in Baserow are transferred to SeaTable.

| **Baserow column type** | **Import to SeaTable column type** |
| ---------------------- | ---------------------------------- |
| AI prompt | Long text (static values) |
| Autonumber | Number (static values) |
| Boolean | Checkbox |
| Button | – |
| Count | Link formula (count) |
| Created by | Text (names) |
| Created on | Date (static values) |
| Date | Date (with time if applicable) |
| Duration | Duration |
| Email | Email |
| File | File |
| Formula | Formula (translated) |
| Last modified | Date (static values) |
| Last modified by | Text (names) |
| Link to table | Link to other records |
| Long text | Long text |
| Lookup | Link formula (lookup) |
| Multiple collaborators | Text (names) |
| Multiple select | Multiple select (with options and colors) |
| Number | Number (same decimals; currency, unit or percent format) |
| Password | – |
| Phone number | Text |
| Rating | Rating (same maximum) |
| Rollup | Link formula (rollup) |
| Single line text | Text |
| Single select | Single select (with options and colors) |
| URL | URL |
| UUID | Text |

Some columns play a special role:

- **Formulas** are translated automatically into SeaTable formulas. However, some Baserow functions have no exact SeaTable equivalent. Each formula is therefore listed in the report so that you can check it.
- **Lookups, rollups and counts** are created as link formula columns. If SeaTable rejects a link formula column, the script creates a formula column instead and mentions it in the report.
- If a computed column cannot be recreated at all, e.g. because of an unsupported rollup function, its **values are imported as static values** (numbers or text). These columns are listed in the report too.
- **Automatically filled fields** (Autonumber, UUID, Created on, Last modified…) are imported as static values: SeaTable does not update them.
- **Links** always have two sides in SeaTable. If a Baserow field links to another table without a related field there, SeaTable still needs a second link column: the script adds it and mentions it in the report.
- **Column names** containing a dot or curly brackets are simplified, because such names cannot be used in SeaTable formulas. The script also mentions this in the report.

If something is not correct, adjust the settings of step 4 and run the simulation again. You can run the simulation as often as you like.

### 7\. Migrate the base

If you are satisfied with the check in step 6, the base can be migrated.

In the script, change `SIMULATION = True` to `SIMULATION = False`:

```
SIMULATION = False
```

Run the script again by clicking **Run script**. Again you can watch the execution of the script on the right side and see the tables and columns being created in the background. The script

1. creates the tables and simple columns, then inserts the rows,
2. creates the link columns and links the rows,
3. creates the computed columns: formulas, lookups and rollups.

{{< warning  headline="Important note"  text="Do not close the window while the script is running, otherwise the process will be aborted." />}}

At the end, read the report carefully: it lists the columns and formulas you should check. This is what the log of a migration looks like (shortened):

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

Lines starting with an exclamation mark (`!`) point to columns that need your attention. They are all repeated in the report at the end.

If the script stops because tables with the same names already exist in the base, delete these tables or set a `TABLE_PREFIX`. If you are not satisfied with the final result, [delete the tables]({{< relref "help/base-editor/tabellen/loeschen-einer-tabelle-aus-einer-base" >}}) created by the script and start again at step 4.

### 8\. Check the result

To make sure that all data has been transferred correctly, a second script compares the Baserow database with the SeaTable base. Like the migration script, it only reads data: it changes nothing, neither in Baserow nor in SeaTable.

For every imported table, the verification script compares

- the number of rows (missing and extra rows),
- every simple column, value by value (numbers, dates, selects, checkboxes, texts, files…),
- the links: the exact linked rows, on both sides of each relation,
- the computed columns (formulas, lookups, rollups, counts): the value computed by SeaTable against the value computed by Baserow. This is the check that catches badly translated formulas, time zone shifts and wrong percentage conversions.

Add a second Python script to the base and paste the following script into it:

{{< code-file file="verify_baserow_migration.py" >}}

Fill in `BASEROW_URL`, `BASEROW_TOKEN` and `BASEROW_DATABASE_ID` as in step 3. If you changed `ONLY_TABLES`, `TABLE_PREFIX`, `ID_COLUMN` or `PERCENT_AS_FRACTION` in the migration script, use the **same values** here. Then click **Run script**.

For each table, the log shows `ok` for every column without difference and `!!` for every column with differences, with a few examples. A summary at the end lists all problems found. Display formats (currency, percent, date format) are not checked.

This is what the log of a successful check looks like (shortened):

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

### 9\. Complete migration

The migration script has transferred the data, but your base is not ready for use yet. **Allow enough time for this step**: if your base is large, recreating all the views, forms and automations is a considerable amount of work.

Firstly, check the formulas and columns listed in the report of the migration script and the differences found by the verification script.

Secondly, you must recreate the following elements yourself, as they are not transferred from the Baserow database:

- views, with their filters, sorts and hidden columns,
- forms,
- automations, webhooks, applications and dashboards,
- collaborators and permissions,
- comments and record history,
- default values and validation rules,
- the column order.

The rows get a new creation date in SeaTable. If your Baserow tables contain Created on or Last modified fields, their values are imported as ordinary date columns.

Finally, **remove the Baserow token from both scripts**: collaborators of the base can read the scripts stored in it. If you no longer need the `Baserow ID` column, you can delete it.

## FAQ area

{{< faq "Does the script change data in my Baserow database?" >}}No. Both scripts only read your Baserow database. The data in the Baserow database is not changed.
{{< /faq >}}

{{< faq "What do I do if I receive an error message?" >}}An error message on first execution is not at all unlikely. There are plenty of reasons for this, e.g. an incorrect token, an incorrect database ID, a missing quotation mark or incorrect indentation. A single error can lead to script execution being aborted.  
If you receive an error message, this is generally not a problem. No data can be lost in Baserow. Proceed as follows to find the cause of the error:

- In most cases, the error message will give you a hint where to find the error. Follow it, correct the entered parameters and run the script again.
- If the migration was interrupted, delete the tables already created by the script (or set a different `TABLE_PREFIX`) before running it again.
- If the error message is incomprehensible, check all entries for correctness and try again.
- If none of the tips help, get help in the [SeaTable Forum](https://forum.seatable.com/).

> **Important note**: Please remove the Baserow token and the database ID before posting screenshots or scripts in the forum.

{{< /faq >}}

{{< faq "Can Baserow databases of any size be migrated?" >}}In principle, yes. However, the procedure presented in this article with the integrated Python editor is subject to a maximum runtime limit of 15 minutes, i.e. scripts that run for longer than 15 minutes are aborted. This limit can play a role for bases with many records or many files. In this case, you can reduce the runtime by excluding files (`IMPORT_FILES = False`). Otherwise, run the script from an external Python environment, such as an IDE on your computer, where the runtime is not limited. In this case, install the `seatable-api` and `requests` libraries, then enter an [API token]({{< relref "help/integrationen/seatable-api/erzeugen-eines-api-tokens" >}}) of the SeaTable base with read and write permissions in `SEATABLE_API_TOKEN`. If you do not use SeaTable Cloud, also enter the URL of your server in `SEATABLE_SERVER_URL`.
{{< /faq >}}

{{< faq "Is it possible to import tables into an existing base?" >}}Yes. The script does not require a base to be empty, but it stops if a table with the same name as a Baserow table already exists. In this case, use the `TABLE_PREFIX` setting. A new, empty base is still the safest choice.
{{< /faq >}}

{{< faq "Can I migrate a base from a self-hosted Baserow server?" >}}Yes. Enter the URL of your Baserow server in `BASEROW_URL`. This server must be accessible from your SeaTable server, as that is where the script is executed. If it is not, run the script locally on a computer that can reach both servers. The scripts were tested with Baserow 3.0.
{{< /faq >}}
