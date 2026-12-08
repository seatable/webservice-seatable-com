---
title: 'Airtable Record Limits in 2026: What to Do When Your Base Is Full – and What to Switch To'
description: 'Airtable limits records per base: 1,000 on Free, 50,000 on Team, 125,000 on Business. What happens at the limit, your options, and which alternative has no row limit at all.'
date: 2026-12-08
lastmod: 2026-12-08
author: 'cdb'
url: '/airtable-record-limits'
color: '#b8e0c8'
categories:
    - 'best-practice'
tags:
    - 'Tools & Plugins'
    - 'When Excel is no longer sufficient'
seo:
    title: 'Airtable Record Limits 2026: Your Options and What to Switch To'
    description: 'Airtable record limits per plan, what happens when your base is full, five ways out, and how SeaTable Big Data removes the row limit. With sources.'
register:
   show: true
---

**As of December 8, 2026.** We checked all limits and prices on the vendors' official websites on December 8, 2026. The sources are listed at the end of this article.

> **About this article:** We are the makers of SeaTable. We explain Airtable's limits and all your options, including the ones that don't involve switching to SeaTable.

Airtable limits the number of records per base, and the limit counts all tables in the base together. Once you reach it, you can no longer add records or attachments. Your existing data stays, but your base stops growing. This article shows the limits for each plan, what you can do about them, and which tools hold more data.

## The short answer

- **Airtable's limits:** 1,000 records per base on Free, 50,000 on Team, 125,000 on Business. Beyond that, only Enterprise Scale with HyperDB, at a price on request.
- **If you keep hitting them, switch to SeaTable.** It works like Airtable, costs €14 instead of $45 per user for more capacity, and removes the row limit: with the Big Data storage on the Enterprise plan, a base holds millions of rows. You import your Airtable bases in a few clicks.
- **Other options:** Baserow, NocoDB and Teable raise the limit to one million rows per workspace or space. Archiving old records or splitting the base buys time on Airtable.

## Airtable's limits per plan

| | Free | Team | Business | Enterprise Scale |
|---|---|---|---|---|
| Records per base | 1,000 | 50,000 | 125,000 | not published |
| Attachments per base | 1 GB | 20 GB | 100 GB | not published |
| API calls per month | 1,000 per workspace | 100,000 per workspace | unlimited | not published |
| Automation runs per month | 100 | 25,000 | 100,000 | not published |
| Price per user and month (annual billing) | $0 | $20 | $45 | on request |

The record limit applies per base, not per table. A base with five tables of 10,000 records each has reached the limit of the Team plan.

**HyperDB for very large data sets:** On the Enterprise Scale plan, Airtable offers HyperDB, a storage layer outside the base for up to 100 million records per table. Data from systems such as Snowflake or Databricks is synced into it and can then be pulled into bases. HyperDB has clear limits: edits made in a base do not sync back, HyperDB tables support only a few field types (text, number, date, single select), Enterprise Scale includes five HyperDB tables per organization, and HyperDB is not available with European data residency.

## What happens when you reach the limit?

You can no longer add records or upload attachments to the base. Airtable does not delete any data. Automations and integrations that create new records will fail, which you often notice only when an import or form stops working.

## Five ways out before you switch

1. **Archive old records.** Export records you no longer work with as CSV, or move them into a separate archive base. This keeps the active base small, but archived data is no longer linked to the rest.
2. **Split the base.** Divide data by year, region or team into several bases and connect them with Airtable Sync. This works, but reports across all data become more complicated.
3. **Upgrade to Business.** 125,000 instead of 50,000 records per base, for $45 instead of $20 per user and month.
4. **Enterprise Scale with HyperDB.** For very large data sets synced from data warehouses, at a price on request.
5. **Switch to a tool with higher limits or no limit.** See the comparison below.

## Airtable alternatives and their record limits

Most alternatives move the limit further up. SeaTable removes it: with the Big Data storage, a base can hold an unlimited number of rows on the regular Enterprise plan.

| Tool | Highest limit in the cloud | Plan and price per user and month (annual) | What the limit applies to | Self-hosted |
|---|---|---|---|---|
| **SeaTable** | **unlimited** with Big Data; 100,000 rows per base in normal views | Enterprise, €14 | per base; no limit per team | yes |
| Baserow | 1,000,000 rows | Enterprise, on request | per workspace | yes, no row limit |
| NocoDB | 1,000,000 records | Scale, $45 | per workspace | yes, unlimited |
| Teable | 1,000,000 rows | Business, $20 | per space | yes |
| SmartSuite | 400,000 records | Enterprise, on request | per table (solution) | no |
| Grist | 150,000 records | Business, $24 | per document | yes |
| Airtable | 125,000 records; HyperDB up to 100 million | Business, $45; HyperDB on Enterprise Scale only | per base | no |

