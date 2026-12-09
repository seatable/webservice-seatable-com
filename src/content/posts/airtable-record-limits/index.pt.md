---
title: 'Airtable: limites de registos em 2026 – o que fazer quando a base está cheia e para onde mudar'
description: 'O Airtable limita os registos por base: 1.000 no Free, 50.000 no Team, 125.000 no Business. O que acontece ao atingir o limite, as suas opções e que alternativa não tem qualquer limite de linhas.'
date: 2026-12-08
lastmod: 2026-12-08
author: 'cdb'
url: '/pt/limites-registos-airtable'
color: '#c7bfff'
categories:
    - 'best-practice'
tags:
    - 'Ferramentas e plugins'
    - 'Quando o Excel já não é suficiente'
seo:
    title: 'Airtable: limites de registos 2026 – opções e para onde mudar'
    description: 'Limites de registos do Airtable por plano, o que acontece quando a base está cheia, cinco saídas e como o SeaTable Big Data elimina o limite de linhas. Com fontes.'
register:
   show: true
---

**Atualizado a 8 de dezembro de 2026.** Verificámos todos os limites e preços nos sites oficiais dos fornecedores a 8 de dezembro de 2026. As fontes estão indicadas no final deste artigo.

> **Sobre este artigo:** Somos o fabricante do SeaTable. Explicamos os limites do Airtable e todas as suas opções, incluindo as que não passam por mudar para o SeaTable.

O Airtable limita o número de registos por base, e o limite conta todas as tabelas da base em conjunto. Quando o atinge, deixa de poder adicionar registos ou anexos. Os dados existentes mantêm-se, mas a base deixa de crescer. Este artigo mostra os limites de cada plano, o que pode fazer em relação a eles e que ferramentas comportam mais dados.

## Em resumo

- **Limites do Airtable:** 1.000 registos por base no Free, 50.000 no Team, 125.000 no Business. Acima disso, apenas o Enterprise Scale com HyperDB, a um preço sob consulta.
- **Se atinge estes limites com frequência, mude para o SeaTable.** Funciona como o Airtable, custa 14 € em vez de 45 $ por utilizador para mais capacidade e elimina o limite de linhas: com o armazenamento Big Data no plano Enterprise, uma base comporta milhões de linhas. Importa as suas bases do Airtable com poucos cliques.
- **Outras opções:** o Baserow, o NocoDB e o Teable elevam o limite para um milhão de linhas por espaço de trabalho ou espaço. Arquivar registos antigos ou dividir a base permite ganhar tempo no Airtable.

## Limites do Airtable por plano

| | Free | Team | Business | Enterprise Scale |
|---|---|---|---|---|
| Registos por base | 1.000 | 50.000 | 125.000 | não publicado |
| Anexos por base | 1 GB | 20 GB | 100 GB | não publicado |
| Chamadas à API por mês | 1.000 por espaço de trabalho | 100.000 por espaço de trabalho | ilimitadas | não publicado |
| Execuções de automatizações por mês | 100 | 25.000 | 100.000 | não publicado |
| Preço por utilizador e por mês (pagamento anual) | 0 $ | 20 $ | 45 $ | sob consulta |

O limite de registos aplica-se por base, não por tabela. Uma base com cinco tabelas de 10.000 registos cada já atingiu o limite do plano Team.

**HyperDB para conjuntos de dados muito grandes:** no plano Enterprise Scale, o Airtable oferece o HyperDB, uma camada de armazenamento fora da base para até 100 milhões de registos por tabela. Os dados de sistemas como o Snowflake ou o Databricks são sincronizados para o HyperDB e podem depois ser trazidos para as bases. O HyperDB tem limites claros: as alterações feitas numa base não são sincronizadas de volta, as tabelas HyperDB suportam apenas alguns tipos de campo (texto, número, data, seleção única), o Enterprise Scale inclui cinco tabelas HyperDB por organização e o HyperDB não está disponível com residência de dados na Europa.

## O que acontece quando atinge o limite?

Deixa de poder adicionar registos ou carregar anexos na base. O Airtable não elimina quaisquer dados. As automatizações e integrações que criam novos registos falham, o que muitas vezes só se nota quando uma importação ou um formulário deixa de funcionar.

