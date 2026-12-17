---
title: 'Migration von Baserow Datenbanken zu SeaTable'
date: 2026-12-17
lastmod: '2026-12-17'
categories:
    - 'import-von-daten'
author: 'bha'
url: '/de/hilfe/migration-von-baserow-bases-zu-seatable'
seo:
    title: 'Baserow Datenbanken per Skript nach SeaTable migrieren'
    description: 'Erfahren Sie, wie Sie eine Baserow Datenbank inklusive Verknüpfungen, Lookups und Formeln per Python-Skript nach SeaTable übertragen und das Ergebnis prüfen.'
---

Sie wollen Ihre Baserow Datenbanken zu SeaTable umziehen? Mit dem in diesem Artikel vorgestellten Migrationsskript übertragen Sie eine Baserow Datenbank **inklusive Verknüpfungen** nach SeaTable, und zwar direkt aus dem Skripteditor von SeaTable. Python-Grundkenntnisse sind von Vorteil, aber nicht notwendig.

Wie sich SeaTable und Baserow im Alltag unterscheiden, lesen Sie auf unserer Seite [SeaTable als Baserow-Alternative]({{< relref "pages/landing-pages/alternatives/baserow-alternative" >}}) und im [Vergleich von Baserow, NocoDB und SeaTable]({{< relref "pages/landing-pages/compare/baserow-nocodb-seatable" >}}).

## So migrieren Sie eine Base per Skript von Baserow zu SeaTable

Das Migrationsskript liest Ihre Baserow Datenbank über die Baserow API aus und legt deren Tabellen, Spalten, Zeilen, Verknüpfungen, Lookups, Rollups und Formeln in einer SeaTable Base neu an. Ein zweites Skript vergleicht anschließend Baserow und SeaTable, damit Sie prüfen können, dass unterwegs nichts verloren gegangen ist.

Es sind nur wenige **manuelle Angaben** erforderlich, um die Skripte betriebsbereit zu machen. In diesem Artikel erklären wir, wie Sie das machen. Ansichten, Formulare und Automationen werden jedoch nicht übertragen: Diese müssen Sie nach der Migration selbst neu anlegen.

{{< warning  type="warning" headline="Wichtiger Hinweis"  text="Beide Skripte lesen Ihre Baserow Datenbank nur aus und verändern sie nie. Das Migrationsskript ist funktional, aber noch beta: Es wurde nur mit einer Test-Base getestet, die vermutlich nicht alle Fälle abdeckt. Die Skripte werden ohne jegliche Gewährleistung bereitgestellt, ihre Nutzung erfolgt auf eigenes Risiko. Prüfen Sie Ihre Daten nach der Migration immer. Bei Problemen hinterlassen Sie bitte einen Post im [SeaTable Forum](https://forum.seatable.com/)." />}}

### 1\. Base anlegen

Erstellen Sie in SeaTable eine [neue Base]({{< relref "help/startseite/bases/eine-neue-base-erstellen" >}}). Der Name der SeaTable Base muss nicht dem Namen der zu importierenden Baserow Datenbank entsprechen. Sie können den Namen frei wählen.

### 2\. Skript einfügen

Öffnen Sie in der neuen Base die [Skript-Seitenleiste]({{< relref "help/skripte/allgemein/anlegen-und-loeschen-eines-skriptes" >}}) durch einen Klick auf das Skript-Icon {{< seatable-icon icon="dtable-icon-script" >}} im Base-Header oben rechts. Wählen Sie dann **Skript hinzufügen**. Das Migrationsskript ist in der Programmiersprache Python geschrieben. Wählen Sie daher **Python** aus.

Klicken Sie nun auf **Skript kopieren** und fügen Sie das Skript in das linke Fenster des Skripteditors ein:

{{< code-file file="baserow_to_seatable.py" >}}

Sie müssen den Code nicht durchlesen: Anzupassen ist nur der Abschnitt **CONFIGURATION** am Anfang des Skripts. Die **Kommentare im Code** erläutern jede Einstellung. Kommentare sind alle Zeilen mit führendem Rautezeichen ('#'). Diese Zeilen werden bei der Skriptausführung nicht beachtet, d.h. Sie können Kommentare verändern, löschen oder auch weitere hinzufügen, ohne die Funktionalität des Skripts zu beeinflussen.

Anders als die Kommentare sind die **Einrückungen im Code** bei der Ausführung des Skripts sehr wichtig. Verändern Sie diese bitte nicht.

Sie müssen keinen SeaTable API-Token angeben: Wenn das Skript im Skripteditor ausgeführt wird, verwendet es automatisch die Base, in der es gespeichert ist.

