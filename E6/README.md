# E6 · Painel no Power BI

**Status:** kit de montagem pronto. O arquivo `.pbix` ainda será montado no Power BI Desktop.

O painel responde à pergunta do projeto em quatro páginas: quais bairros e épocas concentram a demanda, e se as lonas acompanham o risco.

> As medidas foram checadas quanto a colunas, referências e parênteses, e os números da seção 7 foram calculados em Python sobre as mesmas tabelas. Elas ainda não foram executadas no Power BI: use a seção 7 para conferir.

## 1. Arquivos

| Arquivo | O que é |
|---|---|
| [`dados_gold/`](dados_gold/) | As 5 tabelas do modelo estrela |
| [`E6_gold.sql`](E6_gold.sql) | Gera as tabelas a partir da E4 e confere os totais (DuckDB) |
| [`E6_modelo.tmdl`](E6_modelo.tmdl) | Script com as 33 medidas e os 4 relacionamentos |
| [`E6_medidas_dax.md`](E6_medidas_dax.md) | As mesmas medidas, explicadas |
| [`tema_encosta_segura.json`](tema_encosta_segura.json) | Tema em preto e cinza |
| [`E6_modelo_paginas.pdf`](E6_modelo_paginas.pdf) | Modelo visual das quatro páginas |

## 2. Modelo

```mermaid
erDiagram
    dim_tempo   ||--o{ fato_atendimentos : id_mes
    dim_bairro  ||--o{ fato_atendimentos : id_bairro
    dim_servico ||--o{ fato_atendimentos : id_servico
    dim_grau    ||--o{ fato_atendimentos : id_grau
```

Cada linha da fato é uma combinação de mês, bairro, serviço e grau de risco (12.758 linhas), com as contagens de registros, lonas, deslizamentos e ocorrências preenchidas.

- `dim_bairro[posicao]` é a ordem do bairro no total dos três anos.
- `dim_bairro[comparavel]` vale "Sim" nos 21 bairros com pelo menos 100 registros de alto risco e 100 vistorias de alto risco, o critério da E5.
- Os 6.180 registros sem bairro ficam em "Sem bairro".

## 3. Carregar as tabelas

1. **Antes de carregar**, vá em **Arquivo → Opções e configurações → Opções → Arquivo Atual → Carregamento de Dados** e desmarque a detecção automática de relacionamentos. O script da seção 4 cria os corretos.
2. Em **Página Inicial → Transformar dados**, crie o parâmetro em **Gerenciar parâmetros → Novo**:
   - Nome: `FonteGold`
   - Tipo: Texto
   - Valor: `https://raw.githubusercontent.com/Thyago1992/encosta-segura/main/E6/dados_gold/`
3. Para cada tabela abaixo: **Nova fonte → Consulta nula**, renomeie com o nome da tabela, abra o **Editor Avançado** e cole o código.
4. Se o Power BI pedir credenciais, escolha **Anônimo**. O repositório é público.
5. Clique em **Fechar e Aplicar**.

