---
title: 'Migração de bases NocoDB para SeaTable'
date: 2026-11-19
lastmod: '2026-12-17'
categories:
    - 'import-von-daten'
author: 'bha'
url: '/pt/ajuda/migrar-bases-nocodb-seatable'
aliases:
    - '/pt/ajuda/migration-von-nocodb-bases-zu-seatable'
seo:
    title: 'Migrar bases NocoDB para SeaTable com um script'
    description: 'Saiba como transferir uma base NocoDB para SeaTable, com ligações, lookups e fórmulas, usando um script de migração em Python e um script de verificação.'
---

Pretende mudar as suas bases NocoDB para SeaTable? Com o script de migração apresentado neste artigo, pode transferir uma base NocoDB para SeaTable, **ligações incluídas**, diretamente a partir do editor de scripts do SeaTable. Conhecimentos básicos de Python são úteis, mas não indispensáveis.

Para saber em que se distinguem o SeaTable e o NocoDB no dia a dia, leia a nossa página [SeaTable como alternativa ao NocoDB]({{< relref "pages/landing-pages/alternatives/nocodb-alternative" >}}) e a nossa [comparação entre Baserow, NocoDB e SeaTable]({{< relref "pages/landing-pages/compare/baserow-nocodb-seatable" >}}).

## Como migrar uma base do NocoDB para SeaTable através de um script

O script de migração lê a sua base NocoDB através da API do NocoDB e recria as respetivas tabelas, colunas, linhas, ligações, lookups, rollups e fórmulas numa base SeaTable. Em seguida, um segundo script compara o NocoDB e o SeaTable para que possa verificar que nada se perdeu pelo caminho.

Apenas são necessárias algumas **entradas manuais** para que os scripts estejam prontos a ser utilizados. Neste artigo, explicamos como o fazer. No entanto, as vistas, os formulários e as automatizações não são transferidos: terá de os recriar após a migração.

{{< warning  type="warning" headline="Nota importante"  text="Ambos os scripts apenas leem a sua base NocoDB e nunca a modificam. O script de migração é funcional, mas ainda é beta: só foi testado numa base de teste, que provavelmente não cobre todos os casos. Os scripts são fornecidos tal como estão, sem qualquer garantia, e a sua utilização é da sua inteira responsabilidade. Verifique sempre os seus dados após a migração. Se tiver algum problema, deixe uma mensagem no [fórum SeaTable](https://forum.seatable.com/)." />}}

### 1\. Criar uma base

Crie uma [nova base]({{< relref "help/startseite/bases/eine-neue-base-erstellen" >}}) no SeaTable. O nome da base SeaTable não tem de corresponder ao nome da base NocoDB a importar. Pode escolher o nome livremente.

### 2\. Inserir o script

Na nova base, abra a [barra lateral de scripts]({{< relref "help/skripte/allgemein/anlegen-und-loeschen-eines-skriptes" >}}) clicando no ícone de script {{< seatable-icon icon="dtable-icon-script" >}} no cabeçalho da base, no canto superior direito. Em seguida, selecione **Adicionar script**. O script de migração é escrito na linguagem de programação Python. Portanto, selecione **Python**.

Agora, clique em **Copiar o script** e cole o script na janela do lado esquerdo do editor de scripts:

{{< code-file file="nocodb_to_seatable_editor.py" >}}

Não precisa de ler todo o código: só tem de alterar a secção **CONFIGURATION**, no início do script. Os **comentários no código** explicam cada definição. Os comentários são todas as linhas com um sinal de cardinal ('#') à esquerda. Estas linhas são ignoradas quando o script é executado, ou seja, pode alterar, apagar ou adicionar comentários sem afetar a funcionalidade do script.

Ao contrário dos comentários, as **indentações no código** são muito importantes quando se executa o script. Por favor, não as altere.

Não precisa de introduzir um token da API do SeaTable: quando o script é executado no editor de scripts, utiliza automaticamente a base em que está guardado.

### 3\. Introduzir o token da API e o ID da base do NocoDB

Preencha as seguintes definições no início da secção CONFIGURATION. Os valores devem estar entre aspas simples.

