---
title: 'Migration von NocoDB Bases zu SeaTable'
date: 2026-11-19
lastmod: '2026-12-17'
categories:
    - 'import-von-daten'
author: 'bha'
url: '/de/hilfe/migration-von-nocodb-bases-zu-seatable'
seo:
    title: 'NocoDB Bases per Skript nach SeaTable migrieren'
    description: 'Erfahren Sie, wie Sie eine NocoDB Base inklusive Verknüpfungen, Lookups und Formeln per Python-Skript nach SeaTable übertragen und das Ergebnis prüfen.'
---

Sie wollen Ihre NocoDB Bases zu SeaTable umziehen? Mit dem in diesem Artikel vorgestellten Migrationsskript übertragen Sie eine NocoDB Base **inklusive Verknüpfungen** nach SeaTable, und zwar direkt aus dem Skripteditor von SeaTable. Python-Grundkenntnisse sind von Vorteil, aber nicht notwendig.

Wie sich SeaTable und NocoDB im Alltag unterscheiden, lesen Sie auf unserer Seite [SeaTable als NocoDB-Alternative]({{< relref "pages/landing-pages/alternatives/nocodb-alternative" >}}) und im [Vergleich von Baserow, NocoDB und SeaTable]({{< relref "pages/landing-pages/compare/baserow-nocodb-seatable" >}}).

## So migrieren Sie eine Base per Skript von NocoDB zu SeaTable

Das Migrationsskript liest Ihre NocoDB Base über die NocoDB API aus und legt deren Tabellen, Spalten, Zeilen, Verknüpfungen, Lookups, Rollups und Formeln in einer SeaTable Base neu an. Ein zweites Skript vergleicht anschließend NocoDB und SeaTable, damit Sie prüfen können, dass unterwegs nichts verloren gegangen ist.

Es sind nur wenige **manuelle Angaben** erforderlich, um die Skripte betriebsbereit zu machen. In diesem Artikel erklären wir, wie Sie das machen. Ansichten, Formulare und Automationen werden jedoch nicht übertragen: Diese müssen Sie nach der Migration selbst neu anlegen.

{{< warning  type="warning" headline="Wichtiger Hinweis"  text="Beide Skripte lesen Ihre NocoDB Base nur aus und verändern sie nie. Das Migrationsskript ist funktional, aber noch beta: Es wurde nur mit einer Test-Base getestet, die vermutlich nicht alle Fälle abdeckt. Die Skripte werden ohne jegliche Gewährleistung bereitgestellt, ihre Nutzung erfolgt auf eigenes Risiko. Prüfen Sie Ihre Daten nach der Migration immer. Bei Problemen hinterlassen Sie bitte einen Post im [SeaTable Forum](https://forum.seatable.com/)." />}}

### 1\. Base anlegen

Erstellen Sie in SeaTable eine [neue Base]({{< relref "help/startseite/bases/eine-neue-base-erstellen" >}}). Der Name der SeaTable Base muss nicht dem Namen der zu importierenden NocoDB Base entsprechen. Sie können den Namen frei wählen.

### 2\. Skript einfügen

Öffnen Sie in der neuen Base die [Skript-Seitenleiste]({{< relref "help/skripte/allgemein/anlegen-und-loeschen-eines-skriptes" >}}) durch einen Klick auf das Skript-Icon {{< seatable-icon icon="dtable-icon-script" >}} im Base-Header oben rechts. Wählen Sie dann **Skript hinzufügen**. Das Migrationsskript ist in der Programmiersprache Python geschrieben. Wählen Sie daher **Python** aus.

Klicken Sie nun auf **Skript kopieren** und fügen Sie das Skript in das linke Fenster des Skripteditors ein:

{{< code-file file="nocodb_to_seatable_editor.py" >}}

Sie müssen den Code nicht durchlesen: Anzupassen ist nur der Abschnitt **CONFIGURATION** am Anfang des Skripts. Die **Kommentare im Code** erläutern jede Einstellung. Kommentare sind alle Zeilen mit führendem Rautezeichen ('#'). Diese Zeilen werden bei der Skriptausführung nicht beachtet, d.h. Sie können Kommentare verändern, löschen oder auch weitere hinzufügen, ohne die Funktionalität des Skripts zu beeinflussen.