### 3\. Baserow Token und Datenbank-ID eintragen

Tragen Sie die folgenden Einstellungen am Anfang des Abschnitts CONFIGURATION ein. Die Werte müssen von einfachen Anführungszeichen umschlossen sein.

- `BASEROW_TOKEN`: ein **Datenbank-Token** (*Database token*) Ihres Baserow Kontos. Klicken Sie in Baserow oben links auf den Namen Ihres Workspace, wählen Sie **Settings** und dann **Database tokens**, um einen Token zu erstellen. Die **Leseberechtigung** genügt. Kopieren Sie den Token sofort, da Baserow ihn später nicht mehr anzeigt.
- `BASEROW_DATABASE_ID`: die **ID der Baserow Datenbank**, die Sie migrieren möchten. Öffnen Sie eine Tabelle der Datenbank in Baserow: Die ID ist die Zahl nach `/database/` in der URL, z.B. `123456` in `https://baserow.io/database/123456/table/...`.
- `BASEROW_URL`: Behalten Sie `https://api.baserow.io` bei, wenn Sie Baserow Cloud verwenden. Wenn Sie einen anderen Baserow Server verwenden, dann tragen Sie dessen URL ein.

So sollte es dann aussehen, wobei Ihre Werte natürlich anders sind:

```
BASEROW_URL = 'https://api.baserow.io'
BASEROW_TOKEN = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
BASEROW_DATABASE_ID = '123456'
```

### 4\. Optionen anpassen (optional)

Die übrigen Einstellungen des Abschnitts CONFIGURATION sind optional. Ihre Standardwerte eignen sich für die meisten Bases.

| **Einstellung** | **Standardwert** | **Wirkung** |
| --------------- | ---------------- | ----------- |
| `SIMULATION` | `True` | `True`: Das Skript liest Baserow nur aus und protokolliert, was es tun würde, ohne etwas in SeaTable zu verändern. `False`: Das Skript führt die Migration durch. |
| `ONLY_TABLES` | `None` | Namen der zu migrierenden Tabellen, z.B. `['Customers', 'Orders']`. Mit `None` werden alle Tabellen migriert. Verknüpfungen zu nicht migrierten Tabellen werden übersprungen. |
| `TABLE_PREFIX` | `''` | Präfix, das den Namen der in SeaTable angelegten Tabellen vorangestellt wird, z.B. `'Baserow - '`. |
| `ID_COLUMN` | `'Baserow ID'` | Name einer Spalte, welche die ID jeder Baserow Zeile enthält, sodass Sie jede Zeile bis zu Baserow zurückverfolgen können. Mit `None` wird keine solche Spalte angelegt. |
| `IMPORT_FILES` | `True` | `True`: Die Dateien der Datei-Spalten werden aus Baserow heruntergeladen und in SeaTable hochgeladen. `False`: Die Datei-Spalten werden angelegt, bleiben aber leer. |
| `PERCENT_AS_FRACTION` | `True` | Baserow speichert 50 für 50 %, SeaTable erwartet dagegen 0,5. Mit `True` werden die Werte umgerechnet. |
| `PREFER_LINK_FORMULA` | `True` | `True`: Lookups und Rollups werden als [Spalten vom Typ Formel für Verknüpfungen]({{< relref "help/base-editor/spaltentypen/die-spalte-formel-fuer-verknuepfungen" >}}) angelegt. `False`: Sie werden als [Formel-Spalten]({{< relref "help/base-editor/spaltentypen/die-formel-spalte" >}}) angelegt. |

Durch den Ausschluss von Dateien (`IMPORT_FILES = False`) können Sie die Laufzeit des Skripts deutlich reduzieren. Gerade für einen Migrationstest bietet sich das an.

### 5\. Skript im Simulationsmodus ausführen

Führen Sie das Skript zunächst immer mit `SIMULATION = True` aus. In diesem Modus liest das Skript die gesamte Baserow Datenbank aus, verändert aber nichts in SeaTable.

Führen Sie das Skript jetzt mit einem Klick auf **Skript ausführen** aus. Während der Ausführung sehen Sie auf der rechten Seite im Editor die ausgeführten Schritte: die Tabellen, Spalten, Zeilen und Verknüpfungen, die angelegt würden. Am Ende listet ein **Bericht** alles auf, was Ihre Aufmerksamkeit erfordert, z.B. zu prüfende Formeln oder Spalten, die nicht importiert werden können.