## Cinco saídas antes de mudar

1. **Arquivar registos antigos.** Exporte como CSV os registos com que já não trabalha ou mova-os para uma base de arquivo separada. Assim, a base ativa mantém-se pequena, mas os dados arquivados deixam de estar ligados ao resto.
2. **Dividir a base.** Divida os dados por ano, região ou equipa em várias bases e ligue-as com o Airtable Sync. Funciona, mas os relatórios sobre todos os dados tornam-se mais complicados.
3. **Passar para o Business.** 125.000 em vez de 50.000 registos por base, por 45 $ em vez de 20 $ por utilizador e por mês.
4. **Enterprise Scale com HyperDB.** Para conjuntos de dados muito grandes sincronizados a partir de data warehouses, a um preço sob consulta.
5. **Mudar para uma ferramenta com limites mais elevados ou sem limite.** Veja a comparação abaixo.

## Alternativas ao Airtable e os seus limites de registos

A maioria das alternativas sobe o limite. O SeaTable elimina-o: com o armazenamento Big Data, uma base pode conter um número ilimitado de linhas no plano Enterprise normal.

| Ferramenta | Limite mais elevado na cloud | Plano e preço por utilizador e por mês (anual) | A que se aplica o limite | Self-hosting |
|---|---|---|---|---|
| **SeaTable** | **ilimitado** com Big Data; 100.000 linhas por base nas vistas normais | Enterprise, 14 € | por base; sem limite por equipa | sim |
| Baserow | 1.000.000 de linhas | Enterprise, sob consulta | por espaço de trabalho | sim, sem limite de linhas |
| NocoDB | 1.000.000 de registos | Scale, 45 $ | por espaço de trabalho | sim, ilimitado |
| Teable | 1.000.000 de linhas | Business, 20 $ | por espaço | sim |
| SmartSuite | 400.000 registos | Enterprise, sob consulta | por tabela (solution) | não |
| Grist | 150.000 registos | Business, 24 $ | por documento | sim |
| Airtable | 125.000 registos; HyperDB até 100 milhões | Business, 45 $; HyperDB apenas no Enterprise Scale | por base | não |

Nos planos gratuitos, os limites são: SeaTable 10.000 linhas e 25 utilizadores, Grist 5.000 registos por documento, Baserow 3.000 linhas, NocoDB e Teable 1.000 cada, Airtable 1.000 registos por base. O SmartSuite não tem plano gratuito.

## Sem limite de linhas com o SeaTable Big Data

No SeaTable, uma base comporta até 100.000 linhas no armazenamento normal no plano Enterprise e até 200.000 no SeaTable Dedicated. Não há limite para o número de bases nem para o número total de linhas da sua equipa. Para ainda mais dados, ative o [armazenamento Big Data]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}) numa base. A partir daí, a base pode conter milhões de linhas.

**Como funciona:**
- As linhas são criadas como habitualmente nas vistas normais e depois movidas para o armazenamento Big Data, manualmente ou de forma automática com uma automatização que arquiva linhas segundo um calendário.
- Numa vista Big Data, filtra, ordena, agrupa e analisa todas as linhas, incluindo as arquivadas.
- Se precisar de voltar a trabalhar com linhas arquivadas, move-as de volta para o armazenamento normal.

**Utilizações típicas:** históricos de encomendas e transações, registos de log e dados de sensores, arquivos de projetos ou tickets concluídos e todos os dados que precisa de manter pesquisáveis sem os editar todos os dias.

**Limitações que deve conhecer.** O armazenamento Big Data foi concebido para guardar e analisar grandes volumes de dados, não para os editar em conjunto em tempo real ([todas as limitações]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})):
- As alterações a linhas Big Data não são sincronizadas em tempo real; os outros utilizadores só as veem depois de recarregar a página.
- As vistas Big Data não podem ser partilhadas.
- Só é possível criar novas linhas nas vistas normais.
- As ligações em linhas Big Data não podem ser alteradas.

**O que mais ajuda com grandes conjuntos de dados no SeaTable:** scripts em Python e JavaScript para alterações e importações em massa, 50.000 chamadas à API por utilizador e por mês no Enterprise e a possibilidade de executar o SeaTable nos seus próprios servidores.