Anders als die Kommentare sind die **Einrückungen im Code** bei der Ausführung des Skripts sehr wichtig. Verändern Sie diese bitte nicht.

Sie müssen keinen SeaTable API-Token angeben: Wenn das Skript im Skripteditor ausgeführt wird, verwendet es automatisch die Base, in der es gespeichert ist.

### 3\. NocoDB API-Token und Base ID eintragen

Tragen Sie die folgenden Einstellungen am Anfang des Abschnitts CONFIGURATION ein. Die Werte müssen von einfachen Anführungszeichen umschlossen sein.

- `NOCODB_TOKEN`: ein **API-Token** Ihres NocoDB Kontos. Öffnen Sie in NocoDB das Kontomenü, wählen Sie **Account settings** und dann **Tokens**, um einen Token zu erstellen.
- `NOCODB_BASE_ID`: die **ID der NocoDB Base**, die Sie migrieren möchten. Öffnen Sie die Base in NocoDB: Die ID ist der Teil der URL, der mit einem "p" beginnt, z.B. `https://app.nocodb.com/#/wxxxxxxx/pxxxxxxxxxxxxxx/...`.
- `NOCODB_URL`: Behalten Sie `https://app.nocodb.com` bei, wenn Sie NocoDB Cloud verwenden. Wenn Sie einen anderen NocoDB Server verwenden, dann tragen Sie dessen URL ein.

So sollte es dann aussehen, wobei Ihre Werte natürlich anders sind:

```
NOCODB_URL = 'https://app.nocodb.com'
NOCODB_TOKEN = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
NOCODB_BASE_ID = 'pxxxxxxxxxxxxxx'
```

### 4\. Optionen anpassen (optional)

Die übrigen Einstellungen des Abschnitts CONFIGURATION sind optional. Ihre Standardwerte eignen sich für die meisten Bases.

| **Einstellung** | **Standardwert** | **Wirkung** |
| --------------- | ---------------- | ----------- |
| `SIMULATION` | `True` | `True`: Das Skript liest NocoDB nur aus und protokolliert, was es tun würde, ohne etwas in SeaTable zu verändern. `False`: Das Skript führt die Migration durch. |
| `ONLY_TABLES` | `None` | Namen der zu migrierenden Tabellen, z.B. `['Customers', 'Orders']`. Mit `None` werden alle Tabellen migriert. Verknüpfungen zu nicht migrierten Tabellen werden übersprungen. |
| `TABLE_PREFIX` | `''` | Präfix, das den Namen der in SeaTable angelegten Tabellen vorangestellt wird, z.B. `'NocoDB - '`. |
| `ID_COLUMN` | `'NocoDB ID'` | Name einer Spalte, welche die ID jedes NocoDB Datensatzes enthält, sodass Sie jede Zeile bis zu NocoDB zurückverfolgen können. Mit `None` wird keine solche Spalte angelegt. |
| `IMPORT_ATTACHMENTS` | `True` | `True`: Die Dateien der Anhangspalten werden aus NocoDB heruntergeladen und in SeaTable hochgeladen. `False`: Die Anhangspalten werden angelegt, bleiben aber leer. |
| `PERCENT_AS_FRACTION` | `True` | NocoDB speichert 50 für 50 %, SeaTable erwartet dagegen 0,5. Mit `True` werden die Werte umgerechnet. |
| `PREFER_LINK_FORMULA` | `True` | `True`: Lookups und Rollups werden als [Spalten vom Typ Formel für Verknüpfungen]({{< relref "help/base-editor/spaltentypen/die-spalte-formel-fuer-verknuepfungen" >}}) angelegt. `False`: Sie werden als [Formel-Spalten]({{< relref "help/base-editor/spaltentypen/die-formel-spalte" >}}) angelegt. |
| `NOCODB_MAX_REQUESTS_PER_SECOND` | `4` | NocoDB Cloud erlaubt 5 API-Anfragen pro Sekunde: Behalten Sie einen niedrigeren Wert bei. |

Durch den Ausschluss von Anhängen (`IMPORT_ATTACHMENTS = False`) können Sie die Laufzeit des Skripts deutlich reduzieren. Gerade für einen Migrationstest bietet sich das an.

