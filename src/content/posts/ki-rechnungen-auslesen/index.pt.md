---
title: 'Extrair dados de faturas com IA: como passar automaticamente as faturas recebidas para uma tabela'
description: 'Ainda copia à mão fornecedor, número da fatura, data e valores? Com IA, é possível extrair automaticamente os dados das faturas de fornecedores e guardá-los numa tabela. Mostramos as opções, comparamos software de contabilidade e ferramentas especializadas e explicamos passo a passo como o fazer sem programação com o SeaTable.'
seo:
    title: 'Como extrair com IA os dados das faturas e passá-los automaticamente para uma tabela?'
    description: 'Como extrair com IA os dados das faturas de fornecedores? E-Fatura, TOConline e ferramentas de OCR (Parseur, Nanonets, Rossum, Klippa) comparados, mais um guia sem programação com o SeaTable.'
date: 2026-12-14
url: '/pt/extrair-dados-faturas-ia'
categories:
    - 'best-practice'
tags:
    - 'Integrações e automatizações'
    - 'Finanças'
color: '#dfe8f8'
register:
   show: true
---

**Em resumo:** para extrair automaticamente os dados das faturas recebidas, existem três caminhos: o software de contabilidade, que em Portugal muitas vezes importa os dados de compras do e-Fatura (por exemplo, o TOConline), uma ferramenta especializada de OCR e extração de dados (por exemplo, Parseur, Nanonets, Rossum ou Klippa) ou uma base de dados flexível com funções de IA como o SeaTable. No SeaTable, carrega a fatura em PDF e uma automatização com IA preenche fornecedor, número da fatura, data e valores em colunas separadas. Depois revê e aprova a fatura na mesma ferramenta.

## Quando é que a IA ajuda com as faturas recebidas?

Em Portugal, as faturas têm código QR e ATCUD, e os dados são comunicados à Autoridade Tributária (e-Fatura). Por isso, muitos programas de contabilidade obtêm os dados das compras diretamente do e-Fatura, sem necessidade de OCR. Também as faturas eletrónicas estruturadas já contêm os dados num formato legível por máquina. A IA e o reconhecimento de texto ajudam em tudo o resto: faturas de fornecedores estrangeiros, faturas em PDF e em papel que precisa de organizar antes de as validar, recibos, documentos de despesas e formatos pouco uniformes.

Dados que normalmente se pretende extrair:

-   Fornecedor e morada
-   Número e data da fatura
-   Valor sem IVA, IVA e valor total, moeda
-   Data de vencimento e condições de pagamento
-   Número de encomenda ou de projeto

## Três caminhos comparados

| Caminho | Exemplos | Vantagens | Limites |
|---|---|---|---|
| **Software de contabilidade com dados do e-Fatura** | TOConline | Usa os dados de compras do e-Fatura e sugere lançamentos | Processos fixos, os dados ficam na contabilidade; faturas de fornecedores estrangeiros não chegam por esta via |
| **Ferramenta especializada de OCR e extração** | Parseur, Nanonets, Rossum, Klippa | Lê faturas em PDF e imagens, exporta para Excel, Google Sheets ou via API | Ferramenta e custos adicionais; por vezes exige configuração técnica |
| **Base de dados flexível com funções de IA** | SeaTable | Colunas e processos próprios, aprovação, ligação a projetos e centros de custo na mesma ferramenta | Não é software de contabilidade; organiza a passagem para a contabilidade por si |

Ofertas selecionadas segundo os sites dos fabricantes e de parceiros (a 14 de dezembro de 2026):

-   **TOConline:** plataforma de contabilidade da Ordem dos Contabilistas Certificados; sugere lançamentos a partir dos dados do e-Fatura e do SAF-T. As licenças são adquiridas através de contabilistas certificados, a partir de 9 € por mês.
-   **Parseur:** extração de dados com IA a partir de faturas, e-mails e PDF para Excel, Google Sheets ou um webhook.
-   **Nanonets:** fluxos de extração de dados com IA.
-   **Rossum:** IA documental para o processamento de faturas em grandes empresas.
-   **Klippa:** digitalização de faturas e extração de dados com OCR.

## Passo a passo: extrair dados de faturas com o SeaTable

O SeaTable é uma base de dados no-code com aspeto de folha de cálculo. As suas [automatizações com IA]({{< relref "pages/landing-pages/use-cases/ai-automations" >}}) leem as faturas e escrevem os resultados em colunas, sem programação.

### 1. Criar uma tabela

Crie uma tabela «Faturas recebidas» com estas colunas:

-   **Fatura** (coluna de ficheiro) para o PDF
-   **Fornecedor**, **Número da fatura** (texto)
-   **Data da fatura**, **Vencimento** (data)
-   **Valor sem IVA**, **Total** (número)
-   **Estado** (seleção única: nova, verificada, aprovada, paga)

### 2. Recolher as faturas