- `NOCODB_TOKEN`: um **token da API** da sua conta NocoDB. No NocoDB, abra o menu da conta, selecione **Account settings** e depois **Tokens** para criar um.
- `NOCODB_BASE_ID`: o **ID da base NocoDB** que pretende migrar. Abra a base no NocoDB: o ID é a parte do URL que começa por um "p", por exemplo `https://app.nocodb.com/#/wxxxxxxx/pxxxxxxxxxxxxxx/...`.
- `NOCODB_URL`: mantenha `https://app.nocodb.com` se utilizar o NocoDB Cloud. Se utilizar outro servidor NocoDB, introduza o respetivo URL.

O resultado deverá ser semelhante a este, embora os seus valores sejam naturalmente diferentes:

```
NOCODB_URL = 'https://app.nocodb.com'
NOCODB_TOKEN = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
NOCODB_BASE_ID = 'pxxxxxxxxxxxxxx'
```

### 4\. Ajustar as opções (opcional)

As restantes definições da secção CONFIGURATION são opcionais. Os seus valores predefinidos são adequados para a maioria das bases.

| **Definição** | **Valor predefinido** | **Efeito** |
| ------------- | --------------------- | ---------- |
| `SIMULATION` | `True` | `True`: o script apenas lê o NocoDB e regista o que faria, sem alterar nada no SeaTable. `False`: o script efetua a migração. |
| `ONLY_TABLES` | `None` | Nomes das tabelas a migrar, por exemplo `['Customers', 'Orders']`. `None` migra todas as tabelas. As ligações a tabelas não migradas são ignoradas. |
| `TABLE_PREFIX` | `''` | Prefixo acrescentado aos nomes das tabelas criadas no SeaTable, por exemplo `'NocoDB - '`. |
| `ID_COLUMN` | `'NocoDB ID'` | Nome de uma coluna que guarda o ID de cada registo do NocoDB, para que possa rastrear cada linha até ao NocoDB. `None` não cria esta coluna. |
| `IMPORT_ATTACHMENTS` | `True` | `True`: os ficheiros das colunas de anexos são transferidos do NocoDB e carregados no SeaTable. `False`: as colunas de anexos são criadas, mas ficam vazias. |
| `PERCENT_AS_FRACTION` | `True` | O NocoDB guarda 50 para 50 %, enquanto o SeaTable espera 0,5. `True` converte os valores. |
| `PREFER_LINK_FORMULA` | `True` | `True`: os lookups e rollups são criados como [colunas Fórmula para ligações]({{< relref "help/base-editor/spaltentypen/die-spalte-formel-fuer-verknuepfungen" >}}). `False`: são criados como [colunas de fórmulas]({{< relref "help/base-editor/spaltentypen/die-formel-spalte" >}}). |
| `NOCODB_MAX_REQUESTS_PER_SECOND` | `4` | O NocoDB Cloud permite 5 pedidos à API por segundo: mantenha um valor inferior. |

Excluir os anexos (`IMPORT_ATTACHMENTS = False`) pode reduzir significativamente o tempo de execução do script. Isto é particularmente útil para um teste de migração.

### 5\. Executar o script no modo de simulação

Execute sempre o script primeiro com `SIMULATION = True`. Neste modo, o script lê toda a base NocoDB, mas não altera nada no SeaTable.

Execute agora o script, clicando em **Executar Script**. Durante a execução, vê os passos executados no lado direito do editor: as tabelas, colunas, linhas e ligações que seriam criadas. No fim, um **relatório** lista tudo o que requer a sua atenção, por exemplo fórmulas a verificar ou colunas que não podem ser importadas.

{{< warning  headline="Nota importante"  text="Não feche a janela durante a execução do script, caso contrário o processo será interrompido. Saberá que o script terminou quando surgir um resultado no painel do lado direito." />}}

### 6\. Verificar a simulação

Agora verifique no registo que

- todas as tabelas e todas as colunas estão presentes,
- os tipos de coluna estão corretos e
- as ligações entre as tabelas estão corretas.

Como os tipos de coluna do NocoDB e do SeaTable nem sempre coincidem exatamente, alguns tipos de coluna na base SeaTable serão diferentes dos da base NocoDB. A tabela a seguir mostra como os tipos de coluna do NocoDB são transferidos para o SeaTable.