{{< warning  headline="Wichtiger Hinweis"  text="Schließen Sie das Fenster während der Skriptausführung nicht, da der Prozess sonst abgebrochen wird. Dass das Skript beendet ist, erkennen Sie an der Ausgabe im rechten Bereich." />}}

### 6\. Simulation überprüfen

Prüfen Sie nun im Protokoll, ob

- alle Tabellen und alle Spalten aufgeführt sind,
- die Spaltentypen korrekt sind und
- die Verknüpfungen zwischen den Tabellen korrekt sind.

Da die Spaltentypen von Baserow und SeaTable nicht immer genau übereinstimmen, werden manche Spaltentypen in der SeaTable Base von denen in der Baserow Datenbank abweichen. Die folgende Tabelle stellt dar, wie die Spaltentypen in Baserow in SeaTable übertragen werden.

| **Baserow Spaltentyp** | **Import in SeaTable Spaltentyp** |
| --------------------- | --------------------------------- |
| AI prompt | Formatierter Text (statische Werte) |
| Autonumber | Zahl (statische Werte) |
| Boolean | Checkbox |
| Button | – |
| Count | Formel für Verknüpfungen (Anzahl) |
| Created by | Text (Namen) |
| Created on | Datum (statische Werte) |
| Date | Datum (ggf. mit Uhrzeit) |
| Duration | Dauer |
| Email | E-Mail |
| File | Datei |
| Formula | Formel (übersetzt) |
| Last modified | Datum (statische Werte) |
| Last modified by | Text (Namen) |
| Link to table | Verknüpfung zu anderen Einträgen |
| Long text | Formatierter Text |
| Lookup | Formel für Verknüpfungen (Lookup) |
| Multiple collaborators | Text (Namen) |
| Multiple select | Mehrfachauswahl (mit Optionen und Farben) |
| Number | Zahl (gleiche Dezimalstellen; Währungs-, Einheiten- oder Prozentformat) |
| Password | – |
| Phone number | Text |
| Rating | Rating (gleiches Maximum) |
| Rollup | Formel für Verknüpfungen (Rollup) |
| Single line text | Text |
| Single select | Einfachauswahl (mit Optionen und Farben) |
| URL | URL |
| UUID | Text |

Einige Spalten spielen eine besondere Rolle:

- **Formeln** werden automatisch in SeaTable Formeln übersetzt. Einige Baserow Funktionen haben jedoch keine exakte Entsprechung in SeaTable. Jede Formel wird daher im Bericht aufgeführt, damit Sie sie prüfen können.
- **Lookups, Rollups und Zählungen** (Count) werden als Spalten vom Typ Formel für Verknüpfungen angelegt. Lehnt SeaTable eine solche Spalte ab, legt das Skript stattdessen eine Formel-Spalte an und vermerkt dies im Bericht.
- Kann eine berechnete Spalte gar nicht neu angelegt werden, z.B. wegen einer nicht unterstützten Rollup-Funktion, werden ihre **Werte als statische Werte importiert** (Zahlen oder Text). Diese Spalten werden ebenfalls im Bericht aufgeführt.
- **Automatisch ausgefüllte Felder** (Autonumber, UUID, Created on, Last modified …) werden als statische Werte importiert: SeaTable aktualisiert sie nicht.
- **Verknüpfungen** haben in SeaTable immer zwei Seiten. Verweist ein Baserow Feld auf eine andere Tabelle, ohne dass es dort ein zugehöriges Feld gibt, benötigt SeaTable trotzdem eine zweite Verknüpfungsspalte: Das Skript fügt sie hinzu und vermerkt dies im Bericht.
- **Spaltennamen** mit einem Punkt oder geschweiften Klammern werden vereinfacht, da sie in SeaTable Formeln nicht verwendet werden können. Auch dies vermerkt das Skript im Bericht.

Wenn etwas nicht richtig ist, dann passen Sie die Einstellungen aus Schritt 4 an und führen Sie die Simulation erneut aus. Sie können die Simulation beliebig häufig ausführen.

### 7\. Base migrieren

Wenn die Überprüfung in Schritt 6 zu Ihrer Zufriedenheit ist, dann kann die Base migriert werden.

Ändern Sie im Skript `SIMULATION = True` zu `SIMULATION = False`:

```
SIMULATION = False
```

Führen Sie das Skript mit einem Klick auf **Skript ausführen** erneut aus. Wieder können Sie auf der rechten Seite die Ausführung des Skripts beobachten und im Hintergrund sehen, wie die Tabellen und Spalten angelegt werden. Das Skript

