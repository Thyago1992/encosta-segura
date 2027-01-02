# Dicionário de dados · E4

Gerado pelo `E4/E4_preparacao.ipynb`, com o mesmo conteúdo de [`dicionario_dados.csv`](dicionario_dados.csv).

- `dados/tratados/base_tratada.csv`: uma linha por registro, sem endereço (253.762 linhas).
- `dados/tratados/base_analitica.csv`: uma linha por ano, mês e bairro (4.572 linhas).

Origem das colunas:

- **original:** vem do arquivo do portal, com a grafia corrigida quando preciso.
- **derivada:** criada neste projeto.
- **interpretação:** campo do portal cujo significado é uma leitura do projeto, porque o portal não traz dicionário.

## base_tratada

| coluna | tipo | origem | o que é |
|---|---|---|---|
| `id_registro` | inteiro | derivada | Número sequencial criado neste projeto. Não vem do arquivo original. |
| `ano` | inteiro | derivada | Ano do arquivo de origem. |
| `mes` | inteiro | derivada | Mês da data do registro (1 a 12); mês escrito, se a data não serve. |
| `data_registro` | data | original | Data do registro. |
| `data_acao` | data | original | Data da ação. |
| `regional` | texto | original | Região administrativa. Vazia em 2022. |
| `bairro` | texto | original | Bairro, com a grafia padronizada. |
| `localidade` | texto | original | Subdivisão do bairro, com a grafia padronizada. |
| `servico` | texto | derivada | Grupo do atendimento, criado neste projeto a partir da solicitação ou do tipo da ação. |
| `solicitacao` | texto | original | Serviço solicitado. |
| `tipo_acao` | texto | original | Ação realizada. |
| `ocorrencia` | texto | original | Ocorrência. Vazia em mais de 93% das linhas. |
| `grau_risco` | texto | interpretação | R1 a R4, lido como do menor para o maior risco. O portal não traz a definição. |
| `alto_risco` | 0/1 | derivada | 1 para R3 ou R4, 0 para R1 ou R2, vazio sem grau. |
| `lona` | 0/1 | derivada | 1 para colocação ou reposição de lonas. |
| `deslizamento` | 0/1 | derivada | 1 quando a ocorrência é deslizamento de barreiras. |
| `quantidade` | número | interpretação | Quantidade, usada sobretudo em lonas, roçagem e capinação. |
| `altura` | número | interpretação | Medida. Unidade não informada. |
| `largura` | número | interpretação | Medida. Unidade não informada; em parte de 2022 parece trazer a área. |
| `area` | número | interpretação | Quantidade × altura × largura. A coluna original se chama Area_m. |
| `bairro_a_confirmar` | 0/1 | derivada | 1 quando o nome do bairro parece genérico ou variação de outro. |
| `acao_antes_do_registro` | 0/1 | derivada | 1 quando a ação é anterior ao registro. |
| `linha_identica` | 0/1 | derivada | 1 quando repete outra linha do mesmo ano em todos os campos. |
| `linha_semelhante` | 0/1 | derivada | 1 quando repete outra linha, ignorados os símbolos do número da casa. |

## base_analitica

| coluna | tipo | origem | o que é |
|---|---|---|---|
| `ano, mes, bairro` | chave | derivada | Uma linha por combinação. '(sem bairro)' reúne os registros sem bairro. |
| `registros` | inteiro | derivada | Total de registros. |
| `com_grau` | inteiro | derivada | Registros com grau de risco. |
| `alto_risco` | inteiro | derivada | Registros R3 ou R4. |
| `lonas` | inteiro | derivada | Registros de colocação ou reposição de lonas. |
| `com_ocorrencia` | inteiro | derivada | Registros com ocorrência. |
| `deslizamentos` | inteiro | derivada | Registros de deslizamento de barreiras. |
| `r1 a r4` | inteiro | derivada | Registros em cada grau. |
| `s_*` | inteiro | derivada | Registros em cada grupo de serviço. A soma é igual a registros. s_lonas tem 1 registro a mais que lonas (2024), vindo do tipo da ação. |