| **Tipo de coluna do NocoDB** | **Importar para tipo de coluna do SeaTable** |
| ---------------------------- | -------------------------------------------- |
| Attachment | Ficheiro |
| AutoNumber | Número |
| Barcode | – |
| Button | – |
| Checkbox | Caixa de verificação |
| Count | – |
| CreatedBy | Texto (endereço de e-mail) |
| CreatedTime | Data (com hora) |
| Currency | Número (formato de moeda) |
| Date | Data |
| DateTime | Data (com hora) |
| Decimal | Número (mesmas casas decimais) |
| Duration | Duração |
| Email | Correio eletrónico |
| Formula | Fórmula (traduzida) |
| GeoData | Texto |
| JSON | Texto longo |
| LastModifiedBy | Texto (endereço de e-mail) |
| LastModifiedTime | Data (com hora) |
| Links | Ligação a outras entradas |
| LongText | Texto longo |
| Lookup | Fórmula para ligações (lookup) |
| MultiSelect | Seleção múltipla (com opções e cores) |
| Number | Número |
| Percent | Número (formato de percentagem) |
| PhoneNumber | Texto |
| QrCode | – |
| Rating | Classificação (mesmo máximo e mesma cor; os círculos do NocoDB passam a estrelas) |
| Rollup | Fórmula para ligações (rollup) |
| SingleLineText | Texto |
| SingleSelect | Seleção única (com opções e cores) |
| Time | Texto |
| URL | URL |
| User | Texto (endereço de e-mail) |
| Year | Número |

As colunas de fórmula e os tipos de coluna Lookup e Rollup do NocoDB desempenham um papel especial:

- As **fórmulas** são traduzidas automaticamente para fórmulas do SeaTable. No entanto, algumas funções do NocoDB não têm um equivalente exato no SeaTable. Por isso, cada fórmula é listada no relatório para que a possa verificar.
- Os **lookups e rollups** são criados como colunas Fórmula para ligações. Se o SeaTable recusar uma destas colunas, o script cria uma coluna de fórmula em alternativa e indica-o no relatório.
- Se uma coluna calculada não puder ser recriada de todo, por exemplo devido a uma função de rollup não suportada, os seus **valores são importados como valores estáticos** (números ou texto). Estas colunas também são listadas no relatório.

Se algo não estiver correto, ajuste as definições do passo 4 e execute novamente a simulação. Pode executar a simulação as vezes que quiser.

### 7\. Migrar a base

Se estiver satisfeito com a verificação no passo 6, a base pode ser migrada.

No script, altere `SIMULATION = True` para `SIMULATION = False`:

```
SIMULATION = False
```

Execute o script novamente, clicando em **Executar Script**. Mais uma vez, pode observar a execução do script no lado direito e ver em segundo plano a criação das tabelas e colunas. O script

1. cria as tabelas e as colunas simples e, em seguida, insere as linhas,
2. cria as colunas de ligação e liga as linhas,
3. cria as colunas calculadas: fórmulas, lookups e rollups.

{{< warning  headline="Nota importante"  text="Não feche a janela durante a execução do script, caso contrário o processo será interrompido." />}}

No fim, leia atentamente o relatório: lista as colunas e fórmulas que deve verificar. O registo de uma migração tem este aspeto (abreviado):

```
== Reading NocoDB
Customers: 7 columns
4 records
Products: 8 columns
5 records
Orders: 12 columns
5 records
Order Items: 7 columns
9 records
links Orders.Customer -> Customers
links Order Items.Product -> Products
links Order Items.Order -> Orders
== Creating tables
Customers
Products
Orders
Order Items
== Inserting rows
Customers: 4 rows
Products: 5 rows
Orders: 5 rows
Order Items: 9 rows
== Links
Orders.Customer <-> Customers (mo): 5 linked rows
Order Items.Product <-> Products (mo): 9 linked rows
Order Items.Order <-> Orders (mo): 9 linked rows
== Computed columns
Orders.Customer Email: link-formula (lookup)
Order Items.Product SKU: link-formula (lookup)
! Order Items.Line Total: formula to be checked → round({Quantity} * {Unit Price}, 2)
Orders.Order Total: link-formula (rollup)
== Report
- Order Items.Line Total: formula to be checked → round({Quantity} * {Unit Price}, 2)
```

