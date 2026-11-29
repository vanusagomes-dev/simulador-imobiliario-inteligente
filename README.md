# 🏢 SIMULADOR IMOBILIÁRIO INTELIGENTE

### Aplicação Web para Cadastro de Clientes e Simulação de Financiamento Imobiliário

**Python | Flask | JavaScript | SQLite | HTML5 | CSS3**

Uma solução digital desenvolvida para integrar cadastro de clientes, processamento de informações financeiras, regras de financiamento habitacional e cálculos de simulação imobiliária.

---

## 📌 Sobre o projeto

Desenvolvi o **Simulador Imobiliário Inteligente** com o objetivo de automatizar processos de simulação de financiamento imobiliário, integrando conhecimentos de programação, lógica financeira, banco de dados e desenvolvimento web ao contexto do mercado imobiliário.

A aplicação reúne cadastro de clientes, validação de informações, processamento de dados, aplicação de regras de negócio e cálculos financeiros em um único sistema.

O funcionamento começa pelo preenchimento de um formulário com 13 informações cadastrais e imobiliárias. Ao clicar para realizar a simulação, os dados são enviados automaticamente à aplicação Flask e utilizados pelo motor de processamento financeiro.

Após o processamento, o sistema registra as informações do cliente e a respectiva simulação no banco de dados SQLite, mantendo o relacionamento entre os registros.

A aplicação considera parâmetros como renda familiar bruta, composição familiar, idade, valor do imóvel, tipo de imóvel, existência de imóvel residencial, linha de crédito, condição relacionada ao FGTS, sistema de amortização e localização.

Com esses dados, são calculadas estimativas de capacidade de financiamento, valor financiado, entrada, subsídio, prestação, prazo e comprometimento de renda.

O projeto também contempla geração automática de relatórios em Excel e PDF.

## 🎯 Objetivos do desenvolvimento

Com este projeto, busquei desenvolver uma solução digital capaz de integrar informações cadastrais, parâmetros imobiliários e regras financeiras em uma aplicação automatizada.

Entre os principais objetivos estão:

- Automatizar processos de simulação de financiamento imobiliário.
- Integrar o cadastro de clientes ao processamento das simulações.
- Organizar informações pessoais e financeiras.
- Implementar regras de negócio relacionadas ao financiamento habitacional.
- Calcular automaticamente a renda per capita.
- Analisar a capacidade estimada de financiamento.
- Aplicar diferentes sistemas de amortização.
- Processar taxas de financiamento e indexador TR.
- Utilizar banco de dados relacional para persistência das informações.
- Gerar relatórios financeiros em diferentes formatos.

---

## 🔄 Fluxo de funcionamento da aplicação

Estruturei o funcionamento do sistema para integrar o cadastro, o processamento financeiro e a apresentação dos resultados.

1. Preenchimento das informações do cliente e do imóvel.
2. Validação dos campos e das informações fornecidas.
3. Envio automático dos dados para a aplicação Flask.
4. Processamento pelo motor de simulação.
5. Aplicação das regras de negócio e dos cálculos financeiros.
6. Registro do cliente e da simulação no banco SQLite.
7. Geração dos relatórios em Excel e PDF.
8. Apresentação dos resultados estimados na interface.

### Integração entre cadastro e simulação

Após preencher o cadastro, basta acionar a simulação para que a aplicação utilize automaticamente as informações fornecidas.

Os dados são encaminhados ao processamento financeiro sem necessidade de redigitação, permitindo integrar as informações cadastrais às regras de negócio e aos cálculos.

Após o processamento bem-sucedido, os registros do cliente e da simulação são armazenados no banco de dados, vinculados pelo identificador do cliente.

---

## 📝 Cadastro do cliente — 13 informações

Desenvolvi o formulário principal com 13 grupos de informações necessários para identificar o cliente e compor os parâmetros da simulação.

| Nº | Informação | Finalidade |
|----|---|---|
| 01 | Nome completo | Identificação do cliente |
| 02 | Data de nascimento | Cálculo da idade e análise do prazo |
| 03 | CPF | Identificação cadastral e validação |
| 04 | E-mail | Informação de contato |
| 05 | Telefone / WhatsApp | Contato nacional ou internacional |
| 06 | Quantidade de pessoas | Composição familiar e cálculo per capita |
| 07 | Renda bruta familiar | Análise da capacidade financeira |
| 08 | Valor do imóvel | Base para os cálculos |
| 09 | Tipo de imóvel | Caracterização do imóvel |
| 10 | Possui imóvel residencial? | Informação utilizada nas regras de enquadramento |
| 11 | Linha de crédito | Seleção entre MCMV com FGTS, MCMV sem FGTS ou SBPE |
| 12 | Sistema de amortização | Seleção entre SAC e PRICE |
| 13 | Cidade | Identificação da localização do imóvel |