**Mudar do Airtable:** ao criar uma base, escolha "Importar do Airtable" e introduza o Base ID e um Personal Access Token. São transferidas as tabelas, as linhas, incluindo os anexos, e as vistas. Os detalhes estão no [guia de migração]({{< relref "help/startseite/import-von-daten/migration-von-airtable-bases-zu-seatable" >}}).

## Quando outra ferramenta é a melhor escolha

- **Precisa de mais de 100.000 linhas numa única tabela que muitas pessoas editam ao mesmo tempo:** o Baserow Enterprise, o NocoDB Scale ou o Teable Business permitem até um milhão de linhas com colaboração completa.
- **Os seus dados já estão em PostgreSQL ou MySQL:** o NocoDB coloca uma interface de folha de cálculo diretamente sobre a sua base de dados.
- **Os seus grandes conjuntos de dados vêm de um data warehouse e já utiliza o Airtable Enterprise Scale:** o HyperDB pode ser a opção mais simples.

Uma comparação mais ampla de preços, alojamento e funcionalidades encontra-se no nosso artigo [As 8 melhores alternativas ao Airtable]({{< relref "posts/airtable-alternativen" >}}).

{{< faq "Qual é o limite de registos do Airtable?" >}}
1.000 registos por base no plano Free, 50.000 no Team e 125.000 no Business (situação a 8 de dezembro de 2026). O Airtable não publica um número para o Enterprise Scale. O HyperDB, disponível apenas no Enterprise Scale, armazena até 100 milhões de registos por tabela fora da base.
{{< /faq >}}

{{< faq "O limite aplica-se por tabela ou por base?" >}}
Por base. Todos os registos de todas as tabelas de uma base contam para o limite.
{{< /faq >}}

{{< faq "O que acontece quando atinjo o limite?" >}}
Não pode adicionar novos registos nem anexos. Os dados existentes não são eliminados. Os formulários, automatizações e integrações que criam registos deixam de funcionar até libertar espaço ou mudar para um plano superior.
{{< /faq >}}

{{< faq "Que alternativa ao Airtable não tem limite de registos?" >}}
O SeaTable. Com o armazenamento Big Data no plano Enterprise, uma base pode conter um número ilimitado de linhas. Até 100.000 linhas por base são editadas nas vistas normais com colaboração em tempo real; acima disso, as linhas são guardadas, pesquisadas e analisadas nas vistas Big Data. Em self-hosting, o Baserow e o NocoDB também não têm limite de linhas.
{{< /faq >}}

{{< faq "Como mudo uma base cheia do Airtable para o SeaTable?" >}}
Utilize "Importar do Airtable" ao criar uma base no SeaTable. Precisa do Base ID da sua base do Airtable e de um Personal Access Token. São transferidas todas as tabelas, as linhas, incluindo os anexos, as vistas e a maioria dos tipos de coluna. As fórmulas, automatizações e interfaces têm de ser configuradas de novo.
{{< /faq >}}

## Fontes

Consultadas a 8 de dezembro de 2026.

- **Airtable:** [Planos do Airtable](https://support.airtable.com/docs/airtable-plans), [Preços](https://airtable.com/pricing), [HyperDB](https://www.airtable.com/platform/hyperdb), [HyperDB no Airtable](https://support.airtable.com/articles/3743959677-hyperdb-in-airtable)
- **Baserow:** [Preços](https://baserow.io/pricing)
- **NocoDB:** [Preços](https://nocodb.com/pricing)
- **Teable:** [Preços](https://teable.ai/pricing)
- **SmartSuite:** [Preços](https://www.smartsuite.com/pricing)
- **Grist:** [Preços](https://www.getgrist.com/pricing/)
- **SeaTable:** [Preços]({{< relref "pages/prices" >}}), [Big Data]({{< relref "help/base-editor/big-data/potenzial-big-data" >}}), [Limitações do Big Data]({{< relref "help/base-editor/big-data/einschraenkungen-in-der-nutzung-von-big-data" >}})

## Histórico de alterações

- **8 de dezembro de 2026:** Primeira versão.
