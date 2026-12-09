---
title: 'Airtable-Zeilenlimit 2026: Was tun, wenn die Base voll ist?'
description: 'Airtable begrenzt die Zeilen (Datensätze) pro Base: 1.000 im Free-Tarif, 50.000 in Team, 125.000 in Business. Was am Limit passiert, welche Auswege es gibt und welche Alternative gar kein Zeilenlimit hat.'
date: 2026-12-08
lastmod: 2026-12-08
author: 'cdb'
url: '/de/airtable-zeilenlimit'
color: '#c7bfff'
categories:
    - 'best-practice'
tags:
    - 'Toolings & Plugins'
    - 'Wenn Excel nicht mehr reicht'
seo:
    title: 'Airtable-Zeilenlimit 2026: Datensätze pro Tarif und Ihre Optionen'
    description: 'Das Zeilenlimit von Airtable je Tarif, was passiert, wenn die Base voll ist, fünf Auswege – und wie SeaTable Big Data das Zeilenlimit aufhebt. Mit Quellen.'
register:
   show: true
---

**Stand: 8. Dezember 2026.** Alle Limits und Preise haben wir am 8. Dezember 2026 auf den offiziellen Seiten der Anbieter geprüft. Die Quellen stehen am Ende des Beitrags.

> **Über diesen Beitrag:** Wir sind der Hersteller von SeaTable. Wir erklären die Limits von Airtable und alle Auswege, auch die, bei denen Sie nicht zu SeaTable wechseln.

Airtable begrenzt die Zahl der Zeilen, bei Airtable Datensätze genannt, pro Base, und das Limit zählt alle Tabellen der Base zusammen. Ist es erreicht, können Sie keine Datensätze und Anhänge mehr hinzufügen. Ihre Daten bleiben erhalten, aber die Base wächst nicht weiter. Dieser Beitrag zeigt die Limits je Tarif, was Sie tun können und welche Tools mehr Daten aufnehmen.

## Die kurze Antwort

- **Das Zeilenlimit von Airtable:** 1.000 Datensätze pro Base in Free, 50.000 in Team, 125.000 in Business. Darüber hinaus gibt es nur Enterprise Scale mit HyperDB, zu einem Preis auf Anfrage.
- **Wenn Sie ständig an die Grenze stoßen, wechseln Sie zu SeaTable.** Es funktioniert wie Airtable, kostet für mehr Kapazität 14 € statt 45 $ pro Nutzer und hebt das Zeilenlimit auf: Mit dem Big-Data-Speicher im Enterprise-Tarif fasst eine Base Millionen Zeilen. Ihre Airtable-Bases importieren Sie mit wenigen Klicks.
- **Andere Optionen:** Baserow, NocoDB und Teable heben das Limit auf eine Million Zeilen pro Workspace bzw. Space. Alte Datensätze zu archivieren oder die Base aufzuteilen verschafft Ihnen in Airtable Zeit.

## Das Zeilenlimit von Airtable je Tarif

| | Free | Team | Business | Enterprise Scale |
|---|---|---|---|---|
| Datensätze pro Base | 1.000 | 50.000 | 125.000 | nicht veröffentlicht |
| Anhänge pro Base | 1 GB | 20 GB | 100 GB | nicht veröffentlicht |
| API-Aufrufe pro Monat | 1.000 pro Workspace | 100.000 pro Workspace | unbegrenzt | nicht veröffentlicht |
| Automationsläufe pro Monat | 100 | 25.000 | 100.000 | nicht veröffentlicht |
| Preis pro Nutzer und Monat (jährliche Zahlung) | 0 $ | 20 $ | 45 $ | auf Anfrage |

Das Limit gilt pro Base, nicht pro Tabelle. Eine Base mit fünf Tabellen à 10.000 Datensätzen hat das Limit des Team-Tarifs erreicht.

**HyperDB für sehr große Datenmengen:** Im Tarif Enterprise Scale bietet Airtable HyperDB an, eine Speicherebene außerhalb der Base für bis zu 100 Millionen Datensätze pro Tabelle. Daten aus Systemen wie Snowflake oder Databricks werden dorthin synchronisiert und lassen sich dann in Bases holen. HyperDB hat klare Grenzen: Änderungen in einer Base fließen nicht zurück, HyperDB-Tabellen kennen nur wenige Feldtypen (Text, Zahl, Datum, Einfachauswahl), Enterprise Scale enthält fünf HyperDB-Tabellen pro Organisation, und mit europäischer Datenresidenz ist HyperDB nicht verfügbar.

## Was passiert, wenn das Limit erreicht ist?

Sie können der Base keine Datensätze und Anhänge mehr hinzufügen. Airtable löscht keine Daten. Automationen und Integrationen, die neue Datensätze anlegen, schlagen fehl. Das merken Sie oft erst, wenn ein Import oder ein Formular nicht mehr funktioniert.