### Validações cadastrais

Implementei validações para informações importantes do cadastro, incluindo:

- Validação dos dígitos verificadores do CPF.
- Validação do formato do e-mail.
- Validação da data de nascimento.
- Validação do número telefônico.
- Verificação dos campos obrigatórios.
- Conversão e tratamento de valores monetários.
- Verificação da quantidade de pessoas e dos valores informados.

### 📱 Telefone nacional e internacional

O campo de telefone possui seleções de países, identificação por bandeiras e códigos telefônicos nacionais e internacionais.

Desenvolvi esse recurso considerando inicialmente o padrão telefônico brasileiro, seguido das opções internacionais disponíveis na aplicação.

**Organização das bandeiras e dos formatos:**

**1. Brasil — primeira opção**

A bandeira brasileira aparece em primeiro lugar e fica selecionada automaticamente quando a aplicação é carregada.

Para os números nacionais, o campo apresenta o formato brasileiro com DDD e número telefônico.

Exemplo: (11) 99999-9999.

**2. Países internacionais — opções seguintes**

Após a opção brasileira, o seletor disponibiliza os demais países internacionais, cada um identificado por sua respectiva bandeira e código telefônico.

Entre os países disponíveis estão Estados Unidos, Canadá, Portugal, Argentina, Uruguai, Paraguai, Chile, Colômbia, Peru, México, Reino Unido, Irlanda, França, Alemanha, Espanha, Itália, Suíça, Áustria, Bélgica, Países Baixos, Austrália, Nova Zelândia, Japão, China, Coreia do Sul, Índia, Emirados Árabes Unidos, Israel e África do Sul.

**3. Atualização automática da identificação**

Ao selecionar outro país, a bandeira correspondente é atualizada automaticamente e o campo recebe o formato de preenchimento adequado à região selecionada.

**4. Validação e normalização telefônica**

Utilizei a biblioteca `libphonenumber-js` para validar os números de acordo com o país selecionado.

O número completo é normalizado para o padrão internacional E.164, preservando o código de chamada do país no campo oculto `telefone_e164`.

A aplicação também envia as informações do país selecionado e do respectivo código telefônico para o processamento.

Esse recurso permite trabalhar com números brasileiros e internacionais em um mesmo formulário, mantendo a identificação correta do país e o tratamento do telefone.

---

## 🧮 Processamento de renda e composição familiar

Implementei o cálculo automático da renda per capita a partir da renda familiar bruta e da quantidade de pessoas informada no cadastro.

**Fórmula utilizada:**

Renda per capita = Renda familiar bruta ÷ Quantidade de pessoas

O resultado é utilizado na composição das informações financeiras apresentadas pela aplicação.

A idade também é calculada automaticamente com base na data de nascimento informada.

O motor de regras realiza a classificação de renda e considera os critérios implementados para o enquadramento do cliente.

---

## 🏦 Modalidades de financiamento

O formulário disponibiliza três opções de linha de crédito:

### 1. Minha Casa, Minha Vida — FGTS

Implementação das regras de simulação da modalidade MCMV com FGTS, considerando os parâmetros de renda, cotização e taxas configurados no motor financeiro.

### 2. Minha Casa, Minha Vida — sem FGTS

Simulação considerando a modalidade MCMV sem FGTS, com aplicação dos critérios correspondentes à condição selecionada.

### 3. SBPE — Sistema Brasileiro de Poupança e Empréstimo

Simulação utilizando os parâmetros financeiros específicos dessa modalidade, incluindo a taxa de financiamento configurada no sistema.

### Condição relacionada ao FGTS

Na versão 1.0, o cadastro contempla a seleção entre MCMV com FGTS e MCMV sem FGTS. Essa informação é utilizada para identificar a condição do cliente em relação ao FGTS e considerar os critérios de cotização nas regras de financiamento implementadas.

Nesta versão, não solicito o saldo disponível na conta do FGTS nem o valor que o cliente pretende utilizar. O simulador bancário considera somente a condição informada pelo cliente, sem incorporar o saldo do fundo aos cálculos financeiros da simulação.

A coleta do valor disponível de FGTS e sua integração aos cálculos financeiros serão implementadas no próximo projeto, **Fluxo com a Construtora**. Nesse módulo, o valor do FGTS será considerado em conjunto com o financiamento e as demais condições comerciais do imóvel, permitindo compor o planejamento financeiro da aquisição e a distribuição dos pagamentos diretamente com a construtora durante o período de construção da obra.

