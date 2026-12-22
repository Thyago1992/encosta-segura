# E1 – Compreensão do Negócio · Encosta Segura

## 1. Problema

A Defesa Civil do Recife registra o monitoramento, as vistorias, a colocação de lonas e outras ações que realiza na cidade. São 253.762 registros entre 2022 e 2024.

A demanda se concentra em poucos lugares e meses, mas a base bruta não mostra se as ações acompanham essa concentração. Este projeto organiza os registros para responder a isso.

## 2. Quem pode usar a análise

| Público | Decisão que a análise apoia |
|---|---|
| Gestão da Defesa Civil | Onde e quando reforçar equipes e lonas |
| Equipes regionais | Quais bairros e localidades priorizar antes das chuvas |
| Moradores e pesquisadores | Entender como o atendimento se distribui na cidade |

## 3. Perguntas

**Principal:** quais bairros e épocas concentram a demanda de risco, e as ações, como a colocação de lonas, acompanham essa demanda?

**Secundárias:**

- a) Em quais meses o volume cresce, e o padrão se repete nos três anos?
- b) Quais bairros concentram os registros e os graus R3 e R4?
- c) Os bairros com mais registros R3 e R4 também recebem mais lonas?
- d) O que mudou entre 2022 e 2024 no volume e no tipo de atendimento?

## 4. Indicadores

| Indicador | Fórmula |
|---|---|
| Volume de atendimentos | registros por mês, bairro e ano |
| Concentração | registros dos 10 bairros com maior volume ÷ total |
| Alto risco | registros R3 + R4 ÷ registros com grau preenchido |
| Cobertura de lonas | registros de colocação ou reposição de lonas ÷ registros R3 + R4, por bairro |
| Preenchimento | registros com o campo preenchido ÷ total, por campo e ano |

A cobertura de lonas compara volumes de registros. Não mede quantas moradias foram protegidas.

## 5. Grão

- **Base:** uma linha por registro de atendimento.
- **Análise:** uma linha por mês × bairro.

Um mesmo imóvel pode ter vários registros. As contagens medem atendimentos, não imóveis nem pessoas.

## 6. Hipóteses

Todas medem associação, não causa.

| # | Hipótese | Como testar |
|---|---|---|
| H1 | De março a maio há mais registros por mês que no resto do ano, nos três anos | Média mensal por ano |
| H2 | Dez bairros reúnem mais da metade dos registros | Curva de concentração |
| H3 | Bairros com mais registros R3 e R4 têm mais registros de lonas | Correlação por bairro |
| H4 | Os registros de deslizamento caíram de 2022 a 2024 | Contagem anual, com o preenchimento do campo |
| H5 | A falta do grau de risco varia conforme o tipo de solicitação | % vazio por solicitação |

### Sinais da primeira leitura

Contagens antes da limpeza, que ainda podem mudar:

- O mês com mais registros foi maio em 2022 (17.607), março em 2023 (11.869) e abril em 2024 (12.038).
- Cohab, Nova Descoberta e Dois Unidos somam 39,3% dos registros. Os dez primeiros bairros somam 68,6%.
- Os registros com ocorrência de deslizamento foram 1.348 em 2022, 159 em 2023 e 44 em 2024. Como a ocorrência está vazia em mais de 93% das linhas, a queda pode vir em parte do preenchimento.

## 7. Restrições

- A coluna `Regional` não tem valor em 2022. Deduzi-la pelo bairro não é seguro: 45 dos 113 bairros de 2023 e 2024 aparecem em mais de uma regional.
- O grau de risco está vazio em mais da metade dos registros. Nos de lonas, falta em 99,9%: a comparação entre lonas e risco só vale por bairro.
- A página do portal não traz dicionário de dados. O significado dos campos é interpretado pelo conteúdo.
- A base não traz chuva nem população. Sem elas, não dá para calcular taxas por habitante nem relacionar o volume à chuva medida.
- O repositório é público: os resultados saem agregados ou sem endereço.

Os problemas e o tratamento serão registrados na E2.