## Fünf Auswege vor einem Wechsel

1. **Alte Datensätze archivieren.** Exportieren Sie Datensätze, mit denen Sie nicht mehr arbeiten, als CSV, oder verschieben Sie sie in eine eigene Archiv-Base. Die aktive Base bleibt klein, archivierte Daten sind aber nicht mehr mit dem Rest verknüpft.
2. **Die Base aufteilen.** Teilen Sie die Daten nach Jahr, Region oder Team auf mehrere Bases auf und verbinden Sie sie mit Airtable Sync. Das funktioniert, Auswertungen über alle Daten werden aber aufwendiger.
3. **Auf Business wechseln.** 125.000 statt 50.000 Datensätze pro Base, für 45 statt 20 $ pro Nutzer und Monat.
4. **Enterprise Scale mit HyperDB.** Für sehr große Datenmengen aus Data Warehouses, zu einem Preis auf Anfrage.
5. **Zu einem Tool mit höherem oder ohne Limit wechseln.** Siehe den Vergleich unten.

## Airtable-Alternativen und ihre Zeilenlimits

Die meisten Alternativen verschieben das Limit nach oben. SeaTable hebt es auf: Mit dem Big-Data-Speicher nimmt eine Base im regulären Enterprise-Tarif beliebig viele Zeilen auf.

| Tool | Höchstes Limit in der Cloud | Tarif und Preis pro Nutzer und Monat (jährlich) | Worauf sich das Limit bezieht | Selbst gehostet |
|---|---|---|---|---|
| **SeaTable** | **unbegrenzt** mit Big Data; 100.000 Zeilen pro Base in normalen Ansichten | Enterprise, 14 € | pro Base; kein Limit pro Team | ja |
| Baserow | 1.000.000 Zeilen | Enterprise, auf Anfrage | pro Workspace | ja, ohne Zeilenlimit |
| NocoDB | 1.000.000 Datensätze | Scale, 45 $ | pro Workspace | ja, unbegrenzt |
| Teable | 1.000.000 Zeilen | Business, 20 $ | pro Space | ja |
| SmartSuite | 400.000 Datensätze | Enterprise, auf Anfrage | pro Tabelle (Solution) | nein |
| Grist | 150.000 Datensätze | Business, 24 $ | pro Dokument | ja |
| Airtable | 125.000 Datensätze; HyperDB bis 100 Millionen | Business, 45 $; HyperDB nur in Enterprise Scale | pro Base | nein |

In den kostenlosen Tarifen gelten diese Limits: SeaTable 10.000 Zeilen und 25 Nutzer, Grist 5.000 Datensätze pro Dokument, Baserow 3.000 Zeilen, NocoDB und Teable je 1.000, Airtable 1.000 Datensätze pro Base. SmartSuite hat keinen kostenlosen Tarif.

## Kein Zeilenlimit mit SeaTable Big Data

In SeaTable fasst eine Base im Enterprise-Tarif bis zu 100.000 Zeilen im normalen Speicher, in SeaTable Dedicated bis zu 200.000. Die Zahl der Bases und die Gesamtzahl der Zeilen im Team sind nicht begrenzt. Für noch mehr Daten aktivieren Sie in einer Base den [Big-Data-Speicher]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}). Ab dann nimmt die Base Millionen Zeilen auf.

**So funktioniert es:**
- Zeilen entstehen wie gewohnt in normalen Ansichten und werden dann in den Big-Data-Speicher verschoben, entweder von Hand oder automatisch mit einer Automation, die Zeilen nach Zeitplan archiviert.
- In einer Big-Data-Ansicht filtern, sortieren, gruppieren und werten Sie alle Zeilen aus, auch die archivierten.
- Brauchen Sie archivierte Zeilen wieder für die Arbeit, holen Sie sie in den normalen Speicher zurück.

**Typische Einsätze:** Auftrags- und Transaktionshistorien, Protokolle und Sensordaten, Archive abgeschlossener Projekte oder Tickets und alle Daten, die durchsuchbar bleiben sollen, ohne dass sie täglich bearbeitet werden.

**Einschränkungen, die Sie kennen sollten.** Der Big-Data-Speicher ist dafür gebaut, große Datenmengen zu speichern und auszuwerten, nicht dafür, sie gemeinsam in Echtzeit zu bearbeiten ([alle Einschränkungen]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})):
- Änderungen an Big-Data-Zeilen werden nicht in Echtzeit synchronisiert; andere Nutzer sehen sie nach dem Neuladen der Seite.
- Big-Data-Ansichten lassen sich nicht freigeben.
- Neue Zeilen lassen sich nur in normalen Ansichten anlegen.
- Verknüpfungen in Big-Data-Zeilen lassen sich nicht ändern.