As linhas que começam por um ponto de exclamação (`!`) assinalam colunas que requerem a sua atenção. Todas elas são repetidas no relatório final.

Se o script parar porque já existem na base tabelas com os mesmos nomes, apague essas tabelas ou defina um `TABLE_PREFIX`. Se não estiver satisfeito com o resultado final, [apague as tabelas]({{< relref "help/base-editor/tabellen/loeschen-einer-tabelle-aus-einer-base" >}}) criadas pelo script e recomece no passo 4.

### 8\. Verificar o resultado

Para garantir que todos os dados foram transferidos corretamente, um segundo script compara a base NocoDB com a base SeaTable. Tal como o script de migração, limita-se a ler dados: não altera nada, nem no NocoDB nem no SeaTable.

Para cada tabela importada, o script de verificação compara

- o número de linhas (linhas em falta e linhas a mais),
- cada coluna simples, valor a valor (números, datas, seleções, caixas de verificação, textos, anexos…),
- as ligações: os registos ligados exatos nos lados "many to one", o número de ligações nos outros lados,
- as colunas calculadas (fórmulas, lookups, rollups): o valor calculado pelo SeaTable face ao valor calculado pelo NocoDB. É esta verificação que deteta fórmulas mal traduzidas, desvios de fuso horário e conversões de percentagem erradas.

Adicione um segundo script Python à base e cole nele o seguinte script:

{{< code-file file="verify_migration_editor.py" >}}

Preencha `NOCODB_URL`, `NOCODB_TOKEN` e `NOCODB_BASE_ID` como no passo 3. Se alterou `ONLY_TABLES`, `TABLE_PREFIX`, `ID_COLUMN` ou `PERCENT_AS_FRACTION` no script de migração, utilize aqui **os mesmos valores**. Em seguida, clique em **Executar Script**.

Para cada tabela, o registo mostra `ok` para cada coluna sem diferenças e `!!` para cada coluna com diferenças, com alguns exemplos. Um resumo no fim lista todos os problemas encontrados. Os formatos de apresentação (moeda, percentagem, formato de data) não são verificados.

O registo de uma verificação bem-sucedida tem este aspeto (abreviado):

```
== Reading NocoDB
4 table(s), 23 record(s)
== Customers
rows: NocoDB 4, SeaTable 4, matched 4
== Products
rows: NocoDB 5, SeaTable 5, matched 5
== Orders
rows: NocoDB 5, SeaTable 5, matched 5
== Order Items
rows: NocoDB 9, SeaTable 9, matched 9
== Customers: columns
ok Customer Name (SingleLineText -> text)
ok Email (Email -> email)
ok Joined On (Date -> date)
ok Orders (LinkToAnotherRecord -> link)
== Products: columns
ok Product Name (SingleLineText -> text)
ok Unit Price (Currency -> number)
ok Product Image (Attachment -> file)
ok Order Items (LinkToAnotherRecord -> link)
== Orders: columns
ok Order Number (SingleLineText -> text)
ok Ordered At (DateTime -> date)
ok Customer (LinkToAnotherRecord -> link)
ok Order Items (LinkToAnotherRecord -> link)
ok Customer Email (Lookup -> link-formula)
ok Order Total (Rollup -> link-formula)
== Order Items: columns
ok Quantity (Number -> number)
ok Unit Price (Currency -> number)
ok Order (LinkToAnotherRecord -> link)
ok Product (LinkToAnotherRecord -> link)
ok Product SKU (Lookup -> link-formula)
ok Line Total (Formula -> formula)
== Summary
4 table(s), 34 column(s) checked
No difference found.
Not checked: display formats (currency, percent, date format), views, column order.
```

### 9\. Finalizar a migração

O script de migração transferiu os dados, mas a sua base ainda não está pronta a ser utilizada. **Reserve tempo suficiente para este passo**: se a sua base for grande, recriar todas as vistas, formulários e automatizações representa um trabalho considerável.

