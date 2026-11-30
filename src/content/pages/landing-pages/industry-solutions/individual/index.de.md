---
title: 'Workflow Management: Abläufe dort automatisieren, wo Ihre Daten liegen'
description: ''
seo:
    title: 'Workflow-Automatisierung ohne Code | SeaTable'
    description: 'Tabellen-Workflows ohne Code automatisieren: Benachrichtigung bei Statusänderung, E-Mails, Freigaben mit Zeilensperre und KI-Aktionen. Kostenlos starten, Hosting in Deutschland, auch selbst hostbar.'
date: '2025-04-03'
lastmod: '2026-11-30'
url: '/de/workflow-management'

sections:
    - name: hero-5
      weight: 1
      subtitle: Workflow Management mit SeaTable
      title: "Abläufe automatisieren, wo Ihre Daten liegen"
      text: Anfragen, Bestellungen, Urlaubsanträge, Onboarding – viele Abläufe leben in Tabellen. SeaTable ist eine **No-Code-Datenbank mit eingebauten Automationen**. Ändert sich ein Status, benachrichtigt SeaTable die zuständige Person, verschickt E-Mails, sperrt freigegebene Einträge oder legt Folgeaufgaben an. **Ohne Code und ohne Zusatzwerkzeug.** Sie starten kostenlos. Die Cloud wird in Deutschland gehostet, und SeaTable lässt sich auch selbst betreiben.
      classes:
          - bg-green-100
      template: a4065ce03d4d4bd5959c
      buttons:
          - label: Kostenlos starten
            link: 'pages/registration'
            style: primary
          - label: Funktionen kennenlernen
            link: pages/functions

    - name: "content-4"
      weight: 2
      title: Was SeaTable bei Workflows automatisiert
      subtitle: Auslöser und Aktionen
      text: 'Jede Automation besteht aus einem Auslöser und einer oder mehreren Aktionen. Beides richten Sie mit wenigen Klicks im Automations-Editor ein.'
      items:
          - icon: wand-magic-sparkles
            headline: Vier Auslöser
            text: 'Eine Automation startet, wenn eine Zeile hinzugefügt oder geändert wird – auf Wunsch nur bei bestimmten Bedingungen wie „Status = Zur Freigabe“. Oder sie läuft zu einer geplanten Zeit: täglich, wöchentlich oder monatlich.'
          - icon: list-check
            headline: 17 Aktionen
            text: 'Benachrichtigung senden, E-Mail mit Spaltenwerten verschicken, Eintrag bearbeiten oder sperren, Zeilen in anderen Tabellen anlegen, PDF erzeugen, Python-Skript ausführen, Termine im Google Kalender verwalten und mehr.'
          - icon: bell
            headline: Benachrichtigungsregeln
            text: 'Unabhängig von Automationen informieren Benachrichtigungsregeln Ihr Team, wenn Einträge neu sind, sich ändern oder eine Deadline naht. Empfänger können direkt aus einer Personenspalte kommen, z. B. die zuständige Person.'
          - icon: pencil
            headline: Formulare als Eingang
            text: 'Anträge, Anfragen und Bestellungen kommen über Webformulare direkt in die Tabelle. Jeder neue Eintrag kann sofort eine Automation auslösen, etwa eine Benachrichtigung an die Teamleitung.'
          - icon: lock
            headline: Rechte und Zeilensperre
            text: 'Legen Sie fest, wer welche Tabellen, Ansichten und Spalten sehen oder bearbeiten darf. Freigegebene Einträge sperrt eine Automation, sodass sie nachträglich nicht mehr verändert werden (ab Plus).'
          - icon: robot
            headline: KI-Aktionen
            text: 'Lassen Sie Texte zusammenfassen oder klassifizieren, Angaben aus Texten und Dateien extrahieren oder Text in Bildern per OCR erkennen – als Schritt in einer Automation. Mehr auf der Seite [KI-Automatisierung]({{< relref "pages/landing-pages/use-cases/ai-automations" >}}).'

    - name: content-12
      weight: 3
      classes:
          - curved
      title: Wenn die Tabelle zum Prozess wird
      subtitle: Für tabellenbasierte Abläufe
      description: 'Viele Abläufe beginnen als Excel- oder Google-Sheets-Liste: Wer hat was beantragt, wer ist zuständig, was ist der Stand? Sobald Status, Zuständigkeiten und Freigaben dazukommen, stößt die Tabellenkalkulation an Grenzen. In der No-Code-Datenbank SeaTable behalten Sie die vertraute Tabellenoberfläche und ergänzen, was ein Ablauf braucht:'
      items:
          - text: Status als Auswahlspalte, Zuständige als Personenspalte
          - text: Automatische Benachrichtigung und E-Mail bei jeder Statusänderung
          - text: Ansichten pro Rolle, z. B. „Meine offenen Anträge“
          - text: Verknüpfte Tabellen statt Kopien, z. B. Anträge und Mitarbeitende
          - text: Änderungsverlauf je Zeile – nachvollziehbar, wer wann was geändert hat
      image: /images/landing-page-individuell-01.png
      image_alt: 'SeaTable Workflow: Kanban-Ansicht mit Status „waiting for approval“, Automations-Editor mit Auslöser und Aktionen sowie Statistik'

    - name: "content-13"
      weight: 4
      classes:
          - curved
          - bg-gray-100
      title: Genehmigungsprozess ohne Code
      subtitle: Schritt für Schritt
      description: 'Urlaubsanträge, Bestellanforderungen, Reisekosten, Vertragsentwürfe: Viele Freigaben folgen demselben Muster. In SeaTable bauen Sie es mit einem Formular, einer Statusspalte und zwei Automationen – ohne Code und ohne Zusatzwerkzeug. Fertig eingerichtet finden Sie das Muster in der Vorlage [Urlaubsverwaltung]({{< relref "templates/human-resources/holiday-request-management" >}}).'
      box-position: [right!]
      items:
      - headline: '1. Antrag stellen'
        text: 'Der Antrag kommt per Webformular in die Tabelle, mit Status „Beantragt“. Eine Personenspalte legt fest, wer genehmigt – fest eingetragen oder je nach Abteilung.'
      - headline: '2. Genehmigende Person informieren'
        text: 'Eine Benachrichtigungsregel oder Automation meldet jeden neuen Antrag an die Person aus der Spalte „Genehmigt durch“. Eine eigene Ansicht zeigt ihr nur die offenen Anträge.'
      - headline: '3. Entscheiden und sperren'
        text: 'Die genehmigende Person setzt den Status auf „Genehmigt“ oder „Abgelehnt“. Eine Automation sperrt genehmigte Einträge, damit sie nicht mehr verändert werden ([Zeilensperre]({{< relref "help/base-editor/automationen/beispiel-zeilen-per-automation-sperren" >}}), ab Plus).'
      - headline: '4. Ergebnis melden und nachweisen'
        text: 'Dieselbe Automation schickt der antragstellenden Person eine E-Mail mit dem Ergebnis. Die Adresse kommt aus einer Spalte, das funktioniert also auch ohne SeaTable-Konto. Der Änderungsverlauf jeder Zeile zeigt, wer wann entschieden hat.'

    - name: "content-5"
      weight: 5
      items:
      - title: Benachrichtigung bei Statusänderung
        subtitle: Beispiel 1
        text: 'Ein Team sammelt Anfragen in einer Tabelle. Wechselt der Status auf „In Prüfung“, erhält die Person aus der Spalte „Zuständig“ eine Benachrichtigung. Die anfragende Person bekommt eine E-Mail mit dem aktuellen Stand; die Adresse kommt direkt aus einer Spalte der Tabelle. Eingerichtet ist das mit einer Automation: Auslöser „Zeile geändert“ mit Bedingung auf die Statusspalte, Aktionen „Benachrichtigung senden“ und „E-Mail senden“. Anleitung: [Benachrichtigungen per Automation versenden]({{< relref "help/base-editor/automationen/benachrichtigungen-per-automation-versenden" >}}).'
      - title: Zeitpunkte erfassen
        subtitle: Beispiel 2
        text: 'Wann wurde ein Auftrag angenommen, wann erledigt? Eine Automation trägt bei jeder Statusänderung automatisch Datum und Uhrzeit in eine eigene Spalte ein. So sehen Sie später, wie lange ein Vorgang in welchem Schritt lag. Anleitung: [Zeitpunkte einer Statusänderung erfassen]({{< relref "help/base-editor/automationen/beispiel-zeitpunkte-einer-statusaenderung-mit-einer-automation-erfassen" >}}).'
      - title: Wiederkehrende Abläufe
        subtitle: Beispiel 3
        text: 'Jeden Montag legt eine geplante Automation die Aufgaben der Woche an, jeden Monatsersten erzeugt eine Automation aus einem Berichtsdesign ein PDF und verschickt es per E-Mail. Einträge, deren Frist abgelaufen ist, erinnern per Benachrichtigungsregel automatisch an die Deadline.'
      - title: Wenn fremde Apps dazukommen
        subtitle: Beispiel 4
        text: 'Soll ein neuer Eintrag in SeaTable auch eine Nachricht in Slack auslösen oder einen Kontakt im CRM anlegen, verbinden Sie SeaTable mit [n8n]({{< relref "help/integrationen/n8n" >}}), Zapier oder Make. Für eigene Systeme stehen [Webhooks]({{< relref "help/integrationen/webhooks" >}}) und die API bereit.'

    - name: 'content-11'
      weight: 6
      classes:
          - curved
          - bg-gray-100
      title: Erst skizzieren, dann umsetzen
      subtitle: Abläufe gemeinsam planen
      items:
          - text: 'Bevor eine Automation läuft, muss der Ablauf klar sein: Wer startet ihn, welche Schritte gibt es, wer entscheidet? Skizzieren Sie den Ablauf gemeinsam auf dem Whiteboard in SeaTable und setzen Sie ihn danach in derselben Base mit Tabellen, Formularen und Automationen um. Alle arbeiten in Echtzeit an denselben Daten.'
          - text: 'Wie Sie die Zusammenarbeit im Team gestalten, zeigt der [Online-Kurs 3]({{< relref "help/online-courses/online-kurs-3" >}}) an praktischen Beispielen.'
      image: /images/landing-page-individuell-02.png
      image_position: left
      image_alt: 'Whiteboard in SeaTable: Team skizziert Ziel, Ursachen und Ideen gemeinsam in Echtzeit'

    - name: 'content-10'
      weight: 7
      title: 'Zapier, Make und n8n als Ergänzung'
      subtitle: 'Integration'
      description: 'Für Abläufe innerhalb Ihrer Daten brauchen Sie kein Zusatzwerkzeug. Sollen andere Anwendungen eingebunden werden, verbinden Sie SeaTable mit Zapier, Make oder n8n – oder direkt über API und Webhooks.'
      items:
      - title: Benachrichtigung bei Statusänderung
        subtitle: Beispiel 1
        text: 'Ein Team sammelt Anfragen in einer Tabelle. Wechselt der Status auf „In Prüfung“, erhält die Person aus der Spalte „Zuständig“ eine Benachrichtigung. Die anfragende Person bekommt eine E-Mail mit dem aktuellen Stand. Eingerichtet ist das mit einer Automation: Auslöser „Zeile geändert“ mit Bedingung auf die Statusspalte, Aktionen „Benachrichtigung senden“ und „E-Mail senden“. Anleitung: [Benachrichtigungen per Automation versenden]({{< relref "help/base-editor/automationen/benachrichtigungen-per-automation-versenden" >}}).'
      - title: Freigabe mit Sperre
        subtitle: Beispiel 2
        text: 'Ein Antrag kommt per Formular, die Teamleitung wird benachrichtigt und setzt den Status auf „Genehmigt“ oder „Abgelehnt“. Eine zweite Automation sperrt genehmigte Einträge und informiert die antragstellende Person. So funktioniert die Vorlage [Urlaubsverwaltung]({{< relref "templates/human-resources/holiday-request-management" >}}). Anleitung: [Zeilen per Automation sperren]({{< relref "help/base-editor/automationen/beispiel-zeilen-per-automation-sperren" >}}).'
      - title: Wiederkehrende Abläufe
        subtitle: Beispiel 3
        text: 'Jeden Montag legt eine geplante Automation die Aufgaben der Woche an, jeden Monatsersten erzeugt eine Automation aus einem Berichtsdesign ein PDF und verschickt es per E-Mail. Einträge, deren Frist abgelaufen ist, erinnern per Benachrichtigungsregel automatisch an die Deadline.'
      - title: Wenn fremde Apps dazukommen
        subtitle: Beispiel 4
        text: 'Soll ein neuer Eintrag in SeaTable auch eine Nachricht in Slack auslösen oder einen Kontakt im CRM anlegen, verbinden Sie SeaTable mit [n8n]({{< relref "help/integrationen/n8n" >}}), Zapier oder Make. Für eigene Systeme stehen [Webhooks]({{< relref "help/integrationen/webhooks" >}}) und die API bereit.'

    - name: banner-2
      weight: 8
      title: Automatisieren Sie Ihren ersten Ablauf – kostenlos
      buttons:
          - label: Jetzt registrieren und loslegen
            link: pages/registration

    - name: 'content-4'
      weight: 9
      title: Beispiele für Workflows mit SeaTable
      subtitle: Vorlagen zum Start
      text: 'Starten Sie mit einer Vorlage und passen Sie Felder, Status und Automationen an Ihren Ablauf an:'
      items:
          - icon: circle-check
            headline: Urlaubsanträge
            text: 'Urlaub per Formular beantragen, die Teamleitung wird benachrichtigt und genehmigt. Der Resturlaub wird automatisch neu berechnet.'
            link: templates/human-resources/holiday-request-management
          - icon: money-check-dollar
            headline: Reisekosten
            text: 'Dienstreisen und Belege per Formular erfassen, Pauschalen automatisch berechnen und die Abrechnung prüfen und freigeben lassen.'
            link: templates/human-resources/expenses-reimbursement
          - icon: tag
            headline: Einkauf
            text: 'Bestellungen per Webformular aus einem zentralen Produktkatalog, mit Lieferanten und Auswertungen in Echtzeit.'
            link: templates/operations/indirect-procurement
          - icon: people-group
            headline: Recruiting
            text: 'Bewerbungen in einer Pipeline verfolgen, Interviews planen und Benachrichtigungen bei Statuswechseln einrichten.'
            link: templates/human-resources/hr-recruiting
          - icon: building
            headline: Projekte
            text: 'Projektpläne und Aufgaben mit Status, Zuständigen und Fristen – Benachrichtigungen erinnern an anstehende Deadlines.'
            link: pages/landing-pages/industry-solutions/project-management
          - icon: check
            headline: Vertrieb
            text: 'Deal-Pipelines abbilden und per Automation Folgeaufgaben anlegen oder das Team bei neuen Anfragen benachrichtigen.'
            link: pages/landing-pages/industry-solutions/kundenmanagement

    - name: 'content-3'
      weight: 10
      title: Cloud oder eigener Server
      subtitle: Bereitstellung
      description: 'SeaTable gibt es in drei Varianten:'
      items:
          - headline: SeaTable Cloud
            text: Sofort starten ohne eigene IT-Infrastruktur. Gehostet in Deutschland, mit kostenlosem Tarif für bis zu 25 Benutzer.
            image: /images/template-projektplan.png
            image_alt: 'SeaTable Cloud: Vorlage Projektplan'
          - headline: SeaTable Server
            text: Für Unternehmen, die SeaTable auf eigenen Servern betreiben und die volle Kontrolle über ihre Daten behalten wollen.
            image: /images/template-massnahmenplan.jpg
            image_alt: 'SeaTable Server: Vorlage Maßnahmenplan'
          - headline: SeaTable Dedicated
            text: Eine eigene, von SeaTable betriebene Umgebung – die Einfachheit der Cloud mit eigenen Limits.
            image: /images/asana-dedicated.jpg
            image_alt: 'SeaTable Dedicated: eigene Umgebung für Ihr Unternehmen'

    - name: "content-4"
      weight: 11
      title: Datenschutz und Sicherheit
      subtitle: DSGVO
      text: ""
      items:
      - icon: shield
        headline: Hosting in Deutschland
        text: "SeaTable Cloud wird in Deutschland gehostet. Auch das KI-Modell für die KI-Aktionen läuft in deutschen Rechenzentren; Ihre Daten gehen nicht an externe KI-Anbieter."

      - icon: user-plus
        headline: Rechte und Freigaben
        text: "Lese- und Schreibrechte für Tabellen, Ansichten und Spalten sowie Zeilensperren schützen sensible Daten und abgeschlossene Vorgänge."

      - icon: fingerprint
        headline: Anmeldung und SSO
        text: "Zwei-Faktor-Authentifizierung für alle; Anmeldung per SAML, OAuth oder LDAP ab Enterprise."

    - name: banner-2
      weight: 12
      title: 'Ihre Tabelle als Workflow – ohne Code'
      buttons:
          - label: Jetzt kostenlos registrieren
            link: pages/registration

    - name: form-contact
      weight: 13
      title: Sie möchten wissen, ob SeaTable zu Ihrem Ablauf passt?
      description: Schicken Sie uns eine Nachricht – wir melden uns zeitnah!

    - name: faq
      weight: 14
      title: FAQ – Workflow Management mit SeaTable
      items:
        - q: 'Was ist Workflow-Automatisierung in SeaTable?'
          a: 'SeaTable ist eine No-Code-Datenbank mit Tabellenoberfläche. Workflows bilden Sie mit Status- und Personenspalten, Formularen und Automationen ab. Eine Automation besteht aus einem Auslöser (Zeile hinzugefügt, Zeile geändert, geplante Zeit, geplante Zeit mit Bedingung) und einer oder mehreren von 17 Aktionen, etwa Benachrichtigung, E-Mail, Eintrag bearbeiten oder sperren, Zeile in anderer Tabelle anlegen, PDF erzeugen oder KI aufrufen. Eine Übersicht bietet der Hilfeartikel [Automations-Aktionen]({{< relref "help/base-editor/automationen/automations-aktionen" >}}).'

        - q: 'Wie richte ich eine automatische Benachrichtigung bei einer Statusänderung ein?'
          a: 'Es gibt zwei Wege. Eine [Benachrichtigungsregel]({{< relref "help/startseite/benachrichtigungen/benachrichtigungsregel-erstellen" >}}) informiert ausgewählte Benutzer oder die Personen aus einer Personenspalte, sobald ein Eintrag nach einer Änderung eine Bedingung erfüllt, z. B. „Status = Erledigt“, oder wenn eine Deadline naht. Eine Automation mit dem Auslöser „Zeile geändert“ kann zusätzlich eine E-Mail mit Werten aus der Zeile verschicken und weitere Aktionen ausführen. Benachrichtigungen erscheinen in SeaTable unter dem Glockensymbol; per E-Mail kommen sie, wenn Benutzer das in ihren Einstellungen aktiviert haben.'

        - q: 'Kann ich Genehmigungen und Freigaben ohne Code abbilden?'
          a: 'Ja, für einfache Freigaben – Schritt für Schritt beschrieben im Abschnitt „Genehmigungsprozess ohne Code“ oben. Ein Antrag kommt per Formular in die Tabelle, die genehmigende Person wird benachrichtigt und setzt den Status. Eine Automation sperrt genehmigte Einträge (Zeilensperre ab Plus) und informiert die antragstellende Person per E-Mail; die Adresse kommt aus einer Spalte der Tabelle. Beispiele sind die Vorlagen Urlaubsverwaltung und Reisekostenabrechnung. Mehrstufige Freigaben mit Vertretungsregeln, Fristen und Eskalation über mehrere Systeme sind die Stärke von spezialisierten Workflow- oder BPM-Plattformen.'

        - q: 'Wie viele Automationen sind in den Tarifen enthalten?'
          a: 'Laut [Preisseite]({{< relref "pages/prices" >}}) pro Monat und Benutzer: Free 100 (fix), Plus 500, Enterprise 5.000, Dedicated unbegrenzt. Unabhängig davon kann jede Automation höchstens 50-mal pro Minute laufen; das betrifft vor allem große Importe. Benachrichtigungsregeln können Sie in jeder Base beliebig viele anlegen.'

        - q: 'Brauche ich zusätzlich Zapier, Make oder n8n?'
          a: 'Für Abläufe innerhalb Ihrer SeaTable-Daten nicht: Benachrichtigungen, E-Mails, Sperren, neue Einträge und KI-Aktionen erledigen die eingebauten Automationen. Zapier, Make oder n8n sind sinnvoll, wenn andere Anwendungen beteiligt sind, z. B. Slack, ein CRM oder ein Buchhaltungssystem. SeaTable lässt sich mit allen drei verbinden, außerdem über API und Webhooks.'

        - q: 'Ist SeaTable eine BPM-Software?'
          a: 'Nein. SeaTable bietet keine Prozessmodellierung nach BPMN und keine Process-Engine. SeaTable eignet sich für Abläufe, die sich als Tabelle mit Status, Zuständigkeiten, Formularen und Automationen abbilden lassen. Für unternehmensweite, systemübergreifende Prozesse mit Modellierung, Simulation und Process Mining sind BPM-Suiten das passendere Werkzeug.'

        - q: 'Wo werden die Daten gehostet, und ist SeaTable DSGVO-konform?'
          a: 'SeaTable Cloud wird in Deutschland gehostet; die Unterauftragnehmer sind auf der Seite [Unterauftragnehmer]({{< relref "pages/legal/subprocessors" >}}) aufgeführt. Das KI-Modell für die KI-Aktionen läuft in deutschen Rechenzentren, die Daten gehen nicht an externe KI-Anbieter. Wer SeaTable auf eigenen Servern betreiben möchte, nutzt SeaTable Server.'

        - q: 'Wie schnell kann ein Team mit SeaTable starten?'
          a: 'Die Oberfläche funktioniert wie eine Tabelle, und mit einer Vorlage starten Sie mit einem fertigen Ablauf, den Sie anpassen. Der Tarif Free ist dauerhaft kostenlos für bis zu 25 Benutzer und enthält Formulare, Automationen und Benachrichtigungsregeln.'
---