On the free plans, the limits are: SeaTable 10,000 rows and 25 users, Grist 5,000 records per document, Baserow 3,000 rows, NocoDB and Teable 1,000 each, Airtable 1,000 records per base. SmartSuite has no free plan.

## No row limit with SeaTable Big Data

In SeaTable, a base holds up to 100,000 rows in its normal storage on the Enterprise plan, and up to 200,000 on SeaTable Dedicated. There is no limit on the number of bases or on the total number of rows in your team. For even more data, you activate the [Big Data storage]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}) in a base. From then on, the base can hold millions of rows.

**How it works:**
- Rows are created in normal views as usual and then moved to the Big Data storage, either manually or automatically with an automation that archives rows on a schedule.
- In a Big Data view, you filter, sort, group and analyze all rows, including the archived ones.
- If you need to work with archived rows again, you move them back to the normal storage.

**Typical uses:** order and transaction histories, logs and sensor data, archives of closed projects or tickets, and any data you need to keep searchable without editing it every day.

**Limitations you should know.** The Big Data storage is built for storing and analyzing large data volumes, not for editing them together in real time ([all limitations]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})):
- Changes to Big Data rows are not synchronized in real time; other users see them after reloading the page.
- Big Data views cannot be shared.
- New rows can only be created in normal views.
- Links in Big Data rows cannot be changed.

**What else helps with large data sets in SeaTable:** Python and JavaScript scripts for bulk changes and imports, 50,000 API calls per user and month on Enterprise, and the option to run SeaTable on your own servers.

**Switching from Airtable:** When creating a base, choose "Import from Airtable" and enter the base ID and a personal access token. Tables, rows including attachments, and views are transferred. Details are in the [migration guide]({{< relref "help/startseite/import-von-daten/migration-von-airtable-bases-zu-seatable" >}}).

## When another tool is the better choice

- **You need more than 100,000 rows in a single table that many people edit at the same time:** Baserow Enterprise, NocoDB Scale or Teable Business allow up to one million rows with full collaboration.
- **Your data already lives in PostgreSQL or MySQL:** NocoDB puts a spreadsheet interface directly on top of your database.
- **Your large data sets come from a data warehouse and you are already on Airtable Enterprise Scale:** HyperDB may be the simplest option.

A broader comparison of prices, hosting and features is in our article [The 8 Best Airtable Alternatives]({{< relref "posts/airtable-alternativen" >}}).

{{< faq "What is Airtable's record limit?" >}}
1,000 records per base on the Free plan, 50,000 on Team and 125,000 on Business (as of December 8, 2026). Airtable does not publish a number for Enterprise Scale. HyperDB, available only on Enterprise Scale, stores up to 100 million records per table outside the base.
{{< /faq >}}

{{< faq "Does the limit apply per table or per base?" >}}
Per base. All records in all tables of a base count toward the limit.
{{< /faq >}}

{{< faq "What happens when I reach the limit?" >}}
You cannot add new records or attachments. Your existing data is not deleted. Forms, automations and integrations that create records stop working until you free up space or upgrade.
{{< /faq >}}

{{< faq "Which Airtable alternative has no record limit?" >}}
SeaTable. With the Big Data storage on the Enterprise plan, a base can hold an unlimited number of rows. Up to 100,000 rows per base are edited in normal views with real-time collaboration; beyond that, rows are stored, searched and analyzed in Big Data views. Self-hosted, Baserow and NocoDB also have no row limit.
{{< /faq >}}

{{< faq "How do I move a full Airtable base to SeaTable?" >}}
Use "Import from Airtable" when creating a base in SeaTable. You need your Airtable base ID and a personal access token. All tables, rows including attachments, views and most column types are transferred. Formulas, automations and interfaces have to be set up again.
{{< /faq >}}

## Sources

Retrieved on December 8, 2026.

- **Airtable:** [Airtable plans](https://support.airtable.com/docs/airtable-plans), [Pricing](https://airtable.com/pricing), [HyperDB](https://www.airtable.com/platform/hyperdb), [HyperDB in Airtable](https://support.airtable.com/articles/3743959677-hyperdb-in-airtable)
- **Baserow:** [Pricing](https://baserow.io/pricing)
- **NocoDB:** [Pricing](https://nocodb.com/pricing)
- **Teable:** [Pricing](https://teable.ai/pricing)
- **SmartSuite:** [Pricing](https://www.smartsuite.com/pricing)
- **Grist:** [Pricing](https://www.getgrist.com/pricing/)
- **SeaTable:** [Pricing]({{< relref "pages/prices" >}}), [Big Data]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}), [Big Data limitations]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})

## Changelog

- **December 8, 2026:** First version.