Essa funcionalidade fará parte do fluxo financeiro com a construtora e não da simulação bancária desta versão.

---

## ⚙️ Regras de negócio e cálculos financeiros

Desenvolvi um motor de simulação responsável por centralizar as regras de negócio e os cálculos financeiros utilizados na composição dos resultados.

Entre os critérios implementados estão:

- Classificação da renda familiar.
- Cálculo da renda per capita.
- Cálculo da idade do cliente.
- Determinação do prazo conforme a idade.
- Limites de prazo do financiamento.
- Identificação da linha de crédito.
- Identificação da condição de cotista conforme a modalidade MCMV selecionada.
- Determinação da taxa de financiamento.
- Cálculo da capacidade financeira.
- Limite de comprometimento de renda.
- Determinação da quota máxima de financiamento.
- Estimativa de subsídio.
- Cálculo do valor estimado de financiamento.
- Cálculo da entrada estimada.
- Cálculo das prestações.

O motor utiliza parâmetros específicos para as modalidades de financiamento e considera a distinção entre taxa nominal e taxa efetiva.

### Taxa de financiamento e indexador TR

Implementei o tratamento da taxa de financiamento e do indexador da operação de maneira separada.

A aplicação considera:

- Taxa de juros nominal anual.
- Taxa de juros efetiva anual.
- Conversão da taxa anual para taxa mensal equivalente.
- Parâmetros de juros específicos para MCMV e SBPE.
- Indexador TR — Taxa Referencial.

A TR está configurada como indexador padrão do motor de simulação e é apresentada separadamente da taxa de financiamento no resultado.

Dessa forma, a apresentação permite identificar a taxa de juros da modalidade selecionada e o indexador TR associado à simulação.

---

## 📉 Sistemas de amortização

Implementei dois sistemas de amortização, permitindo selecionar a metodologia utilizada nos cálculos financeiros.

### SAC — Sistema de Amortização Constante

No SAC, a amortização do saldo devedor é constante, enquanto as prestações apresentam redução progressiva ao longo do financiamento, conforme as condições aplicadas.

### PRICE — Sistema Francês de Amortização

No sistema PRICE, as prestações são calculadas pelo modelo de parcelas uniformes, considerando a taxa mensal e o prazo da simulação.

O motor possui funções específicas para calcular o valor financiável e as prestações estimadas em cada sistema.

---

## 💰 Resultados apresentados pela simulação

Após o processamento das informações, a aplicação apresenta resultados cadastrais, financeiros e de enquadramento.

### Informações do cliente

- Nome.
- CPF.
- Data de nascimento.
- Idade calculada.
- Renda familiar bruta.
- Renda per capita.
- Quantidade de pessoas.
- Faixa de renda.
- Informação sobre possuir imóvel residencial.

### Informações do financiamento

- Linha de crédito selecionada.
- Modalidade de financiamento.
- Valor do imóvel.
- Valor estimado do financiamento.
- Percentual estimado de financiamento.
- Taxa de financiamento anual.
- Indexador TR.
- Sistema de amortização SAC ou PRICE.
- Prazo estimado em meses e anos.
- Parcela estimada.
- Subsídio estimado.
- Entrada estimada.
- Percentual de comprometimento da renda.

A aplicação também apresenta indicadores relacionados à capacidade de pagamento e ao enquadramento financeiro, conforme os critérios implementados.

**Importante:** o valor de entrada não é solicitado no cadastro nem exibido na interface de resultados do Simulador Imobiliário Inteligente. Embora o motor financeiro realize esse cálculo internamente como referência da simulação de financiamento, esse valor não corresponde necessariamente à entrada comercial efetivamente negociada com a construtora. A definição da entrada real e seu planejamento financeiro, incluindo: Ato, Parcelas Mensais e Anuais pagas diretamente à construtora durante o período da obra, serão desenvolvidos no próximo projeto, **Fluxo com a Construtora**. Esse módulo será independente da simulação bancária e terá como finalidade demonstrar as condições comerciais negociadas e a distribuição dos pagamentos diretamente com a construtora ao longo da construção do imóvel.

---

## 🗄️ Banco de dados SQLite

Utilizei SQLite como banco de dados relacional para armazenar e organizar as informações processadas pela aplicação.

O módulo `banco.py` concentra as operações de conexão, criação das tabelas, inclusão dos registros e consulta das informações.

### Tabela `clientes`

Armazena informações cadastrais dos clientes, incluindo identificação, CPF, data de nascimento, renda, renda per capita, quantidade de pessoas, telefone, e-mail e localização.

### Tabela `simulacoes`