### 5\. Skript im Simulationsmodus ausführen

Führen Sie das Skript zunächst immer mit `SIMULATION = True` aus. In diesem Modus liest das Skript die gesamte NocoDB Base aus, verändert aber nichts in SeaTable.

Führen Sie das Skript jetzt mit einem Klick auf **Skript ausführen** aus. Während der Ausführung sehen Sie auf der rechten Seite im Editor die ausgeführten Schritte: die Tabellen, Spalten, Zeilen und Verknüpfungen, die angelegt würden. Am Ende listet ein **Bericht** alles auf, was Ihre Aufmerksamkeit erfordert, z.B. zu prüfende Formeln oder Spalten, die nicht importiert werden können.

{{< warning  headline="Wichtiger Hinweis"  text="Schließen Sie das Fenster während der Skriptausführung nicht, da der Prozess sonst abgebrochen wird. Dass das Skript beendet ist, erkennen Sie an der Ausgabe im rechten Bereich." />}}

### 6\. Simulation überprüfen

Prüfen Sie nun im Protokoll, ob

- alle Tabellen und alle Spalten aufgeführt sind,
- die Spaltentypen korrekt sind und
- die Verknüpfungen zwischen den Tabellen korrekt sind.

Da die Spaltentypen von NocoDB und SeaTable nicht immer genau übereinstimmen, werden manche Spaltentypen in der SeaTable Base von denen in der NocoDB Base abweichen. Die folgende Tabelle stellt dar, wie die Spaltentypen in NocoDB in SeaTable übertragen werden.

| **NocoDB Spaltentyp** | **Import in SeaTable Spaltentyp** |
| --------------------- | --------------------------------- |
| Attachment | Datei |
| AutoNumber | Zahl |
| Barcode | – |
| Button | – |
| Checkbox | Checkbox |
| Count | – |
| CreatedBy | Text (E-Mail-Adresse) |
| CreatedTime | Datum (mit Uhrzeit) |
| Currency | Zahl (Währungsformat) |
| Date | Datum |
| DateTime | Datum (mit Uhrzeit) |
| Decimal | Zahl (gleiche Dezimalstellen) |
| Duration | Dauer |
| Email | E-Mail |
| Formula | Formel (übersetzt) |
| GeoData | Text |
| JSON | Formatierter Text |
| LastModifiedBy | Text (E-Mail-Adresse) |
| LastModifiedTime | Datum (mit Uhrzeit) |
| Links | Verknüpfung zu anderen Einträgen |
| LongText | Formatierter Text |
| Lookup | Formel für Verknüpfungen (Lookup) |
| MultiSelect | Mehrfachauswahl (mit Optionen und Farben) |
| Number | Zahl |
| Percent | Zahl (Prozentformat) |
| PhoneNumber | Text |
| QrCode | – |
| Rating | Rating (gleiches Maximum und gleiche Farbe; NocoDB-Kreise werden zu Sternen) |
| Rollup | Formel für Verknüpfungen (Rollup) |
| SingleLineText | Text |
| SingleSelect | Einfachauswahl (mit Optionen und Farben) |
| Time | Text |
| URL | URL |
| User | Text (E-Mail-Adresse) |
| Year | Zahl |

Eine besondere Rolle spielen Formelspalten sowie die NocoDB Spaltentypen Lookup und Rollup:

- **Formeln** werden automatisch in SeaTable Formeln übersetzt. Einige NocoDB Funktionen haben jedoch keine exakte Entsprechung in SeaTable. Jede Formel wird daher im Bericht aufgeführt, damit Sie sie prüfen können.
- **Lookups und Rollups** werden als Spalten vom Typ Formel für Verknüpfungen angelegt. Lehnt SeaTable eine solche Spalte ab, legt das Skript stattdessen eine Formel-Spalte an und vermerkt dies im Bericht.
- Kann eine berechnete Spalte gar nicht neu angelegt werden, z.B. wegen einer nicht unterstützten Rollup-Funktion, werden ihre **Werte als statische Werte importiert** (Zahlen oder Text). Diese Spalten werden ebenfalls im Bericht aufgeführt.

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

