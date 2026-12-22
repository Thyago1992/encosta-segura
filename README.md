# Encosta Segura · Defesa Civil do Recife

Análise dos registros de atendimento da Defesa Civil do Recife entre 2022 e 2024: 253.762 registros de monitoramento, vistoria, colocação de lonas e outras ações.

> Projeto independente de análise de dados, sem vínculo com a Prefeitura do Recife.

## Pergunta principal

Quais bairros e épocas concentram a demanda de risco, e as ações, como a colocação de lonas, acompanham essa demanda?

## Principais resultados

- **Época:** de março a maio há de 1,7 a 2,6 vezes mais registros por mês que no resto do ano.
- **Lugar:** dez bairros reúnem 68,6% dos registros. Cohab, Nova Descoberta e Dois Unidos somam 39,3%.
- **Lonas e risco:** os volumes andam juntos (correlação de 0,88). Cinco bairros têm menos lonas por vistoria de alto risco que a média nos três anos: Bomba do Hemetério, Alto Santa Terezinha, Água Fria, Linha do Tiro e Dois Unidos.

São associações entre registros e não provam causa nem falta de atendimento. Detalhes no [relatório da E5](E5/E5_relatorio_analitico.md).

## Dados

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
- **Endereços:** os CSVs originais não são versionados, porque trazem nomes de ruas. As bases tratadas, sem endereço, estão em [`dados/tratados/`](dados/tratados/).

## Entregas

| # | Entrega | Pasta | Status |
|---|---|---|---|
| E1 | Compreensão do negócio | [`E1/`](E1/) | Primeira versão |
| E2 | Exploração e qualidade dos dados | [`E2/`](E2/) | Primeira versão |
| E3 | Integração e consultas | [`E3/`](E3/) | Primeira versão |
| E4 | Preparação das bases | [`E4/`](E4/) | Primeira versão |
| E5 | Análise exploratória (EDA) | [`E5/`](E5/) | Primeira versão |
| E6 | Painel | [`E6/`](E6/) | Kit pronto, `.pbix` em montagem |
