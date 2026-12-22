# E2 · Exploração e qualidade dos dados

**Status:** primeira versão

- [`E2_exploracao.xlsx`](E2_exploracao.xlsx): mapa de colunas, resumos, 24 problemas de qualidade e de-para das grafias.
- [`gera_e2.py`](gera_e2.py): refaz a planilha a partir dos CSVs em `dados/brutos` (requer pandas e openpyxl).

## Principais achados

- **Época:** de março a maio há de 1,7 a 2,6 vezes mais registros por mês que no resto do ano, nos três anos.
- **Bairros:** Cohab, Nova Descoberta e Dois Unidos somam 39,3% dos registros.
- **Risco e lonas:** Nova Descoberta tem o maior número de registros R3 e R4 (14.670) e 3.656 de lonas. A Cohab tem 7.877 e 6.413. A [E5](../E5/E5_relatorio_analitico.md) mostra que essa diferença vem em boa parte do monitoramento.
- **Grau de risco:** falta em 54,4% das linhas e em 99,9% dos registros de lonas. Lonas e risco só podem ser comparados por bairro.
- **Linhas idênticas:** não devem ser removidas. O número da casa está mascarado, e elas podem ser casas vizinhas atendidas no mesmo dia.

São contagens de atendimentos, não de imóveis nem de pessoas.
