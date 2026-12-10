---
title: "Government open-source workplaces in Europe: a guide"
description: "France has La Suite numérique, Germany has openDesk. This guide shows what the two government workplaces cover, who can use them, where they stop – and when SeaTable, an AI no-code database, is the better alternative for business applications."
seo:
    title: "La Suite numérique and openDesk: a guide for the public sector"
    description: "What France's La Suite numérique (with Grist) and Germany's openDesk cover, who can use them, what they leave out – and when a no-code platform like SeaTable helps."
date: 2026-12-10
author: 'cdb'
url: '/opendesk-la-suite-mijnbureau'
aliases:
    - '/government-open-source-workplaces-europe'
categories:
    - 'best-practice'
tags:
    - 'Public Sector'
    - 'Digital Transformation'
color: '#ebdddc'
register:
   show: true
---

Europe's governments are building their own digital workplaces from open-source software. In France, the interministerial digital directorate DINUM operates La Suite numérique for civil servants. In Germany, the federally owned ZenDiS provides openDesk for the public sector, and in the Netherlands the Ministry of the Interior is building MijnBureau. Both cover email, chat, video calls, files and office documents, and both teams develop some components together.

This guide compares the offerings, shows who can use them and where they stop. It then explains when public bodies need an additional tool for their business applications, and why SeaTable, an AI no-code database, is a good alternative there. We checked the information on December 10, 2026, on the official websites; the sources are listed at the end.

> **About this guide:** We are the maker of SeaTable, an AI no-code database used in public administrations, among others. We describe the government offerings factually and recommend using them where they fit.

## The tools at a glance

| | La Suite numérique (France) | openDesk (Germany) | SeaTable |
|---|---|---|---|
| Operator | DINUM, the French interministerial digital directorate | ZenDiS GmbH, owned by the German federal government | SeaTable GmbH |
| For whom | French state civil servants and invited partners | public sector; current rollout focuses on federal institutions | public bodies and companies, no eligibility rules |
| Main components | Tchap chat, Visio, Docs, files, email, FranceTransfert, Grist | Nextcloud files, OX App Suite email and calendar, Element chat, Jitsi video, Collabora Online office, OpenProject, XWiki, Notes | AI no-code database: data entry apps, automations, AI |
| Tables and databases | Grist (spreadsheet and relational database) | no table or database tool | core of the product |
| Hosting | operated by DINUM in France | on premises, or as SaaS from partners in German data centers | cloud in Germany or on your own servers |

## La Suite numérique: the workplace of the French state

