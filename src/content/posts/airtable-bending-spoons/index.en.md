---
title: 'Airtable and Bending Spoons: what customers should know now'
description: "Bending Spoons has owned Airtable since September 2026. What has changed since then, what the company has done after earlier acquisitions, how to export all your data from Airtable – and how to decide whether to wait or switch."
date: 2026-12-11
author: 'cdb'
url: '/airtable-bending-spoons'
color: '#f2d3c0'
categories:
    - 'best-practice'
tags:
    - 'Tools & Plugins'
seo:
    title: 'Airtable after the Bending Spoons takeover: what to know'
    description: "Airtable after the takeover by Bending Spoons: facts with sources, layoffs, official statements on pricing, how to export all data from Airtable and a checklist for deciding whether to switch."
register:
   show: true
---

**As of December 11, 2026.** We will update this article when Airtable or Bending Spoons announce changes. All sources are linked in the text and listed at the end.

> **About this article:** We are the maker of SeaTable, which is also an alternative to Airtable. This article is meant as a factual overview for Airtable customers. We only report what is documented, and we recommend switching only where it makes sense for you.

## In a nutshell

- **The acquisition:** Bending Spoons completed its acquisition of Airtable on September 4, 2026.
- **Since then:** in October 2026, Bending Spoons announced job cuts at Airtable; it did not disclose a total number. Airtable told customers that nothing changes in their plan, price or service for now.
- **The track record:** after earlier acquisitions such as Evernote, WeTransfer and Vimeo, Bending Spoons cut staff significantly; at Evernote, it also restricted the free plan.
- **Your data:** Airtable has no one-click export of a whole base. You export each table as CSV, download attachments separately and rebuild automations and interfaces elsewhere.
- **Our recommendation:** export your data as a precaution, check your contract terms – and decide calmly.

## What happened