Em primeiro lugar, verifique as fórmulas e colunas listadas no relatório do script de migração, bem como as diferenças encontradas pelo script de verificação.

Em segundo lugar, tem de recriar os seguintes elementos, uma vez que não são transferidos da base NocoDB:

- as vistas, com os respetivos filtros, ordenações e colunas ocultas,
- os formulários,
- as automatizações, webhooks, scripts e extensões,
- os colaboradores e as permissões,
- os comentários e o histórico dos registos,
- os valores predefinidos e as regras de validação,
- a ordem das colunas.

As linhas recebem uma nova data de criação no SeaTable. Se as suas tabelas NocoDB contiverem colunas CreatedTime ou LastModifiedTime, os respetivos valores são importados como colunas de data normais.

Por fim, **remova o token da API do NocoDB de ambos os scripts**: os colaboradores da base podem ler os scripts nela guardados. Se já não precisar da coluna `NocoDB ID`, pode apagá-la.

## Área de FAQ

{{< faq "O script altera os dados na minha base NocoDB?" >}}Não. Ambos os scripts apenas leem a sua base NocoDB. Os dados na base NocoDB não são alterados.
{{< /faq >}}

{{< faq "O que devo fazer se receber uma mensagem de erro?" >}}Uma mensagem de erro na primeira execução não é de todo improvável. Há muitas razões para isso, por exemplo, um token incorreto, um ID de base incorreto, falta de uma aspa ou indentação incorreta. Um único erro pode levar à anulação da execução do script.  
Se receber uma mensagem de erro, geralmente não se trata de um problema. Não se perdem dados no NocoDB. Proceda da seguinte forma para encontrar a causa do erro:

- Na maioria dos casos, a mensagem de erro dá-lhe uma pista sobre onde encontrar o erro. Siga-a, corrija os parâmetros introduzidos e execute o script novamente.
- Se a migração tiver sido interrompida, apague as tabelas já criadas pelo script (ou defina outro `TABLE_PREFIX`) antes de o executar novamente.
- Se a mensagem de erro for incompreensível, verifique se todas as entradas estão corretas e tente novamente.
- Se nenhuma das dicas ajudar, procure ajuda no [Fórum SeaTable](https://forum.seatable.com/).

> **Nota importante**: Remova o token da API do NocoDB e o ID da base antes de publicar capturas de ecrã ou scripts no fórum.

{{< /faq >}}

{{< faq "Podem ser migradas bases NocoDB de qualquer dimensão?" >}}Em princípio, sim. No entanto, o procedimento apresentado neste artigo com o editor Python integrado está sujeito a um limite máximo de tempo de execução de 15 minutos, ou seja, os scripts que se prolongam por mais de 15 minutos são cancelados. Este limite pode ter um papel importante para bases com muitos registos ou muitos anexos. Neste caso, pode reduzir o tempo de execução excluindo os anexos (`IMPORT_ATTACHMENTS = False`). Caso contrário, execute o script a partir de um ambiente Python externo, por exemplo um IDE instalado no seu computador, onde o tempo de execução não é limitado. Nesse caso, instale as bibliotecas `seatable-api` e `requests` e introduza em `SEATABLE_API_TOKEN` um [token da API]({{< relref "help/integrationen/seatable-api/erzeugen-eines-api-tokens" >}}) da base SeaTable com permissões de leitura e escrita. Se não utilizar o SeaTable Cloud, introduza também o URL do seu servidor em `SEATABLE_SERVER_URL`.
{{< /faq >}}

{{< faq "É possível importar tabelas para uma base existente?" >}}Sim. O script não requer que a base esteja vazia, mas para se já existir uma tabela com o mesmo nome que uma tabela do NocoDB. Nesse caso, utilize a definição `TABLE_PREFIX`. Ainda assim, uma base nova e vazia continua a ser a opção mais segura.
{{< /faq >}}

{{< faq "Posso migrar uma base de um servidor NocoDB auto-hospedado?" >}}Sim. Introduza o URL do seu servidor NocoDB em `NOCODB_URL`. O script utiliza a versão 2 da API do NocoDB.
{{< /faq >}}