La Suite numérique brings together open-source tools for collaboration: Tchap for instant messaging, Visio for meetings, Docs for collaborative editing, file storage, email and FranceTransfert, plus Grist. According to DINUM, it is used by more than 500,000 civil servants in 15 ministries every month ([La Suite numérique](https://lasuite.numerique.gouv.fr/)).

Access is reserved for French state civil servants and the partners they invite for a public-service mission. La Suite numérique "is not intended for internal use by private companies"; organizations that are not eligible can deploy their own instance of the open-source software.

**Grist** is the data tool of La Suite numérique: a spreadsheet combined with a relational database, with Python formulas and access rules down to individual cells. According to the European Commission's Open Source Observatory, 15 ministries and all 100 French prefectures use it ([OSOR, January 26, 2026](https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/grist-joins-suite-numerique-public-administration)). Its automations (emails and webhooks) are part of the full edition or the Business cloud plan ([Grist help: automations](https://support.getgrist.com/automations/)); there is no separate app builder.

## openDesk: the German workplace for the public sector

openDesk is provided by ZenDiS (Zentrum für Digitale Souveränität der Öffentlichen Verwaltung), a company founded in 2022 and fully owned by the German federal government ([Deutsche Rentenversicherung, July 21, 2026](https://www.deutsche-rentenversicherung.de/Bund/DE/Presse/Pressemitteilungen/pressemitteilungen_aktuell/2026/2026-07-21-ckki-zendis-opendesk.html)). openDesk was launched in October 2024 and combines established open-source products: Nextcloud for files, OX App Suite for email and calendar, Element for chat, Jitsi for video calls, Collabora Online for documents, spreadsheets and presentations, OpenProject for projects, XWiki for knowledge management and a notes module.

The current rollout focuses on federal institutions, but openDesk is designed for the wider public sector, including state and municipal administrations. A free Community Edition can be downloaded from openCoDE and run on your own infrastructure; the Enterprise Edition with support is offered on premises or as SaaS, with prices on request. According to a reply from the German government to the Bundestag in April 2026, the federal administration held 8,756 openDesk licenses at that time ([Bundestag, hib 350/2026](https://www.bundestag.de/presse/hib/kurzmeldungen-1170242)).

## MijnBureau: the Dutch workplace suite

The Dutch Ministry of the Interior and Kingdom Relations (BZK) publishes MijnBureau, "the autonomous digital workplace suite", as open-source software for self-hosting ([MijnBureau](https://minbzk.github.io/mijn-bureau-infra/)). It combines modules from La Suite numérique, such as Docs, Drive and Visio, with Nextcloud for file sharing, Collabora Online for office documents, Element for chat and Keycloak for identity management, plus language models for an AI assistant. Like openDesk, it contains no table or database tool.

## Europe develops together

ZenDiS and DINUM have been working together since early 2024 ([openDesk blog](https://www.opendesk.eu/en/blog/collaborative-software-solutions-public-sector)). Instead of building parallel products, they develop some software jointly: the collaborative editor Docs from La Suite numérique is integrated into openDesk as "Notes". In December 2025, France, Germany, the Netherlands and Italy launched the Digital Commons EDIC, a European consortium for digital commons ([European Commission](https://digital-strategy.ec.europa.eu/en/news/digital-commons-edic-launches-advance-europes-technological-sovereignty)). Luxembourg has since joined, Poland will follow on January 1, 2027, and eight states and regions, including Austria, Denmark and Finland, take part as observers ([Digital Commons EDIC: members](https://digital-commons-edic.eu/members/)). Its first projects aim to make La Suite, openDesk and MijnBureau work together through "shared formats, shared components and deployment methods" ([Digital Commons EDIC: projects](https://digital-commons-edic.eu/projects/)).

## What the government workplaces do not cover

Both workplaces focus on communication, documents and files. Business applications are a different matter:

- **openDesk contains no table, database or no-code tool.** Spreadsheets in Collabora Online are documents, not databases with linked tables and permissions per record. According to the [openDesk FAQ](https://www.opendesk.eu/en/faq), specialized procedures (Fachverfahren) are not yet connected.
- **Grist in La Suite numérique** handles shared tables well, but offers no separate app builder, and its automations require the full edition.
- **Many administrations still run business processes in Excel or Access.** The German state of Schleswig-Holstein, for example, is replacing more than 100 Microsoft Access applications with a low-code platform ([State Government of Schleswig-Holstein, July 7, 2026](https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/_startseite/Artikel2026/III/260707_abloesung_microsoft_access)).

Typical cases for an additional tool: managing municipal property, allocating childcare places, handling parking permits, IT inventories, approvals in several steps, or any organization that has no access to the government offering.

## SeaTable: the alternative for business applications

SeaTable is an AI no-code database. Business teams build their own applications with it: data in linked tables, data entry apps for each role, automations and Python scripts – in the cloud or on your own server. The government workplaces remain in use for what they do best.

- **App builder on all plans:** data entry apps, dashboards and portals with page permissions.
- **Automations in the free plan:** notifications, approvals, PDF documents, Python scripts.
- **AI run by SeaTable itself:** in SeaTable Cloud, the AI chat and AI actions use a language model that SeaTable operates in Exoscale data centers in Germany. Data is not sent to an external AI provider.
- **No eligibility rules:** SeaTable is available to every public body and company, free for up to 25 users in the cloud.
- **Your own infrastructure:** SeaTable Server runs in your data center or with a hosting provider of your choice, with all Enterprise features.

Ready-made templates show what this looks like: [municipal property]({{< relref "templates/public-sector/municipal-property-management" >}}), [childcare center management]({{< relref "templates/public-sector/childcare-center-management" >}}), [resident parking permits]({{< relref "templates/public-sector/resident-parking-permit" >}}) and [smart city]({{< relref "templates/public-sector/smart-city" >}}).

## Examples from the public sector

The [Conseil départemental de la Manche]({{< relref "posts/20241021-customer-story-fr-la-manche" >}}) in France replaced its Excel spreadsheets with SeaTable. Its IT department first tested SeaTable in a sandbox and then deployed it on its own production server for IT inventory, project management and reporting, with finely graded permissions.

[Hcéres]({{< relref "posts/20241021-customer-story-hceres" >}}), the French authority for the evaluation of higher education and research, started with a pilot in one department. Today, several evaluation departments use SeaTable to set up expert committees and prepare evaluations. SeaTable users also include the German Armed Forces (Bundeswehr), Humboldt University of Berlin and the Max Planck Society.

## Which tool for which need?

- **Email, chat, video calls and documents for French civil servants:** La Suite numérique.
- **Shared tables for French civil servants:** Grist in La Suite numérique.
- **A complete open-source workplace for German public administrations:** openDesk.
- **A self-hosted workplace suite built on La Suite modules, as in the Netherlands:** MijnBureau.
- **Business applications with roles, automations and AI, or an organization without access to the government offering:** SeaTable.

More on our page [SeaTable for digital government]({{< relref "pages/landing-pages/industry-solutions/public-service" >}}) and in our [Grist vs. SeaTable comparison]({{< relref "pages/landing-pages/compare/grist-seatable" >}}).

## FAQ

{{< faq "What is the difference between La Suite numérique and openDesk?" >}}
Both are open-source workplaces for the public sector. La Suite numérique is operated by the French state (DINUM) for French civil servants and includes Grist for tables. openDesk is provided by ZenDiS, owned by the German federal government, for the German public sector and combines products such as Nextcloud, OX App Suite, Element, Jitsi and Collabora Online. The two teams develop some components together, such as Docs.
{{< /faq >}}

{{< faq "Which European countries have a government open-source workplace?" >}}
France (La Suite numérique), Germany (openDesk) and the Netherlands (MijnBureau) each have their own open-source workplace suite. Through the Digital Commons EDIC, these countries and further members work on making the suites compatible. Spain announced in February 2026 that it wants to promote open source and openDesk in its public administrations ([Government of Spain, February 24, 2026](https://planderecuperacion.gob.es/noticias/gobierno-presenta-hoja-ruta-acelerar-soberania-digital-espana-prtr)).
{{< /faq >}}

{{< faq "Does openDesk include a database?" >}}
No. openDesk covers email, calendar, chat, video, files, office documents, projects and knowledge management. According to the official component list, there is no table, database or no-code tool. For structured data and business applications, administrations use additional platforms.
{{< /faq >}}

{{< faq "Can companies use La Suite numérique or openDesk?" >}}
La Suite numérique is not intended for internal use by private companies. openDesk is designed for the public sector; its free Community Edition can be downloaded and run by anyone. SeaTable has no eligibility rules and is available to public bodies and companies alike.
{{< /faq >}}

{{< faq "Does SeaTable replace the government workplaces?" >}}
No, it complements them. SeaTable is suited to internal business applications with roles, automations and portals. For email, chat, video calls and documents, the government workplaces remain the right choice.
{{< /faq >}}

## Sources

Checked on December 10, 2026.

- La Suite numérique: [Home and FAQ](https://lasuite.numerique.gouv.fr/), [Grist](https://lasuite.numerique.gouv.fr/produits/grist)
- openDesk: [Product](https://www.opendesk.eu/en/product), [FAQ](https://www.opendesk.eu/en/faq), [Operating models](https://www.opendesk.eu/en/operating-models), [Architecture](https://docs.opendesk.eu/operations/architecture/), [Cooperation with La Suite](https://www.opendesk.eu/en/blog/collaborative-software-solutions-public-sector)
- Deutsche Rentenversicherung: [ZenDiS and openDesk](https://www.deutsche-rentenversicherung.de/Bund/DE/Presse/Pressemitteilungen/pressemitteilungen_aktuell/2026/2026-07-21-ckki-zendis-opendesk.html), July 21, 2026
- German Bundestag: [hib 350/2026](https://www.bundestag.de/presse/hib/kurzmeldungen-1170242), April 27, 2026
- Government of Spain: [Roadmap for digital sovereignty](https://planderecuperacion.gob.es/noticias/gobierno-presenta-hoja-ruta-acelerar-soberania-digital-espana-prtr), February 24, 2026
- MijnBureau: [Documentation](https://minbzk.github.io/mijn-bureau-infra/)
- Digital Commons EDIC: [Members](https://digital-commons-edic.eu/members/), [Projects](https://digital-commons-edic.eu/projects/)
- European Commission: [Digital Commons EDIC launches](https://digital-strategy.ec.europa.eu/en/news/digital-commons-edic-launches-advance-europes-technological-sovereignty)
- European Commission Open Source Observatory (OSOR): [Grist joins the Suite Numérique](https://interoperable-europe.ec.europa.eu/collection/open-source-observatory-osor/news/grist-joins-suite-numerique-public-administration), January 26, 2026
- State of Schleswig-Holstein: [Replacing Microsoft Access](https://www.schleswig-holstein.de/DE/landesregierung/ministerien-behoerden/I/_startseite/Artikel2026/III/260707_abloesung_microsoft_access), July 7, 2026
- Grist: [Automations](https://support.getgrist.com/automations/)