Zeilen, die mit einem Ausrufezeichen (`!`) beginnen, weisen auf Spalten hin, die Ihre Aufmerksamkeit erfordern. Sie werden alle im Bericht am Ende wiederholt.

Wenn das Skript abbricht, weil in der Base bereits Tabellen mit denselben Namen existieren, dann löschen Sie diese Tabellen oder legen Sie ein `TABLE_PREFIX` fest. Wenn Sie mit dem Endergebnis nicht zufrieden sind, dann [löschen Sie die Tabellen]({{< relref "help/base-editor/tabellen/loeschen-einer-tabelle-aus-einer-base" >}}), die das Skript angelegt hat, und starten erneut bei Schritt 4.

### 8\. Ergebnis überprüfen

Um sicherzustellen, dass alle Daten korrekt übertragen wurden, vergleicht ein zweites Skript die NocoDB Base mit der SeaTable Base. Wie das Migrationsskript liest es ausschließlich Daten aus: Es verändert nichts, weder in NocoDB noch in SeaTable.

Für jede importierte Tabelle vergleicht das Prüfskript

- die Anzahl der Zeilen (fehlende und zusätzliche Zeilen),
- jede einfache Spalte, Wert für Wert (Zahlen, Datumsangaben, Auswahlen, Checkboxen, Texte, Anhänge …),
- die Verknüpfungen: die genauen verknüpften Datensätze auf den "many to one"-Seiten, die Anzahl der Verknüpfungen auf den anderen Seiten,
- die berechneten Spalten (Formeln, Lookups, Rollups): den von SeaTable berechneten Wert mit dem von NocoDB berechneten Wert. Diese Prüfung deckt falsch übersetzte Formeln, Zeitzonenverschiebungen und fehlerhafte Prozentumrechnungen auf.

Fügen Sie der Base ein zweites Python-Skript hinzu und fügen Sie das folgende Skript darin ein:

{{< code-file file="verify_migration_editor.py" >}}

Tragen Sie `NOCODB_URL`, `NOCODB_TOKEN` und `NOCODB_BASE_ID` wie in Schritt 3 ein. Wenn Sie `ONLY_TABLES`, `TABLE_PREFIX`, `ID_COLUMN` oder `PERCENT_AS_FRACTION` im Migrationsskript geändert haben, verwenden Sie hier **dieselben Werte**. Klicken Sie dann auf **Skript ausführen**.

Für jede Tabelle zeigt das Protokoll `ok` für jede Spalte ohne Abweichung und `!!` für jede Spalte mit Abweichungen, jeweils mit einigen Beispielen. Eine Zusammenfassung am Ende listet alle gefundenen Probleme auf. Anzeigeformate (Währung, Prozent, Datumsformat) werden nicht geprüft.

So sieht das Protokoll einer erfolgreichen Prüfung aus (gekürzt):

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

### 9\. Migration abschließen

Das Migrationsskript hat die Daten übertragen, Ihre Base ist aber noch nicht einsatzbereit. **Planen Sie für diesen Schritt genügend Zeit ein**: Bei einer umfangreichen Base ist es ein erheblicher Aufwand, alle Ansichten, Formulare und Automationen neu anzulegen.

Zum einen sollten Sie die im Bericht des Migrationsskripts aufgeführten Formeln und Spalten sowie die vom Prüfskript gefundenen Abweichungen überprüfen.

Zum anderen müssen Sie die folgenden Elemente selbst neu anlegen, da diese nicht aus der NocoDB Base übertragen werden:

- Ansichten mit ihren Filtern, Sortierungen und ausgeblendeten Spalten,
- Formulare,
- Automationen, Webhooks, Skripte und Erweiterungen,
- Mitarbeiter und Berechtigungen,
- Kommentare und Änderungsverlauf der Datensätze,
- Standardwerte und Validierungsregeln,
- die Reihenfolge der Spalten.

Die Zeilen erhalten in SeaTable ein neues Erstellungsdatum. Wenn Ihre NocoDB Tabellen Spalten vom Typ CreatedTime oder LastModifiedTime enthalten, werden deren Werte als normale Datumsspalten importiert.

