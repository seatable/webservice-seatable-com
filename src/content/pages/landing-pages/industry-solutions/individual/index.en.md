---
title: 'Workflow management: automate processes where your data lives'
description: ''
seo:
    title: 'No-code workflow automation | SeaTable'
    description: 'Automate spreadsheet workflows without code: notifications on status changes, emails, approvals with row locking and AI actions. Start for free, hosted in Germany, can also be self-hosted.'
date: '2025-04-03'
lastmod: '2026-11-30'
url: '/workflow-management'

sections:
    - name: hero-5
      weight: 1
      subtitle: Workflow management with SeaTable
      title: "Automate processes where your data lives"
      text: Requests, orders, leave requests, onboarding – many processes live in spreadsheets. SeaTable is a **no-code database with built-in automations**. When a status changes, SeaTable notifies the person in charge, sends emails, locks approved records or creates follow-up tasks. **No code and no extra tool.** You can start for free. The cloud is hosted in Germany, and SeaTable can also be self-hosted.
      classes:
          - bg-green-100
      template: a4065ce03d4d4bd5959c
      buttons:
          - label: Start for free
            link: 'pages/registration'
            style: primary
          - label: Explore features
            link: pages/functions

    - name: "content-4"
      weight: 2
      title: What SeaTable automates in your workflows
      subtitle: Triggers and actions
      text: 'Every automation consists of a trigger and one or more actions. You set up both with a few clicks in the automation editor.'
      items:
          - icon: wand-magic-sparkles
            headline: Four triggers
            text: 'An automation starts when a row is added or modified – optionally only under certain conditions such as “Status = Awaiting approval”. Or it runs at a scheduled time: daily, weekly or monthly.'
          - icon: list-check
            headline: 17 actions
            text: 'Send a notification, send an email with column values, edit or lock a record, add rows to other tables, generate a PDF, run a Python script, manage Google Calendar events and more.'
          - icon: bell
            headline: Notification rules
            text: 'Independently of automations, notification rules inform your team when records are added or changed or when a deadline approaches. Recipients can come straight from a collaborator column, e.g. the person in charge.'
          - icon: pencil
            headline: Forms as input
            text: 'Requests, applications and orders arrive in the table via web forms. Each new record can trigger an automation right away, for example a notification to the team lead.'
          - icon: lock
            headline: Permissions and row locking
            text: 'Define who may see or edit which tables, views and columns. An automation locks approved records so they can no longer be changed afterwards (from Plus).'
          - icon: robot
            headline: AI actions
            text: 'Summarize or classify texts, extract information from texts and files, or recognize text in images via OCR – as a step in an automation. More on the [AI automation]({{< relref "pages/landing-pages/use-cases/ai-automations" >}}) page.'

    - name: content-12
      weight: 3
      classes:
          - curved
      title: When the spreadsheet becomes a process
      subtitle: For table-based processes
      description: 'Many processes start as an Excel or Google Sheets list: who requested what, who is responsible, what is the status? Once statuses, responsibilities and approvals come into play, spreadsheets reach their limits. In the no-code database SeaTable you keep the familiar spreadsheet interface and add what a process needs:'
      items:
          - text: Status as a single-select column, owners as a collaborator column
          - text: Automatic notification and email on every status change
          - text: Views per role, e.g. “My open requests”
          - text: Linked tables instead of copies, e.g. requests and employees
          - text: Change history per row – see who changed what and when
      image: /images/landing-page-individuell-01.png
      image_alt: 'SeaTable workflow: Kanban view with status “waiting for approval”, automation editor with trigger and actions, and statistics'

    - name: "content-13"
      weight: 4
      classes:
          - curved
          - bg-gray-100
      title: No-code approval process
      subtitle: Step by step
      description: 'Leave requests, purchase requests, travel expenses, contract drafts: many approvals follow the same pattern. In SeaTable you build it with a form, a status column and two automations – no code and no extra tool. You will find the pattern ready to use in the [leave management]({{< relref "templates/human-resources/holiday-request-management" >}}) template.'
      box-position: [right!]
      items:
      - headline: '1. Submit the request'
        text: 'The request arrives in the table via web form, with the status “Requested”. A collaborator column defines who approves – fixed or depending on the department.'
      - headline: '2. Notify the approver'
        text: 'A notification rule or automation reports every new request to the person in the “Approver” column. A dedicated view shows them only the open requests.'
      - headline: '3. Decide and lock'
        text: 'The approver sets the status to “Approved” or “Rejected”. An automation locks approved records so they can no longer be changed ([row locking]({{< relref "help/base-editor/automationen/beispiel-zeilen-per-automation-sperren" >}}), from Plus).'
      - headline: '4. Report the result and keep a record'
        text: 'The same automation sends the requester an email with the result. The address comes from a column, so this also works for people without a SeaTable account. The change history of each row shows who decided when.'

    - name: "content-5"
      weight: 5
      items:
      - title: Notification on status change
        subtitle: Example 1
        text: 'A team collects requests in a table. When the status changes to “In review”, the person in the “Owner” column receives a notification. The requester gets an email with the current status. This is set up with one automation: trigger “row modified” with a condition on the status column, actions “send notification” and “send email”. Guide: [Send notifications via automation]({{< relref "help/base-editor/automationen/benachrichtigungen-per-automation-versenden" >}}).'
      - title: Record timestamps
        subtitle: Example 2
        text: 'When was an order accepted, when was it completed? An automation automatically writes the date and time into a separate column on every status change. Later you can see how long a case spent in each step. Guide: [Record the time of a status change]({{< relref "help/base-editor/automationen/beispiel-zeitpunkte-einer-statusaenderung-mit-einer-automation-erfassen" >}}).'
      - title: Recurring processes
        subtitle: Example 3
        text: 'Every Monday a scheduled automation creates the tasks for the week; on the first of each month an automation generates a PDF from a report design and sends it by email. Records whose deadline is approaching trigger a reminder via a notification rule.'
      - title: When other apps are involved
        subtitle: Example 4
        text: 'If a new record in SeaTable should also post a message in Slack or create a contact in your CRM, connect SeaTable with [n8n]({{< relref "help/integrationen/n8n" >}}), Zapier or Make. For your own systems, [webhooks]({{< relref "help/integrationen/webhooks" >}}) and the API are available.'

    - name: 'content-11'
      weight: 6
      classes:
          - curved
          - bg-gray-100
      title: Sketch first, then build
      subtitle: Plan processes together
      items:
          - text: 'Before an automation runs, the process has to be clear: who starts it, what are the steps, who decides? Sketch the process together on the whiteboard in SeaTable, then build it in the same base with tables, forms and automations. Everyone works on the same data in real time.'
          - text: 'Our [Online Course 3]({{< relref "help/online-courses/online-kurs-3" >}}) shows with practical examples how to organize teamwork in SeaTable.'
      image: /images/landing-page-individuell-02.png
      image_position: left
      image_alt: 'Whiteboard in SeaTable: a team sketches goal, causes and ideas together in real time'

    - name: 'content-10'
      weight: 7
      title: 'Zapier, Make and n8n as a complement'
      subtitle: 'Integration'
      description: 'For processes within your data you do not need an extra tool. If other applications need to be involved, connect SeaTable with Zapier, Make or n8n – or directly via API and webhooks.'
      items:
      - title: Notification on status change
        subtitle: Example 1
        text: 'A team collects requests in a table. When the status changes to “In review”, the person in the “Owner” column receives a notification. The requester gets an email with the current status. This is set up with one automation: trigger “row modified” with a condition on the status column, actions “send notification” and “send email”. Guide: [Send notifications via automation]({{< relref "help/base-editor/automationen/benachrichtigungen-per-automation-versenden" >}}).'
      - title: Approval with locking
        subtitle: Example 2
        text: 'A request arrives via form, the team lead is notified and sets the status to “Approved” or “Rejected”. A second automation locks approved records and informs the requester. This is how the [leave management]({{< relref "templates/human-resources/holiday-request-management" >}}) template works. Guide: [Lock rows via automation]({{< relref "help/base-editor/automationen/beispiel-zeilen-per-automation-sperren" >}}).'
      - title: Recurring processes
        subtitle: Example 3
        text: 'Every Monday a scheduled automation creates the tasks for the week; on the first of each month an automation generates a PDF from a report design and sends it by email. Records whose deadline is approaching trigger a reminder via a notification rule.'
      - title: When other apps are involved
        subtitle: Example 4
        text: 'If a new record in SeaTable should also post a message in Slack or create a contact in your CRM, connect SeaTable with [n8n]({{< relref "help/integrationen/n8n" >}}), Zapier or Make. For your own systems, [webhooks]({{< relref "help/integrationen/webhooks" >}}) and the API are available.'

    - name: banner-2
      weight: 8
      title: Automate your first process – for free
      buttons:
          - label: Sign up and get started
            link: pages/registration

    - name: 'content-4'
      weight: 9
      title: Workflow examples with SeaTable
      subtitle: Templates to get started
      text: 'Start with a template and adapt fields, statuses and automations to your process:'
      items:
          - icon: circle-check
            headline: Leave requests
            text: 'Request leave via form, the team lead is notified and approves. Remaining leave is recalculated automatically.'
            link: templates/human-resources/holiday-request-management
          - icon: money-check-dollar
            headline: Travel expenses
            text: 'Record business trips and receipts via form, calculate allowances automatically and have the claim reviewed and approved.'
            link: templates/human-resources/expenses-reimbursement
          - icon: tag
            headline: Procurement
            text: 'Orders via web form from a central product catalog, with suppliers and real-time reports.'
            link: templates/operations/indirect-procurement
          - icon: people-group
            headline: Recruiting
            text: 'Track applications in a pipeline, schedule interviews and set up notifications on status changes.'
            link: templates/human-resources/hr-recruiting
          - icon: building
            headline: Projects
            text: 'Project plans and tasks with status, owners and deadlines – notifications remind you of upcoming deadlines.'
            link: pages/landing-pages/industry-solutions/project-management
          - icon: check
            headline: Sales
            text: 'Map deal pipelines and use automations to create follow-up tasks or notify the team about new inquiries.'
            link: pages/landing-pages/industry-solutions/kundenmanagement

    - name: 'content-3'
      weight: 10
      title: Cloud or your own server
      subtitle: Deployment
      description: 'SeaTable is available in three variants:'
      items:
          - headline: SeaTable Cloud
            text: Start right away without your own IT infrastructure. Hosted in Germany, with a free plan for up to 25 users.
            image: /images/template-projektplan.png
            image_alt: 'SeaTable Cloud: project plan template'
          - headline: SeaTable Server
            text: For organizations that want to run SeaTable on their own servers and keep full control over their data.
            image: /images/template-massnahmenplan.jpg
            image_alt: 'SeaTable Server: action plan template'
          - headline: SeaTable Dedicated
            text: Your own environment operated by SeaTable – the simplicity of the cloud with your own limits.
            image: /images/asana-dedicated.jpg
            image_alt: 'SeaTable Dedicated: a dedicated environment for your organization'

    - name: "content-4"
      weight: 11
      title: Data protection and security
      subtitle: GDPR
      text: ""
      items:
      - icon: shield
        headline: Hosted in Germany
        text: "SeaTable Cloud is hosted in Germany. The AI model for the AI actions also runs in German data centers; your data is not sent to external AI providers."

      - icon: user-plus
        headline: Permissions and sharing
        text: "Read and write permissions for tables, views and columns, plus row locking, protect sensitive data and completed records."

      - icon: fingerprint
        headline: Login and SSO
        text: "Two-factor authentication for everyone; login via SAML, OAuth or LDAP from Enterprise."

    - name: banner-2
      weight: 12
      title: 'Turn your spreadsheet into a workflow – without code'
      buttons:
          - label: Sign up for free
            link: pages/registration

    - name: form-contact
      weight: 13
      title: Want to know whether SeaTable fits your process?
      description: Send us a message – we will get back to you shortly!

    - name: faq
      weight: 14
      title: FAQ – Workflow management with SeaTable
      items:
        - q: 'What is workflow automation in SeaTable?'
          a: 'SeaTable is a no-code database with a spreadsheet interface. You map workflows with status and collaborator columns, forms and automations. An automation consists of a trigger (row added, row modified, scheduled time, scheduled time with condition) and one or more of 17 actions, such as notification, email, edit or lock a record, add a row to another table, generate a PDF or run AI. The help article [Automation actions]({{< relref "help/base-editor/automationen/automations-aktionen" >}}) gives an overview.'

        - q: 'How do I set up an automatic notification when a status changes?'
          a: 'There are two ways. A [notification rule]({{< relref "help/startseite/benachrichtigungen/benachrichtigungsregel-erstellen" >}}) informs selected users or the people in a collaborator column as soon as a record meets a condition after a change, e.g. “Status = Done”, or when a deadline approaches. An automation with the trigger “row modified” can additionally send an email with values from the row and run further actions. Notifications appear in SeaTable under the bell icon; users receive them by email if they have enabled this in their settings.'

        - q: 'Can I map approvals without code?'
          a: 'Yes, for simple approvals – described step by step in the “No-code approval process” section above. A request arrives in the table via form, the approver is notified and sets the status. An automation locks approved records (row locking from Plus) and informs the requester by email. Examples are the leave management and travel expense report templates. Multi-level approvals with delegation rules, deadlines and escalation across several systems are the strength of specialized workflow or BPM platforms.'

        - q: 'How many automations are included in the plans?'
          a: 'According to the [pricing page]({{< relref "pages/prices" >}}), per month and user: Free 100 (fixed), Plus 500, Enterprise 5,000, Dedicated unlimited. In addition, each automation can run at most 50 times per minute; this mainly matters for large imports. You can create as many notification rules per base as you like.'

        - q: 'Do I also need Zapier, Make or n8n?'
          a: 'Not for processes within your SeaTable data: notifications, emails, locking, new records and AI actions are handled by the built-in automations. Zapier, Make or n8n make sense when other applications are involved, e.g. Slack, a CRM or an accounting system. SeaTable connects with all three, as well as via API and webhooks.'

        - q: 'Is SeaTable BPM software?'
          a: 'No. SeaTable does not offer BPMN process modeling or a process engine. SeaTable is suited to processes that can be mapped as a table with statuses, responsibilities, forms and automations. For company-wide, cross-system processes with modeling, simulation and process mining, BPM suites are the better tool.'

        - q: 'Where is the data hosted, and is SeaTable GDPR-compliant?'
          a: 'SeaTable Cloud is hosted in Germany; the subprocessors are listed on the [subprocessors]({{< relref "pages/legal/subprocessors" >}}) page. The AI model for the AI actions runs in German data centers, and data is not sent to external AI providers. If you want to run SeaTable on your own servers, use SeaTable Server.'

        - q: 'How quickly can a team get started with SeaTable?'
          a: 'The interface works like a spreadsheet, and with a template you start with a ready-made process that you adapt. The Free plan is free forever for up to 25 users and includes forms, automations and notification rules.'
---
