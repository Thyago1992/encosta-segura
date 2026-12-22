# E3 · Integração e consultas

**Status:** primeira versão

- [`E3_consultas.sql`](E3_consultas.sql): junta os três anos em uma tabela e responde às perguntas da E1 (DuckDB).
- [`executa_e3.py`](executa_e3.py): roda o SQL, grava os resultados e confere os totais com a E2.
- [`depara_grafias.csv`](depara_grafias.csv): correção das grafias, vinda da E2.
- [`resultados_csv/`](resultados_csv/): resultados agregados, sem endereço.

## Como rodar

Coloque os três CSVs em `dados/brutos` e, na raiz do repositório:

```
pip install duckdb
python E3/executa_e3.py
```

## Respostas

| Hipótese | Resultado | Leitura |
|---|---|---|
| H1. Mais registros de março a maio | 2,61 vezes a média dos outros meses em 2022, 1,71 em 2023 e 1,93 em 2024 | Sustentada nos três anos |
| H2. Dez bairros reúnem mais da metade | 68,6% dos registros | Sustentada |
| H3. Mais alto risco, mais lonas | Correlação de postos de 0,88 em volume e 0,36 em proporção (28 bairros) | Sustentada em volume, fraca em proporção |
| H4. Deslizamentos caíram | 1.348 em 2022, 159 em 2023 e 44 em 2024 | Queda no registro. O preenchimento do campo também caiu, de 6,1% para 2,9% |
| H5. A falta do grau varia com a solicitação | De 15,7% em Vistoria a 99,9% em Colocação de Lonas | Sustentada |

O volume mistura risco com tamanho do bairro. Por isso a H3 também foi medida em proporção.

### Lonas por alto risco

> **Corrigido na E5:** esta razão não deve ser usada para comparar bairros. Cerca de 78% dos registros R3 e R4 vêm de monitoramento, o que puxa a razão para baixo nos bairros mais monitorados. Use as lonas por vistoria de alto risco, no [relatório da E5](../E5/E5_relatorio_analitico.md).

Registros de lonas ÷ registros R3 e R4. A média dos 28 bairros com 100 ou mais registros de alto risco é 0,47.

| Abaixo da média | Razão | Acima da média | Razão |
|---|---:|---|---:|
| Morro da Conceicao | 0,06 | Jordao | 1,03 |
| Macaxeira | 0,12 | Ibura | 0,94 |
| Alto Jose Bonifacio | 0,20 | Cohab | 0,81 |
| Nova Descoberta | 0,25 | Passarinho | 0,81 |

A razão compara registros. Ela não prova falta de lonas: o bairro pode ter obras de contenção, mais visitas de monitoramento por imóvel ou outro tipo de ação.

### Mudança entre 2022 e 2024

Mapeamento de Area de Risco caiu de 20.257 para 2.488 registros, e Atendimento Social subiu de 19.738 para 30.084. Parte disso pode ser mudança na forma de registrar.

## Decisões

- Nenhuma linha foi removida.
- "Nao Informado" (3.811) e "Recife" (1.844) contam como bairro vazio.
- Os demais bairros marcados como `confirmar` no de-para ficam como estão no arquivo.
- As consultas por regional usam só 2023 e 2024.
