---
title: 'Migração de bases de dados Baserow para SeaTable'
date: 2026-12-17
lastmod: '2026-12-17'
categories:
    - 'import-von-daten'
author: 'bha'
url: '/pt/ajuda/migrar-bases-baserow-seatable'
aliases:
    - '/pt/ajuda/migration-von-baserow-bases-zu-seatable'
seo:
    title: 'Migrar bases de dados Baserow para SeaTable com um script'
    description: 'Saiba como transferir uma base de dados Baserow para SeaTable, com ligações e fórmulas, usando um script de migração e outro de verificação.'
---

Pretende mudar as suas bases de dados Baserow para SeaTable? Com o script de migração apresentado neste artigo, pode transferir uma base de dados Baserow para SeaTable, **ligações incluídas**, diretamente a partir do editor de scripts do SeaTable. Conhecimentos básicos de Python são úteis, mas não indispensáveis.

Para saber em que se distinguem o SeaTable e o Baserow no dia a dia, leia a nossa página [SeaTable como alternativa ao Baserow]({{< relref "pages/landing-pages/alternatives/baserow-alternative" >}}) e a nossa [comparação entre Baserow, NocoDB e SeaTable]({{< relref "pages/landing-pages/compare/baserow-nocodb-seatable" >}}).

## Como migrar uma base de dados Baserow para SeaTable através de um script

O script de migração lê a sua base de dados Baserow através da API do Baserow e recria as respetivas tabelas, colunas, linhas, ligações, lookups, rollups e fórmulas numa base SeaTable. Em seguida, um segundo script compara o Baserow e o SeaTable para que possa verificar que nada se perdeu pelo caminho.

Apenas são necessárias algumas **entradas manuais** para que os scripts estejam prontos a ser utilizados. Neste artigo, explicamos como o fazer. No entanto, as vistas, os formulários e as automatizações não são transferidos: terá de os recriar após a migração.

{{< warning  type="warning" headline="Nota importante"  text="Ambos os scripts apenas leem a sua base de dados Baserow e nunca a modificam. O script de migração é funcional, mas ainda é beta: só foi testado numa base de teste, que provavelmente não cobre todos os casos. Os scripts são fornecidos tal como estão, sem qualquer garantia, e a sua utilização é da sua inteira responsabilidade. Verifique sempre os seus dados após a migração. Se tiver algum problema, deixe uma mensagem no [fórum SeaTable](https://forum.seatable.com/)." />}}

### 1\. Criar uma base

Crie uma [nova base]({{< relref "help/startseite/bases/eine-neue-base-erstellen" >}}) no SeaTable. O nome da base SeaTable não tem de corresponder ao nome da base de dados Baserow a importar. Pode escolher o nome livremente.

### 2\. Inserir o script

Na nova base, abra a [barra lateral de scripts]({{< relref "help/skripte/allgemein/anlegen-und-loeschen-eines-skriptes" >}}) clicando no ícone de script {{< seatable-icon icon="dtable-icon-script" >}} no cabeçalho da base, no canto superior direito. Em seguida, selecione **Adicionar script**. O script de migração é escrito na linguagem de programação Python. Portanto, selecione **Python**.

Agora, clique em **Copiar o script** e cole o script na janela do lado esquerdo do editor de scripts:

{{< code-file file="baserow_to_seatable.py" >}}

Não precisa de ler todo o código: só tem de alterar a secção **CONFIGURATION**, no início do script. Os **comentários no código** explicam cada definição. Os comentários são todas as linhas com um sinal de cardinal ('#') à esquerda. Estas linhas são ignoradas quando o script é executado, ou seja, pode alterar, apagar ou adicionar comentários sem afetar a funcionalidade do script.

Ao contrário dos comentários, as **indentações no código** são muito importantes quando se executa o script. Por favor, não as altere.

Não precisa de introduzir um token da API do SeaTable: quando o script é executado no editor de scripts, utiliza automaticamente a base em que está guardado.

### 3\. Introduzir o token e o ID da base de dados Baserow

Preencha as seguintes definições no início da secção CONFIGURATION. Os valores devem estar entre aspas simples.

