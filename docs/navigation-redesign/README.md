# Umbau der Navigation

Stand: 2026-12-01. Umgesetzt in Hugo (Branch `navigation-redesign-de`) für alle sechs Sprachen; die alte Navigation ist entfernt.
`navigation-mockup.html` ist die einzige Quelle für Design, Texte, Icons und Linkziele
(direkt bearbeiten, es gibt keinen Generator; Schriften und Bilder sind eingebettet).
Ansehen: Datei im Browser öffnen. Menülinks zeigen auf http://localhost:1313.

## Vorgehen
1. Deutsch, Desktop und mobil: umgesetzt und abgenommen.
2. Die fünf weiteren Sprachen: umgesetzt. Portugiesisch durchgehend europäisch (pt-PT).
3. Hilfe-Header: Mobilmenü auf Login und Registrierung gekürzt.
4. Nicht Teil dieses Umbaus: Der Footer wird in einem eigenen PR umgebaut (dort auch "Alle Alternativen im Vergleich").

## Entschieden
- Vorbild airtable.com, in SeaTable-Optik. Hauptpunkte: Plattform, KI, Airtable-Alternative, Lösungen, Ressourcen, Preise.
- Fünf Panels, "Preise" ist ein Direktlink. Keine zweite Ebene.
- Öffnen per Klick. Schließen per Klick, Esc oder Klick auf den abgedunkelten Hintergrund.
- Panel links, feste Breite (Liste 620 px, Teaser 520 px), volle Höhe, einspaltige Liste, scrollt intern.
- Ein fester, optionaler Teaser pro Panel.
- Abstände "mittel": Titel 20 px, Beschreibung 15 px. Icons immer an.
- Header 100 % Breite, Hauptpunkte links am Logo, rechts unverändert Login, Registrierung, Sprachwahl.
- Header oben transparent, bei offenem Panel oder nach dem Scrollen weiß.
- Smart sticky: blendet erst ab 500 px aus und nach 200 px Abwärtsscrollen am Stück, beim Hochscrollen sofort wieder ein.
- Dezente Animationen, bei "prefers-reduced-motion" keine.
- Mobil (unter 1280 px): Drill-down mit "Zurück", ohne Teaser.
- Teaser-Hintergrund "Hell + Schein". Icon-Farbe Blau.

## Entschieden am 2026-12-01
- Video-Tutorials → https://www.youtube.com/seatable, Feature Requests → https://ideas.seatable.com.
- No-Code-App-Builder → /de/no-code-app-builder (statt Blogartikel /de/app-erstellen).
- KI-App-Builder bleibt beim Hilfeartikel (Release 7.0 ist draußen, kein Übergang mehr).
- "Zugriffsrechte bis auf Zeilenebene" bleibt so.
- Teaser-Texte und Icons bleiben wie im Mockup. Teaser-Bilder aus `src/themes/seatable/static/images/`:
  KI landing-page-ki-01, Airtable-Alternative landing-page-alternativen-01,
  Lösungen landing-page-alternativen-03, Ressourcen landing-page-alternativen-02,
  Plattform landing-page-individuell-01.
- "Alle Alternativen im Vergleich" (/de/alternativen) kommt in den Footer; der Footer wird in einem eigenen PR umgebaut.

## Offen
- Nichts für den deutschen Bau.

## Umsetzung
- Inhalt: `src/config/_default/menus.<lang>.toml` (Menü `main`), in allen sechs Sprachen gleich aufgebaut (gleiche Identifier, Linkziele, Icons, Teaserbilder).
  Deutsch ist die Vorlage; die anderen Sprachen sind Übersetzungen davon. Gruppen, Beschreibung, Icon, Anker und Teaser stehen in `params`.
- Markup und JavaScript: `layouts/partials/header/basic.html` (Alpine), Styles: `.snav*` am Ende von `assets/css/styles.css`.
- Anker auf der Funktionsseite (neuer Block-Parameter `anchor` in content-9, -12, -13), je Sprache im Menü als `fragment`:
  de datenbank/automatisierung/teamwork, en und ru database/automation/teamwork,
  fr base-de-donnees/automatisation/travail-en-equipe, es base-de-datos/automatizacion/trabajo-en-equipo,
  pt base-de-dados/automatizacao/trabalho-em-equipa.
- Neuer Menüpunkt: in allen sechs `menus.<lang>.toml` mit gleichem Identifier ergänzen. Texte der Navigation (`navigation.*`) in `i18n/<lang>.yaml`.
- Bei 1280 px passt der Header in allen Sprachen in eine Zeile (knappste: Spanisch). Russisch: Login heißt jetzt kurz "Войти".

## Hinweise für die Umsetzung
- `basic-docs.html` (Hilfe) ist ein eigener Header ohne Hauptmenü. Sein Mobilmenü enthält nur Login und Registrierung
  (entschieden 2026-12-01); die Sprachwahl steht im Header, zur Website führt das Logo.
- Mehrere Heroes ziehen ihren Hintergrund mit `top-[-120px]` unter den Header: Headerhöhe beachten, alle Seitentypen prüfen.
- `/de/funktionen` hat nur generische IDs (`content-9`). Für No-Code-Datenbank, Workflow-Automatisierung und Teamwork stabile Anker ergänzen.
- Der fixierte Lesefortschritt (`baseof.html`) muss über dem Header bleiben. Sprungmarken brauchen Abstand nach oben.
- PostHog-Attribute an Login und Registrierung erhalten.
- Bei 1280 px ist der Header schon auf Deutsch knapp, andere Sprachen prüfen.
- Scrollsperre bei offenem Panel: den weißen Streifen rechts (scrollbar-gutter) sauberer lösen.