Bending Spoons, the Milan-based software group, announced the acquisition of Airtable on August 4, 2026, for an enterprise value of 1.285 billion US dollars in cash ([TechCrunch](https://techcrunch.com/2026/08/04/bending-spoons-to-buy-airtable-for-1-28b/), [Reworked](https://www.reworked.co/digital-workplace/bending-spoons-acquires-airtable-for-1285b/)). The deal closed on September 4, 2026; Bending Spoons acquired all shares of Airtable ([Bending Spoons](https://investors.bendingspoons.com/newsroom/bending-spoons-completes-acquisition-of-airtable)).

Bending Spoons says it will invest "heavily in Airtable's product, customer support, and go-to-market capabilities" ([Airtable newsroom](https://www.airtable.com/newsroom/airtable-joins-bending-spoons)). The press releases do not mention pricing.

## What has changed since then

**Layoffs.** In October 2026, Bending Spoons announced job cuts at Airtable. According to Business Insider and InformationWeek, a "large part" of the workforce is affected ([Business Insider](https://www.businessinsider.com/airtable-layoffs-job-cuts-bending-spoons-2026-10), [InformationWeek](https://www.informationweek.com/it-strategy/airtable-s-post-acquisition-layoffs-put-vendor-risk-in-focus)). The company did not disclose a number. According to a notice to the California authorities, 190 employees at the San Francisco headquarters are affected ([San Francisco Inquirer](https://sfinquirer.com/2026/10/27/airtable-warn-layoffs-190-bending-spoons/)).

**Official statement to customers.** On its 2026 roadmap page, Airtable writes: "For customers, nothing changes in your plan, price, or service." Customer engagement and support teams "remain in full force" ([Airtable roadmap](https://www.airtable.com/whatsnew/roadmap-2026)). The page does not say how long this applies.

**Product.** The roadmap announces improvements to core features, an upgraded AI assistant, a more capable MCP server, agent permissions, an audit log and work on reliability ([Airtable roadmap](https://www.airtable.com/whatsnew/roadmap-2026)). Engineers, product managers and designers from Bending Spoons have joined the Airtable team.

**Prices and plans.** As of December 11, 2026, we have found no announced change to Airtable's prices, plans or limits.

## What Bending Spoons did after earlier acquisitions

Bending Spoons has bought several well-known apps in recent years. The pattern after these acquisitions is well documented:

- **Evernote** (2022): 129 layoffs in February 2023, most US staff in July 2023, and operations moved to Europe ([Engadget](https://www.engadget.com/evernote-is-relocating-to-europe-after-laying-off-most-of-its-us-workforce-205012133.html)). From December 2023, free users were limited to 50 notes and one notebook ([TechCrunch](https://techcrunch.com/2023/11/29/its-official-evernote-will-restrict-free-users-to-50-notes)).
- **WeTransfer** (2024): plans to lay off 75 percent of staff ([TechCrunch](https://techcrunch.com/2024/09/08/bending-spoons-plans-to-lay-off-75-of-wetransfer-staff-after-acquisition)).
- **Vimeo** (2025): layoffs affecting a large part of the workforce in January 2026 ([TechCrunch](https://techcrunch.com/2026/01/22/vimeo-starts-layoffs-after-acquisition-by-bending-spoons)).

This does not mean the same will happen at Airtable. It does mean that customers should know how to get their data out.

## How to export all your data from Airtable

Airtable has no button that exports a whole base: "An Airtable base cannot be downloaded as a single file", and each table is exported separately as one CSV ([Airtable support](https://support.airtable.com/articles/7403739720-creating-and-managing-airtable-bases)).

### Step 1: Prepare a view per table

For each table, create a grid view without filters and with all fields visible. Only visible fields are exported, and filters leave out records ([Airtable support](https://support.airtable.com/articles/5189551686-getting-started-with-airtable-views)).

### Step 2: Download each table as CSV

Click the arrow next to the view name and choose **Download CSV**. This works in the web and desktop app, not on mobile. For Excel, open the CSV in Excel and save it as .xlsx; there is no direct Excel export ([Airtable support](https://support.airtable.com/articles/5189551686-getting-started-with-airtable-views)).

### Step 3: Download attachments separately

In the CSV, attachments only appear as file names and links. These download links expire a few hours after they are generated, so download the files promptly ([Airtable support](https://support.airtable.com/docs/airtable-attachment-url-behavior)). Airtable has no bulk download; it recommends a script in the Scripting extension, and there are paid extensions for this ([Airtable support](https://support.airtable.com/articles/9139007724-attachment-fields-in-airtable)).

### Step 4: Document what the CSV does not contain

The CSV export does not include record comments, field descriptions, the base guide or data that only exists in extensions ([Airtable support](https://support.airtable.com/articles/5189551686-getting-started-with-airtable-views)). Automations, interfaces and the structure of linked tables are also not part of a CSV file. Take screenshots or notes of your automations, interfaces, field types and links between tables before you leave.

### Other ways to get your data out

- **Web API:** developers can read all records through the API, 100 records per request. The Free plan is limited to 1,000 API calls per month, the Team plan to 100,000 ([Airtable API](https://airtable.com/developers/web/api/list-records), [API limits](https://support.airtable.com/articles/7735693959-managing-api-call-limits-in-airtable)).
- **eDiscovery API:** exports a whole base as JSON or CSV including comments, but only on the Enterprise Scale plan and only for admins ([Airtable support](https://support.airtable.com/articles/7344195209-ediscovery-apis-in-airtable)).
- **Base snapshots:** useful as a backup inside Airtable, but they can only be restored as a new base in Airtable, not downloaded ([Airtable support](https://support.airtable.com/docs/taking-and-restoring-base-snapshots)).
- **Third-party tools:** several backup and export tools for Airtable exist; check their data protection terms before granting access.

Note that Enterprise admins can restrict CSV downloads ([Airtable support](https://support.airtable.com/docs/settings-airtable-admin-panel)). If the download option is missing, ask your admin.

## Wait or switch? A checklist

Nothing forces you to act today. These questions help you decide:

1. **How business-critical is Airtable for you?** The more processes depend on it, the more important an up-to-date export and a fallback plan become.
2. **When does your contract renew, and on what terms?** Check notice periods and whether prices are fixed for the term.
3. **Are your data exportable today?** Test the export described above with your largest base, including attachments.
4. **What would you have to rebuild?** List automations, interfaces, scripts and integrations – these determine how much a switch costs.
5. **What are your requirements for a new tool?** For example hosting in the EU, self-hosting, record limits or price per user.

If you decide to switch, our [comparison of the best Airtable alternatives]({{< relref "posts/airtable-alternativen" >}}) shows which tools fit which needs. If your bases are hitting their limits, read [what to do when an Airtable base is full]({{< relref "posts/airtable-record-limits" >}}). SeaTable is one of these alternatives: it can import Airtable bases directly, runs in the cloud in Germany or on your own server.

## FAQ

{{< faq "Who owns Airtable now?" >}}
Since September 4, 2026, Airtable has belonged to Bending Spoons, a software group based in Milan. Bending Spoons acquired all shares in an all-cash transaction.
{{< /faq >}}

{{< faq "Will Airtable raise its prices?" >}}
As of December 11, 2026, no price changes have been announced. Airtable writes that nothing changes in customers' plans, prices or service, without saying for how long. After the Evernote acquisition, Bending Spoons restricted the free plan.
{{< /faq >}}

{{< faq "Can I export a whole Airtable base?" >}}
Not as a single file. You export each table as CSV from a view without filters, download attachments separately and document automations and interfaces yourself. Only the eDiscovery API on the Enterprise Scale plan exports a whole base at once.
{{< /faq >}}

{{< faq "Do attachment links in the CSV export expire?" >}}
Yes. The download links for attachments expire a few hours after they are generated. Download the files right after the export.
{{< /faq >}}

{{< faq "Should I leave Airtable now?" >}}
Not necessarily. Export your data as a precaution, check your contract and list what you would have to rebuild. Then decide based on your requirements, not on the news.
{{< /faq >}}

## Sources

Checked on December 11, 2026.

- Bending Spoons: [Completion of the acquisition](https://investors.bendingspoons.com/newsroom/bending-spoons-completes-acquisition-of-airtable), September 4, 2026
- Airtable: [Airtable joins Bending Spoons](https://www.airtable.com/newsroom/airtable-joins-bending-spoons), September 4, 2026; [Roadmap 2026](https://www.airtable.com/whatsnew/roadmap-2026)
- TechCrunch: [Bending Spoons to buy Airtable](https://techcrunch.com/2026/08/04/bending-spoons-to-buy-airtable-for-1-28b/), August 4, 2026
- Reworked: [Bending Spoons acquires Airtable](https://www.reworked.co/digital-workplace/bending-spoons-acquires-airtable-for-1285b/), August 4, 2026
- Business Insider: [Airtable's new owner is laying off a 'large part' of its team](https://www.businessinsider.com/airtable-layoffs-job-cuts-bending-spoons-2026-10), October 12, 2026
- InformationWeek: [Airtable's post-acquisition layoffs](https://www.informationweek.com/it-strategy/airtable-s-post-acquisition-layoffs-put-vendor-risk-in-focus), October 15, 2026
- San Francisco Inquirer: [Airtable WARN layoffs](https://sfinquirer.com/2026/10/27/airtable-warn-layoffs-190-bending-spoons/), October 27, 2026
- Earlier acquisitions: [Engadget (Evernote)](https://www.engadget.com/evernote-is-relocating-to-europe-after-laying-off-most-of-its-us-workforce-205012133.html), [TechCrunch (Evernote)](https://techcrunch.com/2023/11/29/its-official-evernote-will-restrict-free-users-to-50-notes), [TechCrunch (WeTransfer)](https://techcrunch.com/2024/09/08/bending-spoons-plans-to-lay-off-75-of-wetransfer-staff-after-acquisition), [TechCrunch (Vimeo)](https://techcrunch.com/2026/01/22/vimeo-starts-layoffs-after-acquisition-by-bending-spoons)
- Airtable support: [Bases](https://support.airtable.com/articles/7403739720-creating-and-managing-airtable-bases), [Views and CSV export](https://support.airtable.com/articles/5189551686-getting-started-with-airtable-views), [Attachment URLs](https://support.airtable.com/docs/airtable-attachment-url-behavior), [Attachment fields](https://support.airtable.com/articles/9139007724-attachment-fields-in-airtable), [API limits](https://support.airtable.com/articles/7735693959-managing-api-call-limits-in-airtable), [eDiscovery API](https://support.airtable.com/articles/7344195209-ediscovery-apis-in-airtable), [Snapshots](https://support.airtable.com/docs/taking-and-restoring-base-snapshots), [Admin panel](https://support.airtable.com/docs/settings-airtable-admin-panel)
- Airtable API: [List records](https://airtable.com/developers/web/api/list-records)
