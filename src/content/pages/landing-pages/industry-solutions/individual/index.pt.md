---
title: 'Gestão de fluxos de trabalho: automatize os processos onde estão os seus dados'
description: ''
seo:
    title: 'Automatização de fluxos de trabalho sem código | SeaTable'
    description: 'Automatize fluxos de trabalho em tabelas sem código: notificações na mudança de estado, e-mails, aprovações com bloqueio de linhas e ações de IA. Comece grátis, alojamento na Alemanha, também auto-alojável.'
date: '2025-04-03'
lastmod: '2026-11-30'
url: '/pt/gestao-de-workflow'
aliases:
  - '/pt/workflow-management/'

sections:
    - name: hero-5
      weight: 1
      subtitle: Gestão de fluxos de trabalho com o SeaTable
      title: "Automatize os processos onde estão os seus dados"
      text: Pedidos, encomendas, pedidos de férias, onboarding – muitos processos vivem em tabelas. O SeaTable é uma **base de dados no-code com automatizações integradas**. Quando um estado muda, o SeaTable notifica a pessoa responsável, envia e-mails, bloqueia os registos aprovados ou cria tarefas de seguimento. **Sem código e sem ferramentas adicionais.** Começa gratuitamente. A cloud está alojada na Alemanha, e o SeaTable também pode ser auto-alojado.
      classes:
          - bg-green-100
      template: a4065ce03d4d4bd5959c
      buttons:
          - label: Começar grátis
            link: 'pages/registration'
            style: primary
          - label: Conhecer as funcionalidades
            link: pages/functions

    - name: "content-4"
      weight: 2
      title: O que o SeaTable automatiza nos seus fluxos de trabalho
      subtitle: Acionadores e ações
      text: 'Cada automatização é composta por um acionador e uma ou mais ações. Ambos são configurados com poucos cliques no editor de automatizações.'
      items:
          - icon: wand-magic-sparkles
            headline: Quatro acionadores
            text: 'Uma automatização inicia quando uma linha é adicionada ou alterada – se quiser, apenas em determinadas condições, como «Estado = A aguardar aprovação». Ou é executada a uma hora agendada: diária, semanal ou mensalmente.'
          - icon: list-check
            headline: 17 ações
            text: 'Enviar uma notificação, enviar um e-mail com valores de colunas, editar ou bloquear um registo, criar linhas noutras tabelas, gerar um PDF, executar um script Python, gerir eventos no Google Calendar e muito mais.'
          - icon: bell
            headline: Regras de notificação
            text: 'Independentemente das automatizações, as regras de notificação informam a sua equipa quando são adicionados ou alterados registos ou quando um prazo se aproxima. Os destinatários podem vir diretamente de uma coluna de colaboradores, por exemplo a pessoa responsável.'
          - icon: pencil
            headline: Formulários como entrada
            text: 'Pedidos, consultas e encomendas chegam à tabela através de formulários web. Cada novo registo pode acionar de imediato uma automatização, por exemplo uma notificação à chefia da equipa.'
          - icon: lock
            headline: Permissões e bloqueio de linhas
            text: 'Defina quem pode ver ou editar que tabelas, vistas e colunas. Uma automatização bloqueia os registos aprovados para que já não possam ser alterados (a partir do Plus).'
          - icon: robot
            headline: Ações de IA
            text: 'Resuma ou classifique textos, extraia informações de textos e ficheiros ou reconheça texto em imagens por OCR – como passo de uma automatização. Mais informações na página [automatização com IA]({{< relref "pages/landing-pages/use-cases/ai-automations" >}}).'

    - name: content-12
      weight: 3
      classes:
          - curved
      title: Quando a tabela se torna um processo
      subtitle: Para processos baseados em tabelas
      description: 'Muitos processos começam como uma lista em Excel ou Google Sheets: quem pediu o quê, quem é responsável, em que ponto está? Assim que entram em jogo estados, responsabilidades e aprovações, a folha de cálculo chega ao limite. Na base de dados no-code SeaTable mantém a interface de tabela habitual e acrescenta o que um processo precisa:'
      items:
          - text: Estado como coluna de seleção, responsáveis como coluna de colaboradores
          - text: Notificação e e-mail automáticos em cada mudança de estado
          - text: Vistas por função, por exemplo «Os meus pedidos em aberto»
          - text: Tabelas ligadas em vez de cópias, por exemplo pedidos e colaboradores
          - text: Histórico de alterações por linha – quem alterou o quê e quando
      image: /images/landing-page-individuell-01.png
      image_alt: 'Fluxo de trabalho no SeaTable: vista Kanban com o estado «waiting for approval», editor de automatizações com acionador e ações, e estatísticas'

    - name: "content-13"
      weight: 4
      classes:
          - curved
          - bg-gray-100
      title: Processo de aprovação sem código
      subtitle: Passo a passo
      description: 'Pedidos de férias, requisições de compra, despesas de viagem, minutas de contratos: muitas aprovações seguem o mesmo padrão. No SeaTable constrói-o com um formulário, uma coluna de estado e duas automatizações – sem código e sem ferramentas adicionais. Encontra o padrão já configurado no modelo [Gestão de férias]({{< relref "templates/human-resources/holiday-request-management" >}}).'
      box-position: [right!]
      items:
      - headline: '1. Submeter o pedido'
        text: 'O pedido chega à tabela por formulário web, com o estado «Pedido». Uma coluna de colaboradores define quem aprova – de forma fixa ou consoante o departamento.'
      - headline: '2. Avisar quem aprova'
        text: 'Uma regra de notificação ou automatização comunica cada novo pedido à pessoa da coluna «Aprovado por». Uma vista própria mostra-lhe apenas os pedidos em aberto.'
      - headline: '3. Decidir e bloquear'
        text: 'Quem aprova muda o estado para «Aprovado» ou «Recusado». Uma automatização bloqueia os registos aprovados para que já não possam ser alterados ([bloqueio de linhas]({{< relref "help/base-editor/automationen/beispiel-zeilen-per-automation-sperren" >}}), a partir do Plus).'
      - headline: '4. Comunicar o resultado e registar'
        text: 'A mesma automatização envia a quem fez o pedido um e-mail com o resultado. O endereço vem de uma coluna, por isso funciona também para pessoas sem conta SeaTable. O histórico de alterações de cada linha mostra quem decidiu e quando.'

    - name: "content-5"
      weight: 5
      items:
      - title: Notificação na mudança de estado
        subtitle: Exemplo 1
        text: 'Uma equipa recolhe pedidos numa tabela. Quando o estado muda para «Em análise», a pessoa da coluna «Responsável» recebe uma notificação. Quem fez o pedido recebe um e-mail com o ponto de situação. Basta uma automatização: acionador «linha alterada» com uma condição na coluna de estado, ações «enviar notificação» e «enviar e-mail». Guia: [Enviar notificações por automatização]({{< relref "help/base-editor/automationen/benachrichtigungen-per-automation-versenden" >}}).'
      - title: Registar momentos
        subtitle: Exemplo 2
        text: 'Quando foi aceite uma encomenda, quando foi concluída? Uma automatização regista automaticamente a data e a hora numa coluna própria a cada mudança de estado. Assim vê mais tarde quanto tempo um processo esteve em cada passo. Guia: [Registar o momento de uma mudança de estado]({{< relref "help/base-editor/automationen/beispiel-zeitpunkte-einer-statusaenderung-mit-einer-automation-erfassen" >}}).'
      - title: Processos recorrentes
        subtitle: Exemplo 3
        text: 'Todas as segundas-feiras, uma automatização agendada cria as tarefas da semana; no primeiro dia de cada mês, uma automatização gera um PDF a partir de um design de relatório e envia-o por e-mail. Os registos cujo prazo se aproxima lembram o prazo através de uma regra de notificação.'
      - title: Quando entram outras aplicações
        subtitle: Exemplo 4
        text: 'Se um novo registo no SeaTable também deve publicar uma mensagem no Slack ou criar um contacto no CRM, ligue o SeaTable ao [n8n]({{< relref "help/integrationen/n8n" >}}), Zapier ou Make. Para os seus próprios sistemas estão disponíveis [webhooks]({{< relref "help/integrationen/webhooks" >}}) e a API.'

    - name: 'content-11'
      weight: 6
      classes:
          - curved
          - bg-gray-100
      title: Primeiro esboçar, depois implementar
      subtitle: Planear processos em equipa
      items:
          - text: 'Antes de uma automatização arrancar, o processo tem de estar claro: quem o inicia, que passos tem, quem decide? Esboce o processo em equipa no quadro branco do SeaTable e implemente-o depois na mesma base com tabelas, formulários e automatizações. Todos trabalham em tempo real com os mesmos dados.'
          - text: 'O nosso [Curso Online 3]({{< relref "help/online-courses/online-kurs-3" >}}) mostra com exemplos práticos como organizar o trabalho em equipa no SeaTable.'
      image: /images/landing-page-individuell-02.png
      image_position: left
      image_alt: 'Quadro branco no SeaTable: uma equipa esboça em tempo real objetivo, causas e ideias'

    - name: 'content-10'
      weight: 7
      title: 'Zapier, Make e n8n como complemento'
      subtitle: 'Integração'
      description: 'Para os processos dentro dos seus dados não precisa de ferramentas adicionais. Se tiverem de entrar outras aplicações, ligue o SeaTable ao Zapier, Make ou n8n – ou diretamente através da API e de webhooks.'
      items:
      - title: Notificação na mudança de estado
        subtitle: Exemplo 1
        text: 'Uma equipa recolhe pedidos numa tabela. Quando o estado muda para «Em análise», a pessoa da coluna «Responsável» recebe uma notificação. Quem fez o pedido recebe um e-mail com o ponto de situação. Basta uma automatização: acionador «linha alterada» com uma condição na coluna de estado, ações «enviar notificação» e «enviar e-mail». Guia: [Enviar notificações por automatização]({{< relref "help/base-editor/automationen/benachrichtigungen-per-automation-versenden" >}}).'
      - title: Aprovação com bloqueio
        subtitle: Exemplo 2
        text: 'Um pedido chega por formulário, a chefia da equipa é notificada e muda o estado para «Aprovado» ou «Recusado». Uma segunda automatização bloqueia os registos aprovados e informa quem fez o pedido. É assim que funciona o modelo [Gestão de férias]({{< relref "templates/human-resources/holiday-request-management" >}}). Guia: [Bloquear linhas por automatização]({{< relref "help/base-editor/automationen/beispiel-zeilen-per-automation-sperren" >}}).'
      - title: Processos recorrentes
        subtitle: Exemplo 3
        text: 'Todas as segundas-feiras, uma automatização agendada cria as tarefas da semana; no primeiro dia de cada mês, uma automatização gera um PDF a partir de um design de relatório e envia-o por e-mail. Os registos cujo prazo se aproxima lembram o prazo através de uma regra de notificação.'
      - title: Quando entram outras aplicações
        subtitle: Exemplo 4
        text: 'Se um novo registo no SeaTable também deve publicar uma mensagem no Slack ou criar um contacto no CRM, ligue o SeaTable ao [n8n]({{< relref "help/integrationen/n8n" >}}), Zapier ou Make. Para os seus próprios sistemas estão disponíveis [webhooks]({{< relref "help/integrationen/webhooks" >}}) e a API.'

    - name: banner-2
      weight: 8
      title: Automatize o seu primeiro processo – grátis
      buttons:
          - label: Registar e começar
            link: pages/registration

    - name: 'content-4'
      weight: 9
      title: Exemplos de fluxos de trabalho com o SeaTable
      subtitle: Modelos para começar
      text: 'Comece com um modelo e adapte campos, estados e automatizações ao seu processo:'
      items:
          - icon: circle-check
            headline: Pedidos de férias
            text: 'Pedir férias por formulário; a chefia da equipa é notificada e aprova. Os dias restantes são recalculados automaticamente.'
            link: templates/human-resources/holiday-request-management
          - icon: money-check-dollar
            headline: Despesas de viagem
            text: 'Registar viagens de serviço e comprovativos por formulário, calcular ajudas de custo automaticamente e mandar verificar e aprovar a despesa.'
            link: templates/human-resources/expenses-reimbursement
          - icon: tag
            headline: Compras
            text: 'Encomendas por formulário web a partir de um catálogo central de produtos, com fornecedores e relatórios em tempo real.'
            link: templates/operations/indirect-procurement
          - icon: people-group
            headline: Recrutamento
            text: 'Acompanhar candidaturas num pipeline, planear entrevistas e configurar notificações nas mudanças de estado.'
            link: templates/human-resources/hr-recruiting
          - icon: building
            headline: Projetos
            text: 'Planos de projeto e tarefas com estado, responsáveis e prazos – as notificações lembram os prazos que se aproximam.'
            link: pages/landing-pages/industry-solutions/project-management
          - icon: check
            headline: Vendas
            text: 'Representar pipelines de negócios e, com automatizações, criar tarefas de seguimento ou avisar a equipa de novos pedidos.'
            link: pages/landing-pages/industry-solutions/kundenmanagement

    - name: 'content-3'
      weight: 10
      title: Cloud ou servidor próprio
      subtitle: Implementação
      description: 'O SeaTable está disponível em três variantes:'
      items:
          - headline: SeaTable Cloud
            text: Comece de imediato sem infraestrutura de TI própria. Alojado na Alemanha, com um plano gratuito para até 25 utilizadores.
            image: /images/template-projektplan.png
            image_alt: 'SeaTable Cloud: modelo de plano de projeto'
          - headline: SeaTable Server
            text: Para organizações que querem operar o SeaTable nos seus próprios servidores e manter o controlo total sobre os seus dados.
            image: /images/template-massnahmenplan.jpg
            image_alt: 'SeaTable Server: modelo de plano de medidas'
          - headline: SeaTable Dedicated
            text: Um ambiente próprio operado pela SeaTable – a simplicidade da cloud com limites próprios.
            image: /images/asana-dedicated.jpg
            image_alt: 'SeaTable Dedicated: ambiente próprio para a sua organização'

    - name: "content-4"
      weight: 11
      title: Proteção de dados e segurança
      subtitle: RGPD
      text: ""
      items:
      - icon: shield
        headline: Alojamento na Alemanha
        text: "A SeaTable Cloud está alojada na Alemanha. O modelo de IA das ações de IA também funciona em centros de dados alemães; os seus dados não são enviados a fornecedores de IA externos."

      - icon: user-plus
        headline: Permissões e partilhas
        text: "Permissões de leitura e escrita para tabelas, vistas e colunas, bem como o bloqueio de linhas, protegem os dados sensíveis e os processos concluídos."

      - icon: fingerprint
        headline: Início de sessão e SSO
        text: "Autenticação de dois fatores para todos; início de sessão via SAML, OAuth ou LDAP a partir do Enterprise."

    - name: banner-2
      weight: 12
      title: 'A sua tabela como fluxo de trabalho – sem código'
      buttons:
          - label: Registar grátis
            link: pages/registration

    - name: form-contact
      weight: 13
      title: Quer saber se o SeaTable se adequa ao seu processo?
      description: Envie-nos uma mensagem – responderemos rapidamente!

    - name: faq
      weight: 14
      title: FAQ – Gestão de fluxos de trabalho com o SeaTable
      items:
        - q: 'O que é a automatização de fluxos de trabalho no SeaTable?'
          a: 'O SeaTable é uma base de dados no-code com interface de tabela. Os fluxos de trabalho são representados com colunas de estado e de colaboradores, formulários e automatizações. Uma automatização é composta por um acionador (linha adicionada, linha alterada, hora agendada, hora agendada com condição) e uma ou mais de 17 ações, como notificação, e-mail, editar ou bloquear um registo, adicionar uma linha noutra tabela, gerar um PDF ou chamar a IA. O artigo de ajuda [Ações de automatização]({{< relref "help/base-editor/automationen/automations-aktionen" >}}) dá uma visão geral.'

        - q: 'Como configuro uma notificação automática quando um estado muda?'
          a: 'Há duas formas. Uma [regra de notificação]({{< relref "help/startseite/benachrichtigungen/benachrichtigungsregel-erstellen" >}}) informa os utilizadores selecionados ou as pessoas de uma coluna de colaboradores assim que um registo cumpre uma condição após uma alteração, por exemplo «Estado = Concluído», ou quando um prazo se aproxima. Uma automatização com o acionador «linha alterada» pode ainda enviar um e-mail com valores da linha e executar outras ações. As notificações aparecem no SeaTable no ícone do sino; chegam por e-mail se os utilizadores o tiverem ativado nas suas definições.'

        - q: 'Posso representar aprovações sem código?'
          a: 'Sim, para aprovações simples – descritas passo a passo na secção «Processo de aprovação sem código» acima. Um pedido chega à tabela por formulário, a pessoa que aprova é notificada e muda o estado. Uma automatização bloqueia os registos aprovados (bloqueio de linhas a partir do Plus) e informa por e-mail quem fez o pedido. Exemplos são os modelos Gestão de férias e Reembolso de despesas. Aprovações em vários níveis com regras de substituição, prazos e escalonamento entre vários sistemas são o ponto forte de plataformas especializadas de workflow ou BPM.'

        - q: 'Quantas automatizações estão incluídas nos planos?'
          a: 'De acordo com a [página de preços]({{< relref "pages/prices" >}}), por mês e utilizador: Free 100 (fixo), Plus 500, Enterprise 5.000, Dedicated ilimitado. Além disso, cada automatização pode ser executada no máximo 50 vezes por minuto; isto afeta sobretudo grandes importações. Pode criar tantas regras de notificação por base quantas quiser.'

        - q: 'Preciso também do Zapier, Make ou n8n?'
          a: 'Não para os processos dentro dos seus dados do SeaTable: notificações, e-mails, bloqueios, novos registos e ações de IA são tratados pelas automatizações integradas. O Zapier, Make ou n8n fazem sentido quando entram outras aplicações, por exemplo o Slack, um CRM ou um sistema de contabilidade. O SeaTable liga-se aos três, e também através da API e de webhooks.'

        - q: 'O SeaTable é um software de BPM?'
          a: 'Não. O SeaTable não oferece modelação de processos BPMN nem um motor de processos. O SeaTable é adequado para processos que se podem representar como uma tabela com estados, responsabilidades, formulários e automatizações. Para processos de toda a empresa e entre sistemas, com modelação, simulação e process mining, as suites de BPM são a ferramenta mais adequada.'

        - q: 'Onde estão alojados os dados e o SeaTable cumpre o RGPD?'
          a: 'A SeaTable Cloud está alojada na Alemanha; os subcontratantes constam da lista de subcontratantes da SeaTable. O modelo de IA das ações de IA funciona em centros de dados alemães, e os dados não são enviados a fornecedores de IA externos. Se quiser operar o SeaTable nos seus próprios servidores, utilize o SeaTable Server.'

        - q: 'Com que rapidez uma equipa pode começar a usar o SeaTable?'
          a: 'A interface funciona como uma tabela e, com um modelo, começa com um processo já preparado que depois adapta. O plano Free é gratuito para sempre para até 25 utilizadores e inclui formulários, automatizações e regras de notificação.'
---