- `BASEROW_TOKEN`: um **token de base de dados** (*database token*) da sua conta Baserow. No Baserow, clique no nome do seu espaço de trabalho no canto superior esquerdo, selecione **Settings** e depois **Database tokens** para criar um. A permissão de **leitura** é suficiente. Copie o token imediatamente, pois o Baserow não volta a mostrá-lo mais tarde.
- `BASEROW_DATABASE_ID`: o **ID da base de dados Baserow** que pretende migrar. Abra uma tabela da base de dados no Baserow: o ID é o número a seguir a `/database/` no URL, por exemplo `123456` em `https://baserow.io/database/123456/table/...`.
- `BASEROW_URL`: mantenha `https://api.baserow.io` se utilizar o Baserow Cloud. Se utilizar outro servidor Baserow, introduza o respetivo URL.

O resultado deverá ser semelhante a este, embora os seus valores sejam naturalmente diferentes:

```
BASEROW_URL = 'https://api.baserow.io'
BASEROW_TOKEN = 'xxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx'
BASEROW_DATABASE_ID = '123456'
```

### 4\. Ajustar as opções (opcional)

As restantes definições da secção CONFIGURATION são opcionais. Os seus valores predefinidos são adequados para a maioria das bases.

| **Definição** | **Valor predefinido** | **Efeito** |
| ------------- | --------------------- | ---------- |
| `SIMULATION` | `True` | `True`: o script apenas lê o Baserow e regista o que faria, sem alterar nada no SeaTable. `False`: o script efetua a migração. |
| `ONLY_TABLES` | `None` | Nomes das tabelas a migrar, por exemplo `['Customers', 'Orders']`. `None` migra todas as tabelas. As ligações a tabelas não migradas são ignoradas. |
| `TABLE_PREFIX` | `''` | Prefixo acrescentado aos nomes das tabelas criadas no SeaTable, por exemplo `'Baserow - '`. |
| `ID_COLUMN` | `'Baserow ID'` | Nome de uma coluna que guarda o ID de cada linha do Baserow, para que possa rastrear cada linha até ao Baserow. `None` não cria esta coluna. |
| `IMPORT_FILES` | `True` | `True`: os ficheiros das colunas de ficheiros são transferidos do Baserow e carregados no SeaTable. `False`: as colunas de ficheiros são criadas, mas ficam vazias. |
| `PERCENT_AS_FRACTION` | `True` | O Baserow guarda 50 para 50 %, enquanto o SeaTable espera 0,5. `True` converte os valores. |
| `PREFER_LINK_FORMULA` | `True` | `True`: os lookups e rollups são criados como [colunas Fórmula para ligações]({{< relref "help/base-editor/spaltentypen/die-spalte-formel-fuer-verknuepfungen" >}}). `False`: são criados como [colunas de fórmulas]({{< relref "help/base-editor/spaltentypen/die-formel-spalte" >}}). |

Excluir os ficheiros (`IMPORT_FILES = False`) pode reduzir significativamente o tempo de execução do script. Isto é particularmente útil para um teste de migração.

### 5\. Executar o script no modo de simulação

Execute sempre o script primeiro com `SIMULATION = True`. Neste modo, o script lê toda a base de dados Baserow, mas não altera nada no SeaTable.

Execute agora o script, clicando em **Executar Script**. Durante a execução, vê os passos executados no lado direito do editor: as tabelas, colunas, linhas e ligações que seriam criadas. No fim, um **relatório** lista tudo o que requer a sua atenção, por exemplo fórmulas a verificar ou colunas que não podem ser importadas.

{{< warning  headline="Nota importante"  text="Não feche a janela durante a execução do script, caso contrário o processo será interrompido. Saberá que o script terminou quando surgir um resultado no painel do lado direito." />}}

### 6\. Verificar a simulação

Agora verifique no registo que

- todas as tabelas e todas as colunas estão presentes,
- os tipos de coluna estão corretos e
- as ligações entre as tabelas estão corretas.

Como os tipos de coluna do Baserow e do SeaTable nem sempre coincidem exatamente, alguns tipos de coluna na base SeaTable serão diferentes dos da base de dados Baserow. A tabela a seguir mostra como os tipos de coluna do Baserow são transferidos para o SeaTable.