Entfernen Sie abschließend **den NocoDB API-Token aus beiden Skripten**: Die Mitarbeiter der Base können die darin gespeicherten Skripte lesen. Wenn Sie die Spalte `NocoDB ID` nicht mehr benötigen, können Sie sie löschen.

## FAQ-Bereich

{{< faq "Ändert das Skript Daten in meiner NocoDB Base?" >}}Nein. Beide Skripte lesen Ihre NocoDB Base ausschließlich aus. Die Daten in der NocoDB Base werden nicht verändert.
{{< /faq >}}

{{< faq "Wie verhalte ich mich bei Fehlermeldungen?" >}}Eine Fehlermeldung bei der ersten Ausführung ist gar nicht unwahrscheinlich. Gründe dafür gibt es genug, z.B. ein falscher Token, eine falsche Base ID, ein fehlendes Anführungszeichen oder eine nicht korrekte Einrückung. Ein einzelner Fehler kann zu einem Abbruch der Skriptausführung führen.  
Wenn Sie eine Fehlermeldung erhalten, dann ist dies grundsätzlich kein Problem. In NocoDB können keine Daten verloren gehen. Gehen Sie wie folgt vor, um die Ursache des Fehlers zu finden:

- Die Fehlermeldung gibt Ihnen in den meisten Fällen einen Hinweis, wo der Fehler zu finden ist. Folgen Sie diesem, korrigieren Sie die eingegebenen Parameter und führen Sie das Skript erneut aus.
- Wenn die Migration abgebrochen wurde, dann löschen Sie die bereits vom Skript angelegten Tabellen (oder legen Sie ein anderes `TABLE_PREFIX` fest), bevor Sie das Skript erneut ausführen.
- Ist die Fehlermeldung unverständlich, prüfen Sie alle Eingaben auf Korrektheit und versuchen Sie es nochmals.
- Wenn keiner der Tipps hilft, holen Sie sich Hilfe im [SeaTable Forum](https://forum.seatable.com/).

> **Wichtiger Hinweis**: Bitte entfernen Sie den NocoDB API-Token und die Base ID, bevor Sie Screenshots oder Skripte im Forum posten.

{{< /faq >}}

{{< faq "Können NocoDB Bases beliebiger Größe migriert werden?" >}}Grundsätzlich ja. Die in diesem Artikel vorgestellte Vorgehensweise mit dem integrierten Python Editor unterliegt jedoch einer maximalen Laufzeitbeschränkung von 15 Minuten, d.h. Skripte, die länger als 15 Minuten laufen, werden abgebrochen. Bei Bases mit vielen Datensätzen oder vielen Dateianhängen kann dieses Limit eine Rolle spielen. In dem Fall können Sie durch das Ausschließen der Anhänge (`IMPORT_ATTACHMENTS = False`) die Laufzeit verringern. Andernfalls führen Sie das Skript in einer externen Python-Umgebung aus, z.B. in einer IDE auf Ihrem Rechner: Dort ist die Laufzeit nicht beschränkt. Installieren Sie in diesem Fall die Bibliotheken `seatable-api` und `requests` und tragen Sie einen [API-Token]({{< relref "help/integrationen/seatable-api/erzeugen-eines-api-tokens" >}}) der SeaTable Base mit Lese- und Schreibrechten in `SEATABLE_API_TOKEN` ein. Wenn Sie nicht die SeaTable Cloud nutzen, tragen Sie auch die URL Ihres Servers in `SEATABLE_SERVER_URL` ein.
{{< /faq >}}

{{< faq "Kann man Tabellen in eine bestehende Base importieren?" >}}Ja. Das Skript erfordert nicht, dass eine Base leer ist, bricht aber ab, wenn bereits eine Tabelle mit demselben Namen wie eine NocoDB Tabelle existiert. Verwenden Sie in diesem Fall die Einstellung `TABLE_PREFIX`. Eine neue, leere Base bleibt dennoch die sicherste Wahl.
{{< /faq >}}

{{< faq "Kann ich eine Base von einem selbst gehosteten NocoDB Server migrieren?" >}}Ja. Tragen Sie die URL Ihres NocoDB Servers in `NOCODB_URL` ein. Das Skript verwendet die Version 2 der NocoDB API.
{{< /faq >}}