Carregue as faturas em PDF diretamente na coluna de ficheiro, ou deixe que os seus colegas as enviem através de um formulário web. Cada fatura corresponde a uma linha.

### 3. Configurar a automatização com IA

[Configure uma automatização]({{< relref "help/ai/ai-automations/setup-ai-automation" >}}) com o acionador «Quando uma linha é adicionada» e a ação de IA [Extract]({{< relref "help/ai/ai-automations/extract" >}}). Selecione a coluna de ficheiro como entrada e defina que dado é escrito em que coluna, por exemplo o «número da fatura» na coluna Número da fatura.

**Fotografias de faturas:** se guardar recibos como fotografia numa coluna de imagem, a ação de IA [OCR]({{< relref "help/ai/ai-automations/ocr" >}}) reconhece primeiro o texto da imagem. Em seguida, o Extract obtém os dados a partir desse texto.

### 4. Verificar e aprovar

A IA apresenta sugestões: verifique sobretudo os valores e as datas. Uma vista Kanban por estado mostra que faturas são novas, estão verificadas ou aprovadas. Outra automatização avisa a pessoa responsável assim que uma fatura está pronta para aprovação.

### 5. Passar os dados

Exporte as faturas aprovadas em CSV ou Excel para a contabilidade ou para o seu contabilista certificado, ou ligue o SeaTable a outros sistemas através da API, n8n, Make ou Zapier.

## Limites e dicas

-   **Verifique os resultados:** a IA pode enganar-se em documentos pouco legíveis. Preveja uma verificação antes da aprovação.
-   **Não é contabilidade:** o SeaTable não substitui o software de contabilidade nem um arquivo com valor probatório. Organiza a receção e a aprovação das faturas.
-   **Créditos de IA:** as ações de IA consomem créditos de IA: 12,5 por mês e por utilizador no plano Free, 50 no Plus e 500 no Enterprise. Se processar muitas faturas por mês, consulte a página de preços (ver Fontes).
-   **Proteção de dados:** no SeaTable Cloud, os dados e o modelo de IA estão alojados na Exoscale, na Alemanha. Os dados das suas faturas não são enviados à OpenAI, à Google nem a outros fornecedores norte-americanos e não são usados para treinar modelos.

## Perguntas frequentes

{{< faq "Como posso extrair automaticamente com IA os dados das faturas recebidas?" >}}
Com o software de contabilidade, que muitas vezes importa os dados de compras do e-Fatura (por exemplo, o TOConline), com uma ferramenta especializada como Parseur, Nanonets, Rossum ou Klippa, ou com uma base de dados com funções de IA como o SeaTable. No SeaTable, a ação de IA Extract lê a fatura em PDF e escreve os dados em colunas.
{{< /faq >}}

{{< faq "Se os dados já estão no e-Fatura, ainda preciso de IA?" >}}
Para a contabilidade, muitas vezes não. A IA ajuda com faturas de fornecedores estrangeiros, recibos e faturas em PDF ou papel que quer verificar, aprovar ou associar a projetos antes de seguirem para a contabilidade.
{{< /faq >}}

{{< faq "O SeaTable consegue ler fotografias de faturas?" >}}
Sim. A ação de IA OCR reconhece o texto em imagens; depois, o Extract obtém os dados de que precisa. Os ficheiros PDF são lidos diretamente pelo Extract.
{{< /faq >}}

{{< faq "Quanto custa extrair dados de faturas com o SeaTable?" >}}
O SeaTable é gratuito até 25 utilizadores. As ações de IA consomem créditos de IA (12,5 por mês e por utilizador no plano Free, 50 no Plus, 500 no Enterprise). O Plus custa 7 € e o Enterprise 14 € por utilizador e por mês com pagamento anual.
{{< /faq >}}

{{< faq "Os dados das minhas faturas saem da UE?" >}}
No SeaTable Cloud, não: os dados e o modelo de IA estão alojados na Exoscale, na Alemanha. Os dados não são usados para treinar modelos de IA.
{{< /faq >}}

## Fontes

Consultadas a 14 de dezembro de 2026.

-   Sage Portugal, QR code: o que é, quando entra em vigor e coimas: https://www.sage.com/pt-pt/blog/qr-code-o-que-e-quando-entra-em-vigor-coimas-aplicadas-por-falta-de-cumprimento/
-   CRN Contabilidade, TOConline: o que é, como funciona e preços: https://crncontabilidade.pt/blog/toconline-o-que-e-como-funciona-precos-e-novidades/
-   Klippa, digitalização de faturas: https://www.klippa.com/pt/blog/informacao/digitalizacao-de-faturas/
-   Parseur, preços: https://parseur.com/pricing
-   Nanonets, preços: https://nanonets.com/pricing
-   Rossum, preços: https://rossum.ai/pricing/
-   SeaTable, preços: https://seatable.com/pt/preco/