| **Tipo de coluna do Baserow** | **Importar para tipo de coluna do SeaTable** |
| ---------------------------- | -------------------------------------------- |
| AI prompt | Texto longo (valores estáticos) |
| Autonumber | Número (valores estáticos) |
| Boolean | Caixa de verificação |
| Button | – |
| Count | Fórmula para ligações (contagem) |
| Created by | Texto (nomes) |
| Created on | Data (valores estáticos) |
| Date | Data (com hora, se aplicável) |
| Duration | Duração |
| Email | Correio eletrónico |
| File | Ficheiro |
| Formula | Fórmula (traduzida) |
| Last modified | Data (valores estáticos) |
| Last modified by | Texto (nomes) |
| Link to table | Ligação a outras entradas |
| Long text | Texto longo |
| Lookup | Fórmula para ligações (lookup) |
| Multiple collaborators | Texto (nomes) |
| Multiple select | Seleção múltipla (com opções e cores) |
| Number | Número (mesmas casas decimais; formato de moeda, unidade ou percentagem) |
| Password | – |
| Phone number | Texto |
| Rating | Classificação (mesmo máximo) |
| Rollup | Fórmula para ligações (rollup) |
| Single line text | Texto |
| Single select | Seleção única (com opções e cores) |
| URL | URL |
| UUID | Texto |

Algumas colunas desempenham um papel especial:

- As **fórmulas** são traduzidas automaticamente para fórmulas do SeaTable. No entanto, algumas funções do Baserow não têm um equivalente exato no SeaTable. Por isso, cada fórmula é listada no relatório para que a possa verificar.
- Os **lookups, rollups e contagens** (Count) são criados como colunas Fórmula para ligações. Se o SeaTable recusar uma destas colunas, o script cria uma coluna de fórmula em alternativa e indica-o no relatório.
- Se uma coluna calculada não puder ser recriada de todo, por exemplo devido a uma função de rollup não suportada, os seus **valores são importados como valores estáticos** (números ou texto). Estas colunas também são listadas no relatório.
- Os **campos preenchidos automaticamente** (Autonumber, UUID, Created on, Last modified…) são importados como valores estáticos: o SeaTable não os atualiza.
- As **ligações** têm sempre dois lados no SeaTable. Se um campo do Baserow apontar para outra tabela sem um campo relacionado nessa tabela, o SeaTable precisa ainda assim de uma segunda coluna de ligação: o script acrescenta-a e indica-o no relatório.
- Os **nomes de colunas** que contêm um ponto ou chavetas são simplificados, pois não poderiam ser utilizados nas fórmulas do SeaTable. O script também o indica no relatório.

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
== Reading Baserow
Customers: 5 fields, 4 rows
Products: 7 fields, 5 rows
Orders: 10 fields, 5 rows
Order items: 6 fields, 9 rows
== Creating tables
Customers
Products
Orders
Order items
== Inserting rows
Customers: 4 rows
Products: 5 rows
Orders: 5 rows
Order items: 9 rows
== Links
Customers.Orders <-> Orders.Customer: 4 linked rows
Products.Order items <-> Order items.Product: 5 linked rows
Orders.Order items <-> Order items.Order: 5 linked rows
== Computed columns
Orders.Customer email: link-formula (lookup)
Orders.Items: link-formula (count_links)
Orders.Delivery days: formula → if(and(not(isempty("Ordered at")), not(isempty("Due date"))), rounddown(dateDif({Ordered at}, {Due date}, "S") / 86400))
Order items.SKU: link-formula (lookup)
Order items.Line total: formula → {Quantity} * rollup("Product", "Unit price", "sum")
Orders.Order total: link-formula (rollup)
== Report
- Orders.Delivery days: formula to be checked → if(and(not(isempty("Ordered at")), not(isempty("Due date"))), rounddown(dateDif({Ordered at}, {Due date}, "S") / 86400))
- Order items.Line total: formula to be checked → {Quantity} * rollup("Product", "Unit price", "sum")
```

As linhas que começam por um ponto de exclamação (`!`) assinalam colunas que requerem a sua atenção. Todas elas são repetidas no relatório final.

Se o script parar porque já existem na base tabelas com os mesmos nomes, apague essas tabelas ou defina um `TABLE_PREFIX`. Se não estiver satisfeito com o resultado final, [apague as tabelas]({{< relref "help/base-editor/tabellen/loeschen-einer-tabelle-aus-einer-base" >}}) criadas pelo script e recomece no passo 4.

### 8\. Verificar o resultado

Para garantir que todos os dados foram transferidos corretamente, um segundo script compara a base de dados Baserow com a base SeaTable. Tal como o script de migração, limita-se a ler dados: não altera nada, nem no Baserow nem no SeaTable.

Para cada tabela importada, o script de verificação compara

- o número de linhas (linhas em falta e linhas a mais),
- cada coluna simples, valor a valor (números, datas, seleções, caixas de verificação, textos, ficheiros…),
- as ligações: as linhas ligadas exatas, nos dois lados de cada relação,
- as colunas calculadas (fórmulas, lookups, rollups, contagens): o valor calculado pelo SeaTable face ao valor calculado pelo Baserow. É esta verificação que deteta fórmulas mal traduzidas, desvios de fuso horário e conversões de percentagem erradas.

Adicione um segundo script Python à base e cole nele o seguinte script:

{{< code-file file="verify_baserow_migration.py" >}}

Preencha `BASEROW_URL`, `BASEROW_TOKEN` e `BASEROW_DATABASE_ID` como no passo 3. Se alterou `ONLY_TABLES`, `TABLE_PREFIX`, `ID_COLUMN` ou `PERCENT_AS_FRACTION` no script de migração, utilize aqui **os mesmos valores**. Em seguida, clique em **Executar Script**.

Para cada tabela, o registo mostra `ok` para cada coluna sem diferenças e `!!` para cada coluna com diferenças, com alguns exemplos. Um resumo no fim lista todos os problemas encontrados. Os formatos de apresentação (moeda, percentagem, formato de data) não são verificados.

O registo de uma verificação bem-sucedida tem este aspeto (abreviado):

```
== Reading Baserow
4 table(s), 23 row(s)
== Customers
rows: Baserow 4, SeaTable 4, matched 4
== Products
rows: Baserow 5, SeaTable 5, matched 5
== Orders
rows: Baserow 5, SeaTable 5, matched 5
== Order items
rows: Baserow 9, SeaTable 9, matched 9
== Customers: columns
ok  Name (text -> text)
ok  Email (email -> email)
ok  Phone (phone_number -> text)
ok  Joined on (date -> date)
ok  Orders (link_row -> link)
== Products: columns
ok  Product (text -> text)
ok  SKU (text -> text)
ok  Category (single_select -> single-select)
ok  Unit price (number -> number)
ok  VAT (number -> number)
ok  Picture (file -> file)
ok  Order items (link_row -> link)
== Orders: columns
ok  Order number (text -> text)
ok  Ordered at (date -> date)
ok  Due date (date -> date)
ok  Status (single_select -> single-select)
ok  Customer (link_row -> link)
ok  Order items (link_row -> link)
ok  Customer email (lookup -> link-formula)
ok  Items (count -> link-formula)
ok  Order total (rollup -> link-formula)
ok  Delivery days (formula -> formula)
== Order items: columns
ok  Item (text -> text)
ok  Quantity (number -> number)
ok  Order (link_row -> link)
ok  Product (link_row -> link)
ok  SKU (lookup -> link-formula)
ok  Line total (formula -> formula)
== Summary
4 table(s), 28 column(s) checked
No difference found.
Not checked: display formats (currency, percent, date format), views, column order.
```

### 9\. Finalizar a migração

O script de migração transferiu os dados, mas a sua base ainda não está pronta a ser utilizada. **Reserve tempo suficiente para este passo**: se a sua base for grande, recriar todas as vistas, formulários e automatizações representa um trabalho considerável.

Em primeiro lugar, verifique as fórmulas e colunas listadas no relatório do script de migração, bem como as diferenças encontradas pelo script de verificação.

Em segundo lugar, tem de recriar os seguintes elementos, uma vez que não são transferidos da base de dados Baserow:

- as vistas, com os respetivos filtros, ordenações e colunas ocultas,
- os formulários,
- as automatizações, webhooks, aplicações e painéis,
- os colaboradores e as permissões,
- os comentários e o histórico dos registos,
- os valores predefinidos e as regras de validação,
- a ordem das colunas.

As linhas recebem uma nova data de criação no SeaTable. Se as suas tabelas Baserow contiverem campos Created on ou Last modified, os respetivos valores são importados como colunas de data normais.

Por fim, **remova o token do Baserow de ambos os scripts**: os colaboradores da base podem ler os scripts nela guardados. Se já não precisar da coluna `Baserow ID`, pode apagá-la.

## Área de FAQ

{{< faq "O script altera os dados na minha base de dados Baserow?" >}}Não. Ambos os scripts apenas leem a sua base de dados Baserow. Os dados na base de dados Baserow não são alterados.
{{< /faq >}}

{{< faq "O que devo fazer se receber uma mensagem de erro?" >}}Uma mensagem de erro na primeira execução não é de todo improvável. Há muitas razões para isso, por exemplo, um token incorreto, um ID de base de dados incorreto, falta de uma aspa ou indentação incorreta. Um único erro pode levar à anulação da execução do script.  
Se receber uma mensagem de erro, geralmente não se trata de um problema. Não se perdem dados no Baserow. Proceda da seguinte forma para encontrar a causa do erro:

- Na maioria dos casos, a mensagem de erro dá-lhe uma pista sobre onde encontrar o erro. Siga-a, corrija os parâmetros introduzidos e execute o script novamente.
- Se a migração tiver sido interrompida, apague as tabelas já criadas pelo script (ou defina outro `TABLE_PREFIX`) antes de o executar novamente.
- Se a mensagem de erro for incompreensível, verifique se todas as entradas estão corretas e tente novamente.
- Se nenhuma das dicas ajudar, procure ajuda no [Fórum SeaTable](https://forum.seatable.com/).

> **Nota importante**: Remova o token do Baserow e o ID da base de dados antes de publicar capturas de ecrã ou scripts no fórum.

{{< /faq >}}

{{< faq "Podem ser migradas bases de dados Baserow de qualquer dimensão?" >}}Em princípio, sim. No entanto, o procedimento apresentado neste artigo com o editor Python integrado está sujeito a um limite máximo de tempo de execução de 15 minutos, ou seja, os scripts que se prolongam por mais de 15 minutos são cancelados. Este limite pode ter um papel importante para bases com muitos registos ou muitos ficheiros. Neste caso, pode reduzir o tempo de execução excluindo os ficheiros (`IMPORT_FILES = False`). Caso contrário, execute o script a partir de um ambiente Python externo, por exemplo um IDE instalado no seu computador, onde o tempo de execução não é limitado. Nesse caso, instale as bibliotecas `seatable-api` e `requests` e introduza em `SEATABLE_API_TOKEN` um [token da API]({{< relref "help/integrationen/seatable-api/erzeugen-eines-api-tokens" >}}) da base SeaTable com permissões de leitura e escrita. Se não utilizar o SeaTable Cloud, introduza também o URL do seu servidor em `SEATABLE_SERVER_URL`.
{{< /faq >}}

{{< faq "É possível importar tabelas para uma base existente?" >}}Sim. O script não requer que a base esteja vazia, mas para se já existir uma tabela com o mesmo nome que uma tabela do Baserow. Nesse caso, utilize a definição `TABLE_PREFIX`. Ainda assim, uma base nova e vazia continua a ser a opção mais segura.
{{< /faq >}}

{{< faq "Posso migrar uma base de um servidor Baserow auto-hospedado?" >}}Sim. Introduza o URL do seu servidor Baserow em `BASEROW_URL`. Este servidor tem de estar acessível a partir do seu servidor SeaTable, pois é aí que o script é executado. Se não estiver, execute o script localmente num computador com acesso a ambos os servidores. Os scripts foram testados com o Baserow 3.0.
{{< /faq >}}