1. legt die Tabellen und einfachen Spalten an und fügt dann die Zeilen ein,
2. legt die Verknüpfungsspalten an und verknüpft die Zeilen,
3. legt die berechneten Spalten an: Formeln, Lookups und Rollups.

{{< warning  headline="Wichtiger Hinweis"  text="Schließen Sie das Fenster während der Skriptausführung nicht, da der Prozess sonst abgebrochen wird." />}}

Lesen Sie am Ende den Bericht aufmerksam: Er listet die Spalten und Formeln auf, die Sie prüfen sollten. So sieht das Protokoll einer Migration aus (gekürzt):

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

Zeilen, die mit einem Ausrufezeichen (`!`) beginnen, weisen auf Spalten hin, die Ihre Aufmerksamkeit erfordern. Sie werden alle im Bericht am Ende wiederholt.

Wenn das Skript abbricht, weil in der Base bereits Tabellen mit denselben Namen existieren, dann löschen Sie diese Tabellen oder legen Sie ein `TABLE_PREFIX` fest. Wenn Sie mit dem Endergebnis nicht zufrieden sind, dann [löschen Sie die Tabellen]({{< relref "help/base-editor/tabellen/loeschen-einer-tabelle-aus-einer-base" >}}), die das Skript angelegt hat, und starten erneut bei Schritt 4.

### 8\. Ergebnis überprüfen

Um sicherzustellen, dass alle Daten korrekt übertragen wurden, vergleicht ein zweites Skript die Baserow Datenbank mit der SeaTable Base. Wie das Migrationsskript liest es ausschließlich Daten aus: Es verändert nichts, weder in Baserow noch in SeaTable.

Für jede importierte Tabelle vergleicht das Prüfskript

- die Anzahl der Zeilen (fehlende und zusätzliche Zeilen),
- jede einfache Spalte, Wert für Wert (Zahlen, Datumsangaben, Auswahlen, Checkboxen, Texte, Dateien …),
- die Verknüpfungen: die genauen verknüpften Zeilen auf beiden Seiten jeder Beziehung,
- die berechneten Spalten (Formeln, Lookups, Rollups, Zählungen): den von SeaTable berechneten Wert mit dem von Baserow berechneten Wert. Diese Prüfung deckt falsch übersetzte Formeln, Zeitzonenverschiebungen und fehlerhafte Prozentumrechnungen auf.

Fügen Sie der Base ein zweites Python-Skript hinzu und fügen Sie das folgende Skript darin ein:

{{< code-file file="verify_baserow_migration.py" >}}

Tragen Sie `BASEROW_URL`, `BASEROW_TOKEN` und `BASEROW_DATABASE_ID` wie in Schritt 3 ein. Wenn Sie `ONLY_TABLES`, `TABLE_PREFIX`, `ID_COLUMN` oder `PERCENT_AS_FRACTION` im Migrationsskript geändert haben, verwenden Sie hier **dieselben Werte**. Klicken Sie dann auf **Skript ausführen**.

Für jede Tabelle zeigt das Protokoll `ok` für jede Spalte ohne Abweichung und `!!` für jede Spalte mit Abweichungen, jeweils mit einigen Beispielen. Eine Zusammenfassung am Ende listet alle gefundenen Probleme auf. Anzeigeformate (Währung, Prozent, Datumsformat) werden nicht geprüft.

So sieht das Protokoll einer erfolgreichen Prüfung aus (gekürzt):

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

### 9\. Migration abschließen

Das Migrationsskript hat die Daten übertragen, Ihre Base ist aber noch nicht einsatzbereit. **Planen Sie für diesen Schritt genügend Zeit ein**: Bei einer umfangreichen Base ist es ein erheblicher Aufwand, alle Ansichten, Formulare und Automationen neu anzulegen.

Zum einen sollten Sie die im Bericht des Migrationsskripts aufgeführten Formeln und Spalten sowie die vom Prüfskript gefundenen Abweichungen überprüfen.

Zum anderen müssen Sie die folgenden Elemente selbst neu anlegen, da diese nicht aus der Baserow Datenbank übertragen werden:

- Ansichten mit ihren Filtern, Sortierungen und ausgeblendeten Spalten,
- Formulare,
- Automationen, Webhooks, Applikationen und Dashboards,
- Mitarbeiter und Berechtigungen,
- Kommentare und Änderungsverlauf der Datensätze,
- Standardwerte und Validierungsregeln,
- die Reihenfolge der Spalten.

Die Zeilen erhalten in SeaTable ein neues Erstellungsdatum. Wenn Ihre Baserow Tabellen Felder vom Typ Created on oder Last modified enthalten, werden deren Werte als normale Datumsspalten importiert.

