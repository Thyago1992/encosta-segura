# 🏔️ Encosta Segura · Defesa Civil do Recife

![Status](https://img.shields.io/badge/status-E1%20a%20E5%20entregues%20%C2%B7%20E6%20em%20montagem-yellow)
![Base](https://img.shields.io/badge/base-3%20anos-blue)
![SQL](https://img.shields.io/badge/SQL-DuckDB-FFF000?logo=duckdb&logoColor=black)
![Python](https://img.shields.io/badge/Python-pandas-3776AB?logo=python&logoColor=white)
![Excel](https://img.shields.io/badge/Excel-explora%C3%A7%C3%A3o-217346?logo=microsoftexcel&logoColor=white)
![Power BI](https://img.shields.io/badge/Power%20BI-painel-F2C811?logo=powerbi&logoColor=black)
![Dados](https://img.shields.io/badge/dados-ODbL-lightgrey)

## 🎯 Sobre o Projeto

Análise dos registros de atendimento da Defesa Civil do Recife entre 2022 e 2024: **253.762 registros** de monitoramento, vistoria, colocação de lonas e outras ações em áreas de risco.

A demanda se concentra em poucos lugares e meses, mas a base bruta não mostra se as ações acompanham essa concentração. Este projeto organiza os registros para responder a isso e permite:

- ✅ Ver em quais meses a demanda cresce e se o padrão se repete todo ano
- ✅ Ranquear os bairros que concentram os registros e os graus de risco mais altos
- ✅ Comparar a colocação de lonas com o volume de risco de cada bairro
- ✅ Acompanhar o que mudou entre 2022 e 2024 no tipo de atendimento
- ✅ Auditar a qualidade dos dados de origem, com log de cada tratamento

> Projeto independente de análise de dados, sem vínculo com a Prefeitura do Recife.

## ❓ Pergunta, Grão e Hipóteses

**Pergunta principal:** quais bairros e épocas concentram a demanda de risco, e as ações, como a colocação de lonas, acompanham essa demanda?

**Perguntas secundárias:**

- ✅ Em quais meses o volume cresce, e o padrão se repete nos três anos?
- ✅ Quais bairros concentram os registros e os graus R3 e R4?
- ✅ Os bairros com mais registros R3 e R4 também recebem mais lonas?
- ✅ O que mudou entre 2022 e 2024 no volume e no tipo de atendimento?

**Grão:** a base tem uma linha por **registro de atendimento**. A análise usa uma linha por **mês × bairro**. Um mesmo imóvel pode ter vários registros, então as contagens medem atendimentos, não imóveis nem pessoas.

### Hipóteses

| #  | Hipótese                                                              |
|----|-----------------------------------------------------------------------|
| H1 | De março a maio há mais registros por mês que no resto do ano         |
| H2 | Dez bairros reúnem mais da metade dos registros                       |
| H3 | Bairros com mais registros R3 e R4 têm mais registros de lonas        |
| H4 | Os registros de deslizamento caíram de 2022 a 2024                    |
| H5 | A falta do grau de risco varia conforme o tipo de solicitação         |

> Todas medem **associação, não causa**.

## 📊 Principais Resultados

- **Época:** de março a maio há de 1,7 a 2,6 vezes mais registros por mês que no resto do ano.
- **Lugar:** dez bairros reúnem 68,6% dos registros. Cohab, Nova Descoberta e Dois Unidos somam 39,3%.
- **Lonas e risco:** os volumes andam juntos (correlação de 0,88). Cinco bairros têm menos lonas por vistoria de alto risco que a média nos três anos: Bomba do Hemetério, Alto Santa Terezinha, Água Fria, Linha do Tiro e Dois Unidos.

![Registros por mês, 2022 a 2024](E5/resultados/figs/01_registros_mes.png)

São associações entre registros e não provam causa nem falta de atendimento. Detalhes no [relatório da E5](E5/E5_relatorio_analitico.md).

## 📦 Entregas

| #  | Entrega                          | Ferramenta     | Pasta        | Status                              |
|----|----------------------------------|----------------|--------------|-------------------------------------|
| E1 | Compreensão do negócio           | Markdown       | [`E1/`](E1/) | ✅ Primeira versão                  |
| E2 | Exploração e qualidade dos dados | Excel / Python | [`E2/`](E2/) | ✅ Primeira versão                  |
| E3 | Integração e consultas           | SQL (DuckDB)   | [`E3/`](E3/) | ✅ Primeira versão                  |
| E4 | Preparação das bases             | Python/Jupyter | [`E4/`](E4/) | ✅ Primeira versão                  |
| E5 | Análise exploratória (EDA)       | Python         | [`E5/`](E5/) | ✅ Primeira versão                  |
| E6 | Painel                           | Power BI       | [`E6/`](E6/) | 🟡 Kit pronto, `.pbix` em montagem  |

## 🛠 Tecnologias Utilizadas

### Análise e Dados

- ✅ DuckDB: junção dos três anos (E3) e camada Gold (E6)
- ✅ Python 3 com pandas
- ✅ SciPy (correlações de Spearman da E5)
- ✅ Jupyter Notebook
- ✅ Matplotlib
- ✅ Microsoft Excel (mapa de colunas e problemas de qualidade, E2)
- ✅ Power BI (E6)

### Metodologia

- ✅ CRISP-DM nas etapas E1 a E6
- ✅ Bronze (CSVs originais) → base tratada (E4) → modelo estrela Gold (E6)

## 🏗 Estrutura do Repositório

```
encosta-segura/
├── README.md
├── dados/
│   ├── brutos/                   # Onde colocar os 3 CSVs originais (não versionados)
│   └── tratados/                 # base_tratada.csv (253.762 linhas) e base_analitica.csv (4.572 linhas)
│
├── E1/                           # Compreensão do negócio
│   └── E1_compreensao_negocio.md
├── E2/                           # Exploração e qualidade
│   ├── E2_exploracao.xlsx
│   └── gera_e2.py
├── E3/                           # SQL + resultados agregados em CSV
│   ├── E3_consultas.sql
│   ├── executa_e3.py
│   ├── depara_grafias.csv
│   └── resultados_csv/
├── E4/                           # Preparação das bases
│   ├── E4_preparacao.ipynb
│   ├── dicionario_dados.csv · .md
│   └── log_tratamento.csv
├── E5/                           # Análise exploratória (EDA)
│   ├── E5_eda.ipynb
│   ├── E5_relatorio_analitico.md · .docx
│   └── resultados/               # Tabelas em CSV e figs/ (8 gráficos)
└── E6/                           # Painel Power BI
    ├── E6_gold.sql               # Camada Gold: 4 dimensões e 1 fato
    ├── dados_gold/               # As 5 tabelas Gold em CSV
    ├── E6_modelo.tmdl            # 33 medidas DAX e 4 relacionamentos
    ├── E6_medidas_dax.md         # As medidas documentadas
    ├── E6_modelo_paginas.pdf     # Modelo visual das 4 páginas
    ├── imagens/
    └── tema_encosta_segura.json
```

## 🗄 Os Dados

| Arquivo | Registros | Linhas repetidas | Grau de risco vazio | Ocorrência vazia |
|---|---:|---:|---:|---:|
| atendimentos-2022.csv | 90.425 | 5.735 | 52,0% | 93,9% |
| atendimentos-2023.csv | 83.164 | 5.897 | 50,9% | 95,3% |
| atendimentos-2024.csv | 80.173 | 5.931 | 60,9% | 97,1% |
| **Total** | **253.762** | | | |

Contagens feitas antes da limpeza. As de 2022 consideram as colunas já realinhadas.

### Fonte

[Registro de Atendimentos da Defesa Civil](https://dados.recife.pe.gov.br/en/dataset/registro-de-atendimentos-da-defesa-civil), Portal de Dados Abertos da Prefeitura do Recife, publicado pela Secretaria Executiva de Defesa Civil sob a licença Open Data Commons Open Database License (ODbL).

| Ano | ID do recurso usado |
|---|---|
| 2022 | `71967fab-750b-44a9-8a86-405a99eb576c` |
| 2023 | `0f276561-43c2-4233-a539-cbfdd1b38d16` |
| 2024 | `bbd37e34-44f7-4c21-a906-e4a2f560a359` |

O portal lista três recursos para cada um desses anos, sem explicar a diferença entre eles.

### Pontos de atenção

- **2022 desalinhado:** falta o valor de `Regional`, e o endereço ocupa duas colunas. Os campos de `Ano` a `Solicitacao` ficam uma posição à esquerda do cabeçalho.
- **2022 sem acentos:** as letras acentuadas foram perdidas (`Imveis`, `Maro`).
- **Datas fora do ano do arquivo:** 38 em 2022 e 6 em 2024, mais 1 data inválida em 2024.
- **Linhas repetidas:** mantidas. O número da casa está mascarado, então podem ser casas vizinhas atendidas no mesmo dia.
- **Sem dicionário de dados:** o portal não explica os campos. O significado é interpretado pelo conteúdo.
- **Sem chuva nem população:** a base não permite taxas por habitante nem relação com a chuva medida.

### Camadas

| Camada | Onde | Conteúdo |
|---|---|---|
| Bruta | `dados/brutos/` | Os 3 CSVs originais, como vieram do portal (não versionados) |
| Tratada | `dados/tratados/` | `base_tratada.csv` e `base_analitica.csv`, sem endereço |
| Gold | `E6/dados_gold/` | `dim_tempo`, `dim_bairro`, `dim_servico`, `dim_grau` e `fato_atendimentos` (12.758 linhas) |

## 🚀 Como Executar

### Pré-requisitos

- **Python 3** e `pip` (E2, E3, E4 e E5)
- **DuckDB** 1.1 ou superior (E3 e E6)
- **Power BI Desktop**, no Windows (E6)

### 1. Clone o repositório

```bash
git clone https://github.com/Thyago1992/encosta-segura.git
cd encosta-segura
```

### 2. Coloque os dados brutos

Baixe os três CSVs no link da seção **Fonte** e salve em `dados/brutos/` como `atendimentos-2022.csv`, `atendimentos-2023.csv` e `atendimentos-2024.csv` (separador `;`, UTF-8).

> Os CSVs originais não são versionados porque a coluna `Endereco` traz o nome da rua.

### 3. Refaça a E2 (opcional)

```bash
pip install pandas openpyxl
python E2/gera_e2.py
```

### 4. Rode o SQL da E3

Na raiz do repositório:

```bash
pip install duckdb
python E3/executa_e3.py
```

- 📁 Os resultados agregados vão para `E3/resultados_csv/`
- ✅ O script confere os totais com a E2

### 5. Rode o notebook da E4

```bash
pip install pandas jupyter
jupyter nbconvert --to notebook --execute --inplace E4/E4_preparacao.ipynb
```

- 📁 As bases tratadas vão para `dados/tratados/`
- 📁 O dicionário (CSV e Markdown) e o log de tratamento ficam em `E4/`
- ✅ O notebook confere os totais com a E3
- ✅ O SHA-256 dos CSVs brutos é conferido no início e no fim: os originais não são alterados

### 6. Rode a EDA da E5

```bash
pip install pandas scipy matplotlib jupyter
jupyter nbconvert --to notebook --execute --inplace E5/E5_eda.ipynb
```

- 📓 Lê só `dados/tratados/`
- 📁 Grava tabelas em CSV e gráficos em `E5/resultados/`

### 7. Gere a camada Gold e abra o painel da E6

Na raiz do repositório, com o programa `duckdb` instalado:

```bash
duckdb < E6/E6_gold.sql
```

Sem o programa, só com o `pip install duckdb` do passo 4, dá para gerar as tabelas pelo Python:

```bash
python -c "import duckdb; duckdb.sql(open('E6/E6_gold.sql', encoding='utf-8').read())"
```

- 📁 As 5 tabelas saem em `E6/dados_gold/`
- ✅ Com o programa `duckdb`, as 12 conferências precisam aparecer como `ok`. Pelo Python as tabelas são geradas, mas as conferências não aparecem
- 📊 Para montar o painel, siga as seções 3 a 5 do [README da E6](E6/README.md)

### 💡 Abrindo os CSVs no Excel

Use **Dados > Obter Dados > De Texto/CSV** para manter os acentos (UTF-8). As bases tratadas usam vírgula como separador e ponto como decimal.

## 🔍 Resultados da E3

O SQL junta os três anos em uma tabela e grava 13 resultados agregados, sem endereço, em [`E3/resultados_csv/`](E3/resultados_csv/).

| CSV | Pergunta que responde |
|---|---|
| `E3_vw_mes_bairro` | **Visão principal:** uma linha por ano, mês e bairro, com registros, grau, alto risco, lonas e deslizamentos |
| `E3_q_ano` | Totais por ano: registros, com grau, alto risco e lonas |
| `E3_q_mes` | Registros por mês em cada ano |
| `E3_q_sazonalidade` | Março a maio contra os outros meses, por ano (H1) |
| `E3_q_bairro` | Ranking de bairros, com participação e percentual acumulado (H2) |
| `E3_q_regional` | Registros, alto risco e lonas por regional, só em 2023 e 2024 |
| `E3_q_correlacao_lonas_risco` | Correlação entre alto risco e lonas por bairro, em volume e em proporção (H3) |
| `E3_q_lonas_risco_bairro` | Primeira medida de lonas por alto risco, nos 28 bairros (corrigida na E5) |
| `E3_q_lonas_mes` | Lonas por mês e a fatia que representam dos registros |
| `E3_q_deslizamentos` | Deslizamentos por ano e preenchimento da ocorrência (H4) |
| `E3_q_grau_solicitacao` | Percentual sem grau de risco por tipo de solicitação (H5) |
| `E3_q_tipo_ano` | Registros por tipo de ação e ano, com a diferença de 2024 para 2022 |
| `E3_q_conferencia` | Números de controle que a E2 e a E3 precisam repetir |

> A lista de respostas às hipóteses está no [README da E3](E3/README.md).

## 🔎 Resultados da E5

| #  | Achado | Evidência |
|----|--------|-----------|
| 1  | A demanda sobe de março a maio | Razões de 2,61 (2022), 1,71 (2023) e 1,93 (2024). O perfil dos meses é parecido entre os anos (correlação de 0,85 a 0,97) |
| 2  | Poucos bairros concentram tudo | Dez bairros reúnem 68,6% dos registros |
| 3  | Lonas acompanham o risco em volume | Correlação de 0,88 em volume e 0,35 em proporção (intervalo de −0,05 a 0,65) |
| 4  | A razão de lonas por alto risco engana | 78,1% dos registros R3 e R4 vêm de monitoramento, e a razão cai nos bairros mais monitorados (correlação de −0,85) |
| 5  | Cinco bairros abaixo da média de lonas por vistoria | Média de 2,66 nos 21 bairros comparáveis. Bomba do Hemetério, 0,83 · Alto Santa Terezinha, 0,98 · Água Fria, 1,16 · Linha do Tiro, 1,54 · Dois Unidos, 1,70 |
| 6  | Deslizamentos: 2022 foi um evento concentrado | 1.348 (2022), 159 (2023) e 44 (2024). 727 dos de 2022 caem entre 25 de maio e 4 de junho |
| 7  | O tipo de atendimento mudou | Atendimento social +38%, vistorias −36% e monitoramento −14%, de 2022 a 2024 |

![Lonas por alto risco, duas medidas](E5/resultados/figs/05_duas_medidas.png)

### 🧪 Hipóteses na E5

| #  | Resultado | Leitura |
|----|-----------|---------|
| H1 | ✅ Sustentada | Razões de 2,61, 1,71 e 1,93 |
| H2 | ✅ Sustentada | 68,6% dos registros nos dez maiores bairros |
| H3 | 🟡 Em parte | Sustentada em volume (0,88), incerta em proporção (0,35) |
| H4 | 🟡 Inconclusiva | 2022 teve um evento concentrado, e o campo de ocorrência ficou menos preenchido (6,1% para 2,9%) |
| H5 | ✅ Sustentada | A falta do grau vai de 21,4% em monitoramento a 99,9% em lonas |

As hipóteses e as tabelas de apoio também estão em CSV, em [`E5/resultados/`](E5/resultados/).

> ⚠️ **Limites:** o grau de risco falta em 54,4% dos registros. O número da casa é mascarado, então não dá para separar imóveis. A base não traz chuva, população nem obras de contenção. Tudo é **associação, não causa**.

### Correção da E3 para a E5

A E3 dividiu as lonas pelos registros R3 e R4 de cada bairro. A E5 mostrou que essa razão é distorcida pelo monitoramento e não serve para comparar bairros. A medida válida é **lonas por vistoria de alto risco**, e é ela que o painel usa.

## 📊 Painel E6

O painel tem 4 páginas: **Visão geral**, **Bairros**, **Risco e lonas** e **Serviços**. O modelo é uma estrela com 4 dimensões (tempo, bairro, serviço e grau de risco) e 1 fato de 12.758 linhas, com 33 medidas DAX.

| Arquivo | O que é |
|---|---|
| [`E6_gold.sql`](E6/E6_gold.sql) | Gera as tabelas Gold e confere os totais |
| [`E6_modelo.tmdl`](E6/E6_modelo.tmdl) | 33 medidas e 4 relacionamentos |
| [`E6_medidas_dax.md`](E6/E6_medidas_dax.md) | As medidas explicadas |
| [`E6_modelo_paginas.pdf`](E6/E6_modelo_paginas.pdf) | Modelo visual das 4 páginas |

> As medidas foram conferidas em Python, mas ainda não foram executadas no Power BI. Use a seção 7 do [README da E6](E6/README.md) para conferir.

## ✔ Regras de Negócio

| Tema | Regra |
|---|---|
| Registro | uma linha da base. Mede atendimento, não imóvel nem pessoa |
| Alto risco | grau R3 ou R4, lido como os dois maiores graus (o portal não define) |
| Época de pico | março a maio, comparada à média dos outros meses |
| Lonas por vistoria | registros de lonas ÷ vistorias R3 e R4, por bairro |
| Bairro comparável | pelo menos 100 registros e 100 vistorias de alto risco (21 bairros) |
| Bairro vazio | "Nao Informado" e "Recife" contam como sem bairro |
| Serviço | 11 grupos criados neste projeto: vale a solicitação e, se vazia, o tipo da ação |
| Regional | usada só em 2023 e 2024, porque 2022 não tem o campo |

## 🧹 Tratamento de Dados

O log de cada correção está em [`E4/log_tratamento.csv`](E4/log_tratamento.csv), com as linhas afetadas por ano.

- ✅ Colunas de 2022 realinhadas
- ✅ Grafias corrigidas pelo de-para em [`E3/depara_grafias.csv`](E3/depara_grafias.csv)
- ✅ Nenhuma linha removida: as parecidas ficam marcadas em `linha_identica` e `linha_semelhante`
- ✅ Coluna de endereço descartada
- ✅ Grau de risco vazio mantido, sem preenchimento
- ✅ Área igual a zero, quando faltam medidas, virou vazia
- ✅ Atendimentos agrupados em 11 serviços
- ✅ 24 problemas de qualidade catalogados na E2
- ✅ SHA-256 dos CSVs brutos conferido no início e no fim da E4

## 🛡 Segurança e Privacidade

- ✅ Os CSVs originais **não são versionados**: trazem nomes de ruas, com o número da casa mascarado
- ✅ As bases tratadas não têm endereço
- ✅ Os resultados saem agregados por bairro, mês e serviço
- ✅ O repositório é público, então nada aqui identifica imóveis ou moradores

## 📌 Pendências

- [ ] E6: montar o `.pbix` no Power BI Desktop
- [ ] E6: executar as 33 medidas no Power BI e conferir com a seção 7 do README da E6
- [ ] E6: relatório do painel em PDF, explicando cada página
- [x] E4: dicionário de dados em Markdown, além do CSV
- [x] E4: conferência do SHA-256 dos CSVs brutos
- [x] E5: salvar as hipóteses, os bairros e os dias de pico em CSV
- [ ] Cruzar os registros com chuva (APAC ou INMET) e com a população por bairro, para calcular taxas

### ❓ Perguntas abertas ao portal

1. Qual é a diferença entre os três recursos que o portal lista para cada ano?
2. O que significam os graus R1 a R4? O projeto assume R3 e R4 como os mais altos
3. Por que a regional não tem valor em 2022?
4. O portal pode publicar um dicionário de dados e um código anônimo por imóvel?

## 📖 Glossário

| Termo | Significado |
|---|---|
| **Defesa Civil** | Órgão municipal que monitora e atende áreas de risco |
| **Regional** | Divisão administrativa da cidade. Um bairro pode aparecer em mais de uma |
| **Localidade** | Comunidade ou área dentro de um bairro |
| **Grau de risco (R1 a R4)** | Classificação do risco do local. Definição não publicada pelo portal |
| **Monitoramento** | Acompanhamento de um local de risco, que pode se repetir |
| **Vistoria** | Inspeção de um imóvel ou local |
| **Lona plástica** | Cobertura provisória colocada em encostas e telhados |
| **Registro** | Uma linha da base: um atendimento, não um imóvel |
| **ODbL** | Licença aberta que permite usar e derivar os dados com a mesma licença |

> As definições do glossário são a leitura deste projeto, não um texto oficial.

## 📚 Documentação

- 📄 [E1 · Compreensão do negócio](E1/E1_compreensao_negocio.md)
- 📄 [E2 · README da exploração](E2/README.md)
- 📄 [E3 · README do SQL](E3/README.md)
- 📄 [E4 · README da preparação](E4/README.md)
- 📄 [E4 · Dicionário de dados](E4/dicionario_dados.md)
- 📄 [E5 · README da análise exploratória](E5/README.md)
- 📓 [E5 · Notebook da EDA](E5/E5_eda.ipynb)
- 📄 [E5 · Relatório analítico](E5/E5_relatorio_analitico.md) (também em [Word](E5/E5_relatorio_analitico.docx))
- 📄 [E6 · README do painel](E6/README.md)
- 📄 [E6 · Medidas DAX documentadas](E6/E6_medidas_dax.md)

## 📝 Licença

As bases tratadas derivam do [Registro de Atendimentos da Defesa Civil](https://dados.recife.pe.gov.br/en/dataset/registro-de-atendimentos-da-defesa-civil) e são disponibilizadas sob a mesma licença, a [Open Data Commons Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/).

## 👥 Autor

Desenvolvido por Thyago Valadares.

[![GitHub](https://img.shields.io/badge/GitHub-Thyago1992-181717?style=flat&logo=github)](https://github.com/Thyago1992)