Para usar arquivos do computador, troque `Web.Contents` por `File.Contents` e ponha em `FonteGold` o caminho da pasta, terminado em `\`.

### `dim_tempo`

```powerquery
let
    Fonte = Csv.Document(Web.Contents(FonteGold & "dim_tempo.csv"), [Delimiter = ",", Columns = 9, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Cabecalho = Table.PromoteHeaders(Fonte, [PromoteAllScalars = true]),
    Tipos = Table.TransformColumnTypes(Cabecalho, {
        {"id_mes", Int64.Type},
        {"data", type date},
        {"ano", Int64.Type},
        {"mes_num", Int64.Type},
        {"mes_abrev", type text},
        {"mes_nome", type text},
        {"mes_rotulo", type text},
        {"trimestre", Int64.Type},
        {"periodo", type text}
    }, "en-US")
in
    Tipos
```

### `dim_bairro`

```powerquery
let
    Fonte = Csv.Document(Web.Contents(FonteGold & "dim_bairro.csv"), [Delimiter = ",", Columns = 6, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Cabecalho = Table.PromoteHeaders(Fonte, [PromoteAllScalars = true]),
    Tipos = Table.TransformColumnTypes(Cabecalho, {
        {"id_bairro", Int64.Type},
        {"bairro", type text},
        {"posicao", Int64.Type},
        {"grupo", type text},
        {"comparavel", type text},
        {"nome_a_confirmar", type text}
    }, "en-US")
in
    Tipos
```

### `dim_servico`

```powerquery
let
    Fonte = Csv.Document(Web.Contents(FonteGold & "dim_servico.csv"), [Delimiter = ",", Columns = 2, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Cabecalho = Table.PromoteHeaders(Fonte, [PromoteAllScalars = true]),
    Tipos = Table.TransformColumnTypes(Cabecalho, {
        {"id_servico", Int64.Type},
        {"servico", type text}
    }, "en-US")
in
    Tipos
```

### `dim_grau`

```powerquery
let
    Fonte = Csv.Document(Web.Contents(FonteGold & "dim_grau.csv"), [Delimiter = ",", Columns = 4, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Cabecalho = Table.PromoteHeaders(Fonte, [PromoteAllScalars = true]),
    Tipos = Table.TransformColumnTypes(Cabecalho, {
        {"id_grau", Int64.Type},
        {"grau", type text},
        {"alto_risco", Int64.Type},
        {"classe", type text}
    }, "en-US")
in
    Tipos
```

### `fato_atendimentos`

```powerquery
let
    Fonte = Csv.Document(Web.Contents(FonteGold & "fato_atendimentos.csv"), [Delimiter = ",", Columns = 8, Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Cabecalho = Table.PromoteHeaders(Fonte, [PromoteAllScalars = true]),
    Tipos = Table.TransformColumnTypes(Cabecalho, {
        {"id_mes", Int64.Type},
        {"id_bairro", Int64.Type},
        {"id_servico", Int64.Type},
        {"id_grau", Int64.Type},
        {"registros", Int64.Type},
        {"lonas", Int64.Type},
        {"deslizamentos", Int64.Type},
        {"com_ocorrencia", Int64.Type}
    }, "en-US")
in
    Tipos
```

## 4. Criar medidas e relacionamentos

1. Abra a **Exibição TMDL**, na barra da esquerda.
2. Cole todo o conteúdo de `E6_modelo.tmdl` e clique em **Aplicar**.
3. Na **Exibição de modelo**, confirme os quatro relacionamentos, todos de um para muitos a partir das dimensões.

Se o script acusar relacionamento repetido, apague os criados automaticamente e aplique de novo.

## 5. Ajustes

**Classificar por coluna**, na Exibição de tabela:

| Coluna | Classificar por |
|---|---|
| `dim_tempo[mes_abrev]` e `dim_tempo[mes_nome]` | `mes_num` |
| `dim_tempo[mes_rotulo]` | `id_mes` |
| `dim_servico[servico]` | `id_servico` |

**Tema:** em **Exibição → Temas → Procurar temas**, escolha `tema_encosta_segura.json`.

**Ano:** em `dim_tempo[ano]`, defina o resumo como **Não resumir**.

## 6. As quatro páginas

### Página 1 · Visão geral

![Modelo da página 1](imagens/pagina_1.png)

| Visual | Campos |
|---|---|
| Filtros | `dim_tempo[ano]`, `dim_servico[servico]` |
| Cartões | `Registros`, `Razão março a maio`, `Participação dos dez maiores %`, `Lonas` |
| Linhas | Eixo `mes_abrev`, legenda `ano`, valor `Registros` |
| Colunas | Eixo `ano`, valor `Registros` |
| Barras | Eixo `servico`, valor `Registros`, filtro N superior = 5 |

### Página 2 · Bairros

![Modelo da página 2](imagens/pagina_2.png)

| Visual | Campos |
|---|---|
| Filtros | `dim_tempo[ano]`, `dim_servico[servico]` |
| Cartões | `Registros`, `Participação dos dez maiores %`, `Preenchimento do grau %` |
| Barras | Eixo `bairro`, legenda `grupo`, valor `Registros`, filtro `posicao` ≤ 15 |
| Tabela | `bairro`, `Registros`, `Participação do bairro %`, `Participação acumulada %`, `Preenchimento do grau %`, `Alto risco %`, `Lonas`, filtro `posicao` ≤ 15 |

### Página 3 · Risco e lonas

![Modelo da página 3](imagens/pagina_3.png)

| Visual | Campos |
|---|---|
| Filtro | `dim_tempo[ano]` |
| Cartões | `Preenchimento do grau %`, `Alto risco %`, `Alto risco vindo de monitoramento %`, `Média dos bairros comparáveis` |
| Barras | Eixo `bairro`, valor `Lonas por vistoria de alto risco`, filtro `comparavel` = Sim, cor por `Cor das lonas` (**fx → Valor do campo**), linha constante em `Média dos bairros comparáveis` |
| Tabela | `bairro`, `Vistorias de alto risco`, `Lonas`, `Lonas por vistoria de alto risco`, `Anos abaixo da média`, filtros `comparavel` = Sim e `Anos abaixo da média` = 3 |
| Linhas | Eixo `mes_abrev`, legenda `ano`, valor `Lonas %` |

A tabela só faz sentido com os três anos. Em **Formatar → Editar interações**, desligue o efeito do filtro de ano sobre ela.

Beberibe aparece nessa tabela, mas não na lista da E5, que exige 250 ou mais vistorias de alto risco. Ele tem 125.

### Página 4 · Serviços

![Modelo da página 4](imagens/pagina_4.png)

| Visual | Campos |
|---|---|
| Filtro | `dim_bairro[bairro]` |
| Cartões | `Variação 2024 / 2022 %` (um com filtro em Atendimento social, outro em Vistoria), `Deslizamentos`, `Preenchimento da ocorrência %` |
| Barras | Eixo `servico`, valor `Diferença 2024 - 2022`, cor por `Cor da diferença` |
| Matriz | Linhas `servico`, colunas `ano`, valor `Registros` |

O modelo mostra a variação na mesma tabela. No Power BI, use uma segunda tabela com `Variação 2024 / 2022 %` ou a dica de ferramenta das barras.

## 7. Conferência

Coloque as medidas em uma tabela, filtre o ano e compare:

| Medida | Todos | 2022 | 2023 | 2024 |
|---|---:|---:|---:|---:|
| Registros | 253.762 | 90.425 | 83.164 | 80.173 |
| Média mensal março a maio | 11.517 | 14.031 | 10.058 | 10.462 |
| Média mensal outros meses | 5.560 | 5.370 | 5.888 | 5.421 |
| Razão março a maio | 2,07 | 2,61 | 1,71 | 1,93 |
| Participação dos dez maiores % | 68,6% | 69,1% | 66,5% | 70,1% |
| Preenchimento do grau % | 45,6% | 48,0% | 49,1% | 39,1% |
| Alto risco | 69.500 | 25.504 | 26.193 | 17.803 |
| Alto risco % | 60,1% | 58,8% | 64,1% | 56,8% |
| Alto risco vindo de monitoramento % | 78,4% | 72,1% | 83,1% | 80,4% |
| Lonas | 31.435 | 10.807 | 11.688 | 8.940 |
| Lonas % | 12,4% | 12,0% | 14,1% | 11,2% |
| Vistorias de alto risco | 12.239 | 6.211 | 3.043 | 2.985 |
| Média dos bairros comparáveis | 2,66 | 1,77 | 4,11 | 3,08 |
| Deslizamentos | 1.551 | 1.348 | 159 | 44 |
| Preenchimento da ocorrência % | 4,6% | 6,1% | 4,7% | 2,9% |

## 8. Cuidados de leitura

- As contagens são de registros, não de imóveis nem de pessoas.
- Não compare bairros por `Lonas` ÷ `Alto risco`. A maior parte do alto risco vem de monitoramento, como a [E5](../E5/E5_relatorio_analitico.md) mostra.
- Com um ano filtrado, alguns bairros têm poucas vistorias de alto risco, e a razão oscila muito.
- `Deslizamentos` deve aparecer com `Preenchimento da ocorrência %` ao lado.

## 9. Refazer as tabelas

Na raiz do repositório: `duckdb < E6/E6_gold.sql`. As 12 conferências precisam aparecer como `ok`.