Entfernen Sie abschließend **den Baserow Token aus beiden Skripten**: Die Mitarbeiter der Base können die darin gespeicherten Skripte lesen. Wenn Sie die Spalte `Baserow ID` nicht mehr benötigen, können Sie sie löschen.

## FAQ-Bereich

{{< faq "Ändert das Skript Daten in meiner Baserow Datenbank?" >}}Nein. Beide Skripte lesen Ihre Baserow Datenbank ausschließlich aus. Die Daten in der Baserow Datenbank werden nicht verändert.
{{< /faq >}}

{{< faq "Wie verhalte ich mich bei Fehlermeldungen?" >}}Eine Fehlermeldung bei der ersten Ausführung ist gar nicht unwahrscheinlich. Gründe dafür gibt es genug, z.B. ein falscher Token, eine falsche Datenbank-ID, ein fehlendes Anführungszeichen oder eine nicht korrekte Einrückung. Ein einzelner Fehler kann zu einem Abbruch der Skriptausführung führen.  
Wenn Sie eine Fehlermeldung erhalten, dann ist dies grundsätzlich kein Problem. In Baserow können keine Daten verloren gehen. Gehen Sie wie folgt vor, um die Ursache des Fehlers zu finden:

- Die Fehlermeldung gibt Ihnen in den meisten Fällen einen Hinweis, wo der Fehler zu finden ist. Folgen Sie diesem, korrigieren Sie die eingegebenen Parameter und führen Sie das Skript erneut aus.
- Wenn die Migration abgebrochen wurde, dann löschen Sie die bereits vom Skript angelegten Tabellen (oder legen Sie ein anderes `TABLE_PREFIX` fest), bevor Sie das Skript erneut ausführen.
- Ist die Fehlermeldung unverständlich, prüfen Sie alle Eingaben auf Korrektheit und versuchen Sie es nochmals.
- Wenn keiner der Tipps hilft, holen Sie sich Hilfe im [SeaTable Forum](https://forum.seatable.com/).

> **Wichtiger Hinweis**: Bitte entfernen Sie den Baserow Token und die Datenbank-ID, bevor Sie Screenshots oder Skripte im Forum posten.

{{< /faq >}}

{{< faq "Können Baserow Datenbanken beliebiger Größe migriert werden?" >}}Grundsätzlich ja. Die in diesem Artikel vorgestellte Vorgehensweise mit dem integrierten Python Editor unterliegt jedoch einer maximalen Laufzeitbeschränkung von 15 Minuten, d.h. Skripte, die länger als 15 Minuten laufen, werden abgebrochen. Bei Bases mit vielen Datensätzen oder vielen Dateien kann dieses Limit eine Rolle spielen. In dem Fall können Sie durch das Ausschließen der Dateien (`IMPORT_FILES = False`) die Laufzeit verringern. Andernfalls führen Sie das Skript in einer externen Python-Umgebung aus, z.B. in einer IDE auf Ihrem Rechner: Dort ist die Laufzeit nicht beschränkt. Installieren Sie in diesem Fall die Bibliotheken `seatable-api` und `requests` und tragen Sie einen [API-Token]({{< relref "help/integrationen/seatable-api/erzeugen-eines-api-tokens" >}}) der SeaTable Base mit Lese- und Schreibrechten in `SEATABLE_API_TOKEN` ein. Wenn Sie nicht die SeaTable Cloud nutzen, tragen Sie auch die URL Ihres Servers in `SEATABLE_SERVER_URL` ein.
{{< /faq >}}

{{< faq "Kann man Tabellen in eine bestehende Base importieren?" >}}Ja. Das Skript erfordert nicht, dass eine Base leer ist, bricht aber ab, wenn bereits eine Tabelle mit demselben Namen wie eine Baserow Tabelle existiert. Verwenden Sie in diesem Fall die Einstellung `TABLE_PREFIX`. Eine neue, leere Base bleibt dennoch die sicherste Wahl.
{{< /faq >}}

{{< faq "Kann ich eine Base von einem selbst gehosteten Baserow Server migrieren?" >}}Ja. Tragen Sie die URL Ihres Baserow Servers in `BASEROW_URL` ein. Dieser Server muss von Ihrem SeaTable Server aus erreichbar sein, da das Skript dort ausgeführt wird. Ist das nicht der Fall, führen Sie das Skript lokal auf einem Rechner aus, der beide Server erreicht. Die Skripte wurden mit Baserow 3.0 getestet.
{{< /faq >}}
