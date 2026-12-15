---
title: 'Preços SeaTable: Tarifas transparentes para cada tamanho de equipa'
description: ''
date: '2025-03-30'
url: '/pt/preco'
aliases:
    - '/pt/preise/'
    - '/pt/prices/'
seo:
    title: 'Preços SeaTable: Planos para todos os times'
    description: 'Explore todos os recursos, compare planos SeaTable e encontre a melhor solução para sua equipe.'

sections:
    - name: hero-price
      weight: 1
      title: SeaTable Cloud. Feito sob medida para você.
      subtitle: O que oferecemos
      text: Comece gratuitamente e obtenha mais recursos e limites maiores a partir de € 7 por usuário/mês quando precisar
      title2: SeaTable Server. Controle total para a sua organização.
      subtitle2: O que você recebe
      text2: Instale o SeaTable no seu próprio servidor e beneficie-se da máxima soberania de dados, personalização individual e de todas as funcionalidades empresariais.

    - name: 'price-1'
      weight: 2
      xshow: 'showCloud'

    - name: price-table
      weight: 3
      xshow: 'showCloud'
      classes:
          - curved
          - bg-gray-100
      title: Compare todos os detalhes
      table:
          head: ['Grátis', 'Plus', 'Enterprise', 'Dedicado']
          rows:
              - type: section
                label: 'Preço (por usuário, sem IVA)'
              - key: 'Faturamento anual'
                values: ['0€', '7€', '14€', '*']
              - key: 'Faturamento mensal'
                values: ['0€', '9€', '18€', '*']
              - type: section
                label: 'Uso (total por equipe)'
              - key: 'Utilizadores'
                values: ['25', '∞', '∞', '∞']
              - key: 'Bases'
                values: ['∞', '∞', '∞', '∞']
              - key: 'Tabelas'
                values: ['∞', '∞', '∞', '∞']
              - key: 'Linhas'
                values: ['10.000', '50.000', '∞', '∞']
              - key: 'Máximo de linhas numa base'
                values: ['10.000', '50.000', '∞', '∞']
              - key: 'Espaço de armazenamento'
                values: ['2 GB', '50 GB', '100 GB', '∞']
              - key: 'Período de retenção de snapshots'
                values: ['1 mês', '6 meses', '12 meses', '24 meses']
              - key: 'Execuções de JavaScript (por mês)'
                values: ['∞', '∞', '∞', '∞']
              - key: 'Execuções de Python (por mês e por utilizador)'
                values: ['100 (fixo)', '250', '1.000', '∞']
              - key: 'Chamadas à API (por mês e por utilizador)'
                values: ['3.000 (fixo)', '10.000', '50.000', '∞']
              - type: section
                label: 'Funcionalidades'
              - key: '26 tipos de colunas'
                values: ['+', '+', '+', '+']
              - key: 'Filtrar, agrupar e ordenar'
                values: ['+', '+', '+', '+']
              - key: 'Visualizações'
                values: ['+', '+', '+', '+']
              - key: 'Visualizações privadas'
                values: ['-', '+', '+', '+']
              - key: 'Compartilhamento de visualizações'
                values: ['-', '+', '+', '+']
              - key: 'Formulários web'
                values: ['+', '+', '+', '+']
              - key: 'Conjuntos de dados compartilhados'
                values: ['+', '+', '+', '+']
              - key: 'Importação / Exportação (CSV, XLSX e DTABLE)'
                values: ['+', '+', '+', '+']
              - key: 'Notificações'
                values: ['+', '+', '+', '+']
              - key: 'Plugins'
                values: ['+', '+', '+', '+']
              - key: 'Suporte a Javascript e Python'
                values: ['+', '+', '+', '+']
              - key: 'App Builder'
                values: ['+', '+', '+', '+']
              - key: 'Permissões de compartilhamento individual (Base)'
                values: ['-', '+', '+', '+']
              - key: 'Permissões de tabela, visualização e coluna (Base)'
                values: ['-', '+', '+', '+']
              - key: 'Bloqueio de linhas'
                values: ['-', '+', '+', '+']
              - key: 'Permissões de página (App)'
                values: ['-', '-', '+', '+']
              - key: 'Personalização de formulários web (logo, imagem de cabeçalho)'
                values: ['-', '-', '+', '+']
              - key: 'Automatizações (por mês e usuário)'
                values: ['100 (fixo)', '500', '5.000', '∞']
              - key: 'Créditos de IA (por mês e usuário)'
                values: ['12,5 (fixo)', '50', '500', '∞']
              - key: 'Armazenamento de Big Data'
                values: ['-', '-', '+', '+']
              - type: section
                label: 'Suporte'
              - key: 'Central de ajuda'
                values: ['+', '+', '+', '+']
              - key: 'Fórum SeaTable'
                values: ['+', '+', '+', '+']
              - key: 'Suporte por e-mail'
                values: ['-', '-', '+', '+']
              - key: 'Serviços profissionais (pagos)'
                values: ['-', '-', '+', '+']
              - type: section
                label: 'Administração & Segurança'
              - key: 'Autenticação em dois fatores'
                values: ['+', '+', '+', '+']
              - key: 'Painel de administração Enterprise'
                values: ['-', '-', '-', '+']
              - key: 'Autenticação via AD/LDAP, SAML ou OAuth'
                values: ['-', '-', '+', '+']
              - type: section
                label: 'Faturamento'
              - key: 'Pagamento com cartão de crédito'
                values: ['+', '+', '+', '+']
              - key: 'Pagamento por transferência bancária (mín. 10 usuários, pagamento anual)'
                values: ['-', '-', '+', '+']

    # details on-premise
    - name: 'content-9'
      weight: 3
      classes:
          - bg-gray-100
          - curved
      xshow: '!showCloud'
      title: Vantagens de ter seu próprio servidor
      subtitle: Razões para on-premises
      items:
          - headline: Funcionalidades Enterprise
            text: Com seu próprio servidor, não há diferentes versões. Você sempre obtém o conjunto completo de funcionalidades do SeaTable Enterprise.
            icon: robot
          - headline: Suporte Enterprise
            text: O preço da licença do SeaTable Enterprise sempre inclui nosso Suporte Enterprise.
            icon: award
          - headline: Personalização
            text: Com seu sistema SeaTable Enterprise, você pode usar seu próprio URL, modelos personalizados, códigos de cores individuais, além de funções e permissões.
            icon: paint-roller
          - headline: Máxima Proteção de Dados
            text: O SeaTable é uma das poucas soluções em nuvem que você também pode obter como solução on-premises.<br><br>Você licencia um SeaTable Enterprise Server e pode instalar e operar o software do servidor onde quiser.
            icon: file-shield
          - headline: Autenticação
            text: O SeaTable suporta todos os métodos de autenticação comuns, como SAML, OAuth, Shibboleth, Active Directory e LDAP. Ele permite autenticação de dois fatores e Single Sign-On.
            icon: fingerprint
          - headline: Limites Personalizados
            text: No seu sistema, você decide quais limites de API devem ser aplicados ou se algum limite deve ser aplicado.
            icon: compass

    - name: 'customer-1'
      weight: 9
      title: 'Empresas e equipes de todos os tamanhos confiam no SeaTable em todo o mundo'
      subtitle: 'Você está em boa companhia'
      show_numbers: 'no'
      buttons: []

    - name: content-11
      weight: 10
      title: Descontos para organizações sem fins lucrativos
      subtitle: Acessível para todos
      items:
          - text: Temos prazer em apoiar pessoas em projetos extraordinários. Organizações sem fins lucrativos e instituições de ensino recebem 50% de desconto. Em casos excepcionais, associações locais podem obter até 75% de desconto nas assinaturas do SeaTable Plus e SeaTable Enterprise. Envie-nos [sua solicitação de desconto via gerenciamento de equipe]({{< relref "help/teamverwaltung/abonnement/rabatte" >}}).
      image: /images/image-341.png
      image_alt: 'Gráfico do SeaTable sobre descontos para organizações sem fins lucrativos, instituições de ensino e entidades públicas'

    - name: platform-selector
      weight: 18

    - name: faq
      weight: 19
      xshow: '!showCloud'
      title: Perguntas Frequentes
      items:
          - q: 'O que é um utilizador?'
            a: 'Um utilizador corresponde a uma conta de utilizador (ativa) numa instância do SeaTable Server. Uma conta de utilizador (ativa) permite a autenticação e o início de sessão no sistema.<br><br>O início de sessão e, portanto, uma conta de utilizador são necessários para as seguintes ações:<br>– Criação, edição e eliminação de bases, aplicações e formulários web<br>– Introdução, edição e eliminação de dados em bases e aplicações<br><br>Não é necessário iniciar sessão nem ter uma conta de utilizador para estas ações:<br>– Utilização de aplicações públicas<br>– Acesso a bases/vistas através de ligações externas<br>– Envio de formulários web públicos'
          - q: 'O que é um utilizador inativo?'
            a: 'Um utilizador inativo corresponde a uma conta de utilizador que foi definida como inativa e que não permite iniciar sessão no sistema. Os utilizadores inativos não contam para a licença e a licença também não limita o número de utilizadores inativos. O estado de atividade de um utilizador pode ser alterado a qualquer momento por um administrador do sistema.'
          - q: 'Que métodos de pagamento posso utilizar?'
            a: 'Pode pagar com cartão de crédito, Apple Pay e Google Pay. Uma licença para 50 utilizadores ou mais também pode ser paga por transferência bancária.'
          - q: 'Posso adquirir uma licença do SeaTable Server sem renovação automática?'
            a: 'Se pretender uma licença do SeaTable Server sem renovação automática, adquira uma licença com renovação automática e desative a renovação imediatamente após a compra no [SeaTable Server Subscription Management Portal](https://licenses.seatable.com/p/login/5kA4j61uU641eqY000).'
          - q: 'Como posso cancelar a renovação automática da licença do SeaTable Server?'
            a: 'Pode desativar a renovação automática a qualquer momento no [SeaTable Server Subscription Management Portal](https://licenses.seatable.com/p/login/5kA4j61uU641eqY000).'
          - q: 'Como posso alterar o endereço de faturação?'
            a: 'Pode alterar o endereço de faturação a qualquer momento no [SeaTable Server Subscription Management Portal](https://licenses.seatable.com/p/login/5kA4j61uU641eqY000).<br><br>Não é possível alterar uma fatura depois de emitida.'
          - q: 'Posso alterar o tamanho de uma licença do SeaTable Server em curso?'
            a: 'Uma licença do SeaTable Server para 50 utilizadores ou mais pode ser aumentada a qualquer momento. Contacte sales@seatable.com e indique a chave de licença e o número de utilizadores pretendido. O preço dos utilizadores adicionais é calculado proporcionalmente ao período restante.<br><br>Uma licença do SeaTable Server para 10 ou 25 utilizadores não pode ser aumentada durante a vigência. Se precisar de mais utilizadores, terá de adquirir uma nova licença.<br><br>Não é possível combinar várias licenças. Uma instância do SeaTable Server só pode estar associada a uma licença.'
          - q: 'Posso combinar várias licenças do SeaTable Server?'
            a: 'Não é possível combinar várias licenças do SeaTable Server. Numa instância do SeaTable Server está sempre ativada apenas uma licença.'
          - q: 'Como funciona a renovação automática?'
            a: 'Cerca de 30 dias antes de a sua licença do SeaTable Server expirar, recebe um e-mail sobre a renovação. O e-mail indica quando a renovação será efetuada e que método de pagamento será utilizado. Contém também uma ligação para o [SeaTable Server Subscription Management Portal](https://licenses.seatable.com/p/login/5kA4j61uU641eqY000), onde pode alterar o endereço de faturação e o método de pagamento. Após a renovação, recebe a fatura e os documentos da licença por e-mail. Para ativar a licença renovada, **carregue o ficheiro de licença na sua instância do SeaTable Server.**'
          - q: 'Posso indicar um número de encomenda ou um centro de custos ao comprar uma licença?'
            a: 'Se precisar de uma referência na fatura, contacte [a nossa equipa comercial]({{< relref "pages/contact" >}}). Indique no pedido: número de utilizadores, endereço de faturação, número de IVA, e-mail de contacto e, se aplicável, e-mail de faturação. Receberá uma proposta por e-mail. Ao confirmar a proposta, indique-nos a referência, que passará a constar da fatura.'
          - q: 'Organismos públicos ou organizações sem fins lucrativos recebem desconto?'
            a: 'Organismos públicos e organizações sem fins lucrativos recebem desconto nas licenças do SeaTable Server. Contacte [a nossa equipa comercial]({{< relref "pages/contact" >}}).<br><br>Nas licenças do SeaTable Server para 10 e 25 utilizadores não é concedido desconto.'
          - q: 'Para que períodos posso adquirir uma licença do SeaTable Server?'
            a: 'A duração mínima de uma licença de software do SeaTable Server é de 1 ano. Também pode adquirir licenças de 2 e 3 anos e poupar 5% ou 10%, respetivamente.<br><br>O valor da licença é faturado e pago no início do período de licença, para toda a duração.<br><br>Para licenças mais longas, contacte [a nossa equipa comercial]({{< relref "pages/contact" >}}) e indique a duração e o número de utilizadores pretendidos. Receberá uma proposta por e-mail.'
          - q: 'Como ativo a licença do SeaTable Server?'
            a: 'A licença não é ativada automaticamente: tem de ser o próprio a ativá-la! Inicie sessão na sua instância do SeaTable Server como utilizador com direitos de administrador e abra a administração do sistema clicando no seu avatar, no canto superior direito da página inicial. Na área de informações da administração do sistema pode carregar o ficheiro de licença. O período da licença é apresentado de imediato nessa área.<br><br>Se a interface web da sua instância do SeaTable Server já não estiver acessível, tem de guardar o ficheiro de licença no sistema de ficheiros do servidor. Mais informações no [SeaTable Admin Manual](https://admin.seatable.com).'
          - q: 'Que direitos me confere a licença de software do SeaTable Server?'
            a: 'Uma licença de software do SeaTable autoriza o licenciado a utilizar o SeaTable Server. Os direitos de utilização e outros direitos concedidos pela licença constam do [EULA do SeaTable Server Enterprise Edition]({{< relref "pages/legal/eula" >}}).'
          - q: 'Uma licença é transmissível?'
            a: 'O [EULA do SeaTable Server Enterprise Edition]({{< relref "pages/legal/eula" >}}) exclui a transmissão dos direitos de utilização. Não pode vender nem ceder uma licença.'
          - q: 'Posso adquirir uma licença do SeaTable Server através de um revendedor?'
            a: 'As licenças do SeaTable Server só podem ser adquiridas diretamente à SeaTable GmbH.'
          - q: 'Quais são os requisitos mínimos para utilizar o SeaTable Server?'
            a: 'Consulte o [SeaTable Admin Manual](https://admin.seatable.com) para todas as questões técnicas.'

    - name: faq
      weight: 20
      xshow: 'showCloud'
      title: Perguntas Frequentes
      items:
          - q: Posso usar o SeaTable Cloud gratuitamente?
            a: 'Com nossa assinatura Free, você pode usar o SeaTable Cloud permanentemente com até 25 usuários sem custo. Ao se registrar, você ativa essa assinatura.<br><br>Se os limites ou recursos da assinatura Free forem insuficientes, você pode atualizar a qualquer momento para os planos pagos Plus ou Enterprise com limites maiores e funcionalidades estendidas.'

          - q: Posso testar os recursos do Enterprise?
            a: Podemos atualizar sua assinatura Free ou Plus para Enterprise por tempo limitado sem custo. [Envie uma solicitação via gerenciamento de equipe](https://account.seatable.com/).

          - q: O que é um time e o que é um usuário?
            a: No SeaTable Cloud, você colabora em times. Cada membro tem uma conta de usuário (um time pode ter apenas um membro).<br><br>Ao se registrar, um time é criado onde você é o administrador. Você pode adicionar mais usuários e designar outros administradores.<br><br>Usuários são identificados por e-mail e só podem estar em um time.

          - q: Posso alterar o número de usuários no meu time?
            a: 'Você pode ajustar o número de usuários a qualquer momento.<br><br>Nos planos Free, Plus e Enterprise, faça isso no [gerenciamento de time](https://account.seatable.com/). Para SeaTable Dedicated, contate seu representante.<br><br>O plano Free limita a 25 usuários. Plus, Enterprise e Dedicated não têm limite.'

          - q: Posso combinar diferentes assinaturas no meu time?
            a: 'Não é possível combinar assinaturas em um mesmo time.<br><br>Mas você pode distribuir usuários em vários times com assinaturas diferentes.'

          - q: Posso combinar diferentes períodos de cobrança?
            a: 'Não é possível combinar períodos de cobrança. Um time é cobrado totalmente mensal ou anualmente.<br><br>O pagamento anual oferece cerca de 20% de desconto.'

          - q: Como cancelo uma assinatura Plus ou Enterprise?
            a: 'Cancele pelo [gerenciamento de time](https://account.seatable.com/). Você poderá usar os recursos até o fim do período.<br><br>Depois, voltará ao plano Free, que pode limitar seu acesso a somente leitura.'

          - q: 'O que acontece se eu atingir os limites da minha assinatura?'
            a: 'Te avisaremos. Você ainda poderá acessar suas bases mas não adicionar linhas ou arquivos.'

          - q: 'Quais métodos de pagamento são aceitos?'
            a: 'Cartões, Apple Pay e Google Pay. Clientes Enterprise com pagamento anual e 10+ usuários podem pagar por transferência.'

          - q: 'Como altero o endereço de cobrança?'
            a: 'Atualize a qualquer momento no [gerenciamento de time](https://account.seatable.com/).<br><br>Faturas emitidas não podem ser alteradas.'

          - q: 'Como excluo minha conta?'
            a: 'O administrador pode excluir usuários ou times inteiros pelo [gerenciamento](https://account.seatable.com). Se for o único usuário, você é o administrador.<br><br>Lamentamos sua saída. [Compartilhe seus motivos]({{< relref "pages/contact" >}}).<br><br>Os [Termos de Serviço]({{< relref "pages/legal/terms-of-service" >}}) detalham o tratamento de dados após exclusão.'
---
