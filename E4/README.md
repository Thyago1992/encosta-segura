# E4 · Preparação das bases

**Status:** primeira versão

- [`E4_preparacao.ipynb`](E4_preparacao.ipynb): lê os três CSVs, aplica os tratamentos e confere os totais com a E3.
- [`log_tratamento.csv`](log_tratamento.csv): cada correção, com as linhas afetadas por ano.
- [`dicionario_dados.csv`](dicionario_dados.csv) e [`dicionario_dados.md`](dicionario_dados.md): colunas das duas bases, com a origem de cada uma. O Markdown é gerado pelo notebook.
- [`dados/tratados/`](../dados/tratados/): as bases geradas.

Para refazer, coloque os três CSVs em `dados/brutos` e execute o notebook (requer pandas).

O notebook calcula o SHA-256 dos três CSVs no início e confere de novo no fim: os brutos não são alterados. Os valores aparecem na última célula.

## Decisões

- Nenhuma linha foi removida. As parecidas estão marcadas em `linha_identica` e `linha_semelhante`.
- A coluna de endereço foi descartada.
- O grau de risco vazio não foi preenchido.
- A área igual a zero, quando faltam medidas, virou vazia.
- `servico` agrupa os atendimentos em 11 grupos. Vale a solicitação e, se ela estiver vazia, o tipo da ação. O agrupamento é deste projeto, não da Defesa Civil.

## Atendimentos por serviço

| Serviço | 2022 | 2023 | 2024 |
|---|---:|---:|---:|
| Monitoramento | 43.128 | 40.981 | 37.027 |
| Atendimento social | 10.093 | 8.416 | 13.958 |
| Lonas | 10.807 | 11.688 | 8.941 |
| Porta a porta e educação | 9.105 | 9.561 | 8.522 |
| Vistoria | 10.770 | 7.818 | 6.878 |
| Limpeza e poda | 2.084 | 2.235 | 2.731 |
| Ajuda humanitária | 2.647 | 843 | 777 |
| Demais grupos | 1.791 | 1.622 | 1.339 |
