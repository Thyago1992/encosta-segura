# E5 · Análise exploratória

**Status:** primeira versão

- [`E5_relatorio_analitico.md`](E5_relatorio_analitico.md): relatório, também em [Word](E5_relatorio_analitico.docx).
- [`E5_eda.ipynb`](E5_eda.ipynb): testes das hipóteses e gráficos.
- [`resultados/`](resultados/): tabelas em CSV e figuras.

Para refazer, execute o notebook. Ele lê só `dados/tratados` (requer pandas, scipy e matplotlib).

## Hipóteses

| Hipótese | Resultado | Evidência |
|---|---|---|
| H1. Mais registros de março a maio | Sustentada | Razões de 2,61, 1,71 e 1,93 |
| H2. Dez bairros reúnem mais da metade | Sustentada | 68,6% dos registros |
| H3. Mais alto risco, mais lonas | Sustentada em volume, incerta em proporção | 0,88 em volume; 0,35 em proporção, com intervalo de −0,05 a 0,65 |
| H4. Deslizamentos caíram | Inconclusiva | 2022 teve um evento concentrado, e o campo de ocorrência ficou menos preenchido |
| H5. A falta do grau varia com o serviço | Sustentada | De 21,4% em monitoramento a 99,9% em lonas |

## Tabelas em `resultados/`

| Arquivo | O que tem |
|---|---|
| `E5_hipoteses.csv` | As cinco hipóteses, com resultado e evidência |
| `E5_correlacoes.csv` | Correlações de Spearman por bairro, com intervalo de 95% |
| `E5_lonas_risco_bairro.csv` | As duas medidas de lonas por alto risco, nos 21 bairros comparáveis |
| `E5_servicos_ano.csv` | Registros por serviço e ano, com a diferença de 2024 para 2022 |
| `E5_sem_grau_servico.csv` | Percentual sem grau de risco por serviço (H5) |
| `E5_bairros_sazonalidade.csv` | Média mensal de março a maio contra os outros meses, nos 35 bairros com 500 ou mais registros |
| `E5_dias_de_pico.csv` | Os 10 dias com mais registros de cada ano, com deslizamentos e quantas vezes passam da mediana diária |
| `figs/` | Os 8 gráficos do relatório |

## O que as tabelas novas mostram

- **Bairros:** 28 dos 35 bairros têm mais registros por mês de março a maio. Sete não seguem o padrão: Boa Vista, Casa Amarela, Alto Santa Terezinha, Morro da Conceição, Fundão, Santo Antônio e São José. São José é o caso mais forte, com 0,26 vez a média dos outros meses.
- **Dias de pico:** o dia com mais registros de 2022 foi 30 de maio, com 969 registros (3,3 vezes a mediana do ano) e 89 deles de deslizamento. Isso combina com o evento concentrado de 25 de maio a 4 de junho que a seção H4 do relatório aponta.

A lista de dias de pico é descritiva: não usa limite estatístico. Os dois pontos acima são leituras de registros, não explicações. Um bairro fora do padrão pode ter mudado a forma de registrar.