Armazena os registros das simulações, incluindo identificador do cliente, data da simulação, renda, composição familiar, valor do imóvel, entrada estimada, prazo, modalidade, valor financiado, prestação, taxa de juros e subsídio estimado.

As tabelas possuem relacionamento por meio do identificador do cliente (`cliente_id`).

Essa estrutura permite manter os dados cadastrais associados aos respectivos registros de simulação.

---

## 📄 Geração de relatórios

Implementei módulos específicos para geração de documentos a partir dos resultados processados.

### Relatórios em Excel

Utilizei a biblioteca `openpyxl` para criar planilhas com informações cadastrais, enquadramento e dados financeiros da simulação.

### Relatórios em PDF

Utilizei a biblioteca `ReportLab` para gerar documentos em formato A4, com organização das informações do cliente e dos resultados financeiros.

### Impressão da simulação

A interface também disponibiliza a funcionalidade **Imprimir / Salvar PDF**, utilizando o recurso de impressão do próprio navegador.

---

## 🛠️ Tecnologias e ferramentas utilizadas

| Tecnologia | Aplicação no projeto |
|---|---|
| Python | Linguagem principal e implementação das regras de negócio |
| Flask | Desenvolvimento da aplicação web e API |
| SQLite | Persistência e gerenciamento de dados |
| HTML5 | Estruturação do formulário e da interface |
| CSS3 | Estilização e apresentação visual |
| JavaScript | Validações, comunicação com a API e apresentação dos resultados |
| libphonenumber-js | Validação e normalização dos números telefônicos |
| openpyxl | Geração de planilhas Excel |
| ReportLab | Geração de relatórios PDF |
| Git | Controle de versão |
| GitHub | Hospedagem e documentação do projeto |
| Visual Studio Code | Ambiente de desenvolvimento |

---

## 🏗️ Estrutura do projeto

Organizei a aplicação em módulos, separando a interface web, o processamento financeiro, as regras de negócio, a persistência de dados e a geração de relatórios.

    simulador-imobiliario-inteligente/
    │
    ├── data/
    │   └── simulador.db
    │
    ├── reports/
    │   ├── Excel/
    │   └── PDF/
    │
    ├── src/
    │   ├── static/
    │   │   ├── flags/
    │   │   │   └── arquivos SVG das bandeiras
    │   │   ├── script.js
    │   │   └── style.css
    │   │
    │   ├── templates/
    │   │   └── index.html
    │   │
    │   ├── __init__.py
    │   ├── app.py
    │   ├── banco.py
    │   ├── gera_excel.py
    │   ├── gera_pdf.py
    │   ├── main.py
    │   ├── regras.py
    │   └── simulacao.py
    │
    ├── .gitignore    
    ├── LICENSE 
    ├── requirements.txt
    └── README.md

### Organização dos módulos Python

**`app.py`**

Implementa a aplicação Flask, disponibiliza as rotas, recebe os dados enviados pelo frontend, executa o processamento e integra os módulos de persistência e geração de relatórios.

**`banco.py`**

Responsável pela conexão SQLite, criação das tabelas, inclusão dos registros dos clientes e armazenamento das simulações.

**`regras.py`**

Centraliza as regras de enquadramento, cálculo de idade, prazo máximo, classificação de renda, linha de crédito e identificação da condição de cotista.

**`simulacao.py`**

Contém o motor central de simulação, incluindo cálculos financeiros, determinação de taxas, sistemas SAC e PRICE, capacidade de financiamento, subsídios e resultados estimados.

**`gera_excel.py`**

Implementa a geração automática das planilhas Excel.

**`gera_pdf.py`**

Implementa a geração automática dos relatórios PDF.

**`main.py`**

Contém um fluxo alternativo de execução pelo terminal, com coleta de informações, validações, processamento da simulação e geração de relatórios.

### Organização do frontend

**`index.html`**

Estrutura o formulário de cadastro, os campos de simulação, a apresentação dos resultados e as funcionalidades de impressão.

**`style.css`**

Contém os estilos visuais da aplicação, organização dos componentes e recursos de apresentação.

**`script.js`**

Implementa as validações do formulário, tratamento dos dados, comunicação com a API Flask e construção dinâmica dos resultados.

**`flags/**`

Armazena os arquivos SVG utilizados na identificação visual dos países no campo telefônico, incluindo a bandeira brasileira e as bandeiras internacionais disponíveis.

---

## 🔐 Segurança, privacidade e proteção de dados

Durante o desenvolvimento, adotei cuidados específicos com a proteção das informações cadastrais e financeiras armazenadas localmente.

O banco de dados SQLite pode conter informações pessoais dos clientes, como:

- Nome completo.
- CPF.
- Data de nascimento.
- E-mail.
- Telefone.
- Renda familiar.
- Composição familiar.
- Informações relacionadas às simulações.

Por conter dados pessoais e financeiros, **o banco de dados local não é publicado no GitHub**.

Mantenho o arquivo SQLite excluído do versionamento por meio do `.gitignore`, evitando a exposição indevida das informações armazenadas durante a utilização da aplicação.

Também tenho o cuidado de não disponibilizar publicamente relatórios ou arquivos locais que possam conter informações particulares dos clientes.

Essas medidas refletem os cuidados de privacidade e proteção de informações adotados no desenvolvimento do projeto, em alinhamento aos princípios da Lei Geral de Proteção de Dados Pessoais (LGPD).

---

## 🚀 Instalação e execução

### Pré-requisitos

- Python 3 instalado.
- Git instalado.
- Visual Studio Code (recomendado).

### 1. Clonar o repositório

    git clone: https://github.com/vanusagomes-dev/simulador-imobiliario-inteligente.git

### 2. Acessar a pasta do projeto

    cd simulador-imobiliario-inteligente

### 3. Criar o ambiente virtual

    python -m venv .venv

### 4. Ativar o ambiente virtual

Windows PowerShell:

    .venv\Scripts\Activate.ps1

### 5. Instalar as dependências

    pip install -r requirements.txt

### 6. Inicializar as tabelas do banco de dados

Como o banco de dados local não é publicado no GitHub, a estrutura das tabelas pode ser criada novamente utilizando o módulo de persistência:

    python -c "from src.banco import criar_tabelas; criar_tabelas()"

### 7. Executar a aplicação web

    python src/app.py

### 8. Acessar a aplicação

Após a inicialização do servidor Flask, acessar o endereço local:

    http://127.0.0.1:5000

A validação telefônica utiliza a biblioteca `libphonenumber-js`, carregada pelo navegador. Por esse motivo, é necessário acesso à internet para disponibilizar esse recurso.

---

## ⚠️ Observação sobre os resultados

O Simulador Imobiliário Inteligente é uma aplicação independente de apoio à realização de simulações financeiras e imobiliárias.

Os resultados apresentados representam estimativas produzidas com base nos parâmetros e nas regras de negócio implementados no sistema.

A aplicação não pertence à Caixa Econômica Federal, não é uma plataforma bancária oficial e não realiza aprovação de crédito.

Os valores, taxas, subsídios, enquadramentos, prazos e condições definitivas dependem das regras vigentes e da análise realizada pela instituição financeira responsável.

---

## 📈 Desenvolvimento e evolução

**Projeto: Simulador Imobiliário Inteligente — Versão 1.0**

Nesta primeira versão, desenvolvi o fluxo de cadastro de clientes, validações, processamento de dados, regras de financiamento, cálculos financeiros, integração com banco de dados SQLite e geração de relatórios.

O projeto representa a aplicação prática de conhecimentos de programação, lógica financeira, banco de dados, desenvolvimento web e automação de processos.

A estrutura modular permite dar continuidade à evolução do projeto, preservando a organização e a separação das funcionalidades.

---

## 👩‍💻 Desenvolvedora

**Vanusa Pereira Gomes**

Sou formada em Administração e atuo no mercado imobiliário, com experiência em vendas, relacionamento com clientes, negociação e processos comerciais.

Estou ampliando minha trajetória profissional na área de Tecnologia da Informação, integrando minha experiência em negócios ao desenvolvimento de soluções digitais.

Concluí minha formação em Microsoft Azure e continuo meus estudos em Gestão de Estrutura de TI e Python pela FIAP e Ciência da Computação, com conteúdos baseados no CS50 de Harvard, por meio da Fundação Estudar.

Tenho desenvolvido projetos práticos e aprimorado meus conhecimentos em:

- Python.
- SQL e bancos de dados.
- HTML, CSS e JavaScript.
- Desenvolvimento de aplicações web.
- Análise e organização de dados.
- Automação de processos.
- Git e GitHub.

Meu objetivo é unir conhecimentos de Administração, mercado imobiliário e tecnologia para desenvolver soluções digitais que contribuam para a organização de informações, otimização de processos e eficiência nos negócios.

**GitHub:** @vanusagomes-dev

---

*Projeto desenvolvido por Vanusa Pereira Gomes, integrando Administração, mercado imobiliário, programação e tecnologia na construção de soluções digitais.*

📄 **Licença:** [MIT](LICENSE).

O arquivo LICENSE está disponível neste repositório no GitHub.

Copyright (c) 2026 Vanusa Pereira Gomes.