**Was in SeaTable sonst bei großen Datenmengen hilft:** Python- und JavaScript-Skripte für Massenänderungen und Importe, 50.000 API-Aufrufe pro Nutzer und Monat in Enterprise und die Möglichkeit, SeaTable auf eigenen Servern zu betreiben.

**Wechsel von Airtable:** Wählen Sie beim Anlegen einer Base „Von Airtable importieren“ und geben Sie die Base-ID und ein persönliches Zugriffstoken ein. Tabellen, Zeilen samt Anhängen und Ansichten werden übernommen. Details stehen in der [Anleitung zur Migration]({{< relref "help/startseite/import-von-daten/migration-von-airtable-bases-zu-seatable" >}}).

## Wann ein anderes Tool besser passt

- **Sie brauchen mehr als 100.000 Zeilen in einer einzigen Tabelle, die viele Personen gleichzeitig bearbeiten:** Baserow Enterprise, NocoDB Scale oder Teable Business erlauben bis zu einer Million Zeilen bei voller Zusammenarbeit.
- **Ihre Daten liegen bereits in PostgreSQL oder MySQL:** NocoDB legt eine Tabellenoberfläche direkt auf Ihre Datenbank.
- **Ihre großen Datenmengen kommen aus einem Data Warehouse und Sie nutzen bereits Airtable Enterprise Scale:** Dann ist HyperDB womöglich der einfachste Weg.

Einen breiteren Vergleich von Preisen, Hosting und Funktionen finden Sie in unserem Beitrag [Die 8 besten Airtable-Alternativen]({{< relref "posts/airtable-alternativen" >}}).

{{< faq "Wie hoch ist das Datensatzlimit von Airtable?" >}}
1.000 Datensätze pro Base im Free-Tarif, 50.000 in Team und 125.000 in Business (Stand: 8. Dezember 2026). Für Enterprise Scale veröffentlicht Airtable keine Zahl. HyperDB, nur in Enterprise Scale verfügbar, speichert bis zu 100 Millionen Datensätze pro Tabelle außerhalb der Base.
{{< /faq >}}

{{< faq "Gilt das Limit pro Tabelle oder pro Base?" >}}
Pro Base. Alle Datensätze in allen Tabellen einer Base zählen zum Limit.
{{< /faq >}}

{{< faq "Was passiert, wenn das Limit erreicht ist?" >}}
Sie können keine neuen Datensätze und Anhänge hinzufügen. Ihre vorhandenen Daten werden nicht gelöscht. Formulare, Automationen und Integrationen, die Datensätze anlegen, funktionieren erst wieder, wenn Sie Platz schaffen oder den Tarif wechseln.
{{< /faq >}}

{{< faq "Welche Airtable-Alternative hat kein Datensatzlimit?" >}}
SeaTable. Mit dem Big-Data-Speicher im Enterprise-Tarif nimmt eine Base beliebig viele Zeilen auf. Bis zu 100.000 Zeilen pro Base bearbeiten Sie in normalen Ansichten gemeinsam in Echtzeit; darüber hinaus werden Zeilen in Big-Data-Ansichten gespeichert, durchsucht und ausgewertet. Selbst gehostet haben auch Baserow und NocoDB kein Zeilenlimit.
{{< /faq >}}

{{< faq "Wie ziehe ich eine volle Airtable-Base zu SeaTable um?" >}}
Wählen Sie beim Anlegen einer Base in SeaTable „Von Airtable importieren“. Sie brauchen die Base-ID und ein persönliches Zugriffstoken von Airtable. Alle Tabellen, Zeilen samt Anhängen, Ansichten und die meisten Spaltentypen werden übernommen. Formeln, Automationen und Interfaces richten Sie neu ein.
{{< /faq >}}

## Quellen

Abgerufen am 8. Dezember 2026.

- **Airtable:** [Tarife](https://support.airtable.com/docs/airtable-plans), [Preise](https://airtable.com/pricing), [HyperDB](https://www.airtable.com/platform/hyperdb), [HyperDB in Airtable](https://support.airtable.com/articles/3743959677-hyperdb-in-airtable)
- **Baserow:** [Preise](https://baserow.io/pricing)
- **NocoDB:** [Preise](https://nocodb.com/pricing)
- **Teable:** [Preise](https://teable.ai/pricing)
- **SmartSuite:** [Preise](https://www.smartsuite.com/pricing)
- **Grist:** [Preise](https://www.getgrist.com/pricing/)
- **SeaTable:** [Preise]({{< relref "pages/prices" >}}), [Big Data]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}), [Einschränkungen von Big Data]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})

## Änderungsprotokoll

- **8. Dezember 2026:** Erste Fassung.
