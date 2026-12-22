# E6 · Medidas DAX

Todas estão em [`E6_modelo.tmdl`](E6_modelo.tmdl), prontas para colar de uma vez. Esta lista serve para consulta ou para criar uma a uma.

## 1. Volume

**Registros**: Total de atendimentos registrados. Formato: `#,0`.

```dax
Registros = SUM ( fato_atendimentos[registros] )
```

**Registros ano anterior**: Só aparece com um ano no contexto. Em 2022 fica vazio. Formato: `#,0`.

```dax
Registros ano anterior = VAR a = SELECTEDVALUE ( dim_tempo[ano] ) RETURN IF ( NOT ISBLANK ( a ), CALCULATE ( [Registros], dim_tempo[ano] = a - 1 ) )
```

**Variação sobre o ano anterior %**: Variação relativa. Formato: `+0.0%;-0.0%;0.0%`.

```dax
Variação sobre o ano anterior % = DIVIDE ( [Registros] - [Registros ano anterior], [Registros ano anterior] )
```

**Registros 2022**: Ignora o filtro de ano. Formato: `#,0`.

```dax
Registros 2022 = CALCULATE ( [Registros], dim_tempo[ano] = 2022 )
```

**Registros 2024**: Ignora o filtro de ano. Formato: `#,0`.

```dax
Registros 2024 = CALCULATE ( [Registros], dim_tempo[ano] = 2024 )
```

**Diferença 2024 - 2022**: Em registros. Formato: `+#,0;-#,0;0`.

```dax
Diferença 2024 - 2022 = [Registros 2024] - [Registros 2022]
```

**Variação 2024 / 2022 %**: Em relação a 2022. Formato: `+0.0%;-0.0%;0.0%`.

```dax
Variação 2024 / 2022 % = DIVIDE ( [Diferença 2024 - 2022], [Registros 2022] )
```

## 2. Época

**Média mensal março a maio**: Registros por mês nos meses de março a maio. Formato: `#,0`.

```dax
Média mensal março a maio = DIVIDE ( CALCULATE ( [Registros], dim_tempo[periodo] = "Março a maio" ), CALCULATE ( COUNTROWS ( dim_tempo ), dim_tempo[periodo] = "Março a maio" ) )
```

**Média mensal outros meses**: Registros por mês nos outros nove meses. Formato: `#,0`.

```dax
Média mensal outros meses = DIVIDE ( CALCULATE ( [Registros], dim_tempo[periodo] = "Outros meses" ), CALCULATE ( COUNTROWS ( dim_tempo ), dim_tempo[periodo] = "Outros meses" ) )
```

**Razão março a maio**: Quantas vezes março a maio supera os outros meses. Formato: `0.00`.

```dax
Razão março a maio = DIVIDE ( [Média mensal março a maio], [Média mensal outros meses] )
```

## 3. Bairros

**Participação do bairro %**: Parte do bairro no total, com os outros filtros ativos. Formato: `0.0%`.

```dax
Participação do bairro % = DIVIDE ( [Registros], CALCULATE ( [Registros], REMOVEFILTERS ( dim_bairro ) ) )
```

**Participação acumulada %**: Soma dos bairros até a posição atual. A posição é a do total dos três anos. Formato: `0.0%`.

```dax
Participação acumulada % = VAR p = MAX ( dim_bairro[posicao] ) RETURN IF ( p < 999, DIVIDE ( CALCULATE ( [Registros], REMOVEFILTERS ( dim_bairro ), dim_bairro[posicao] <= p ), CALCULATE ( [Registros], REMOVEFILTERS ( dim_bairro ) ) ) )
```

**Participação dos dez maiores %**: Os dez bairros com mais registros nos três anos. Formato: `0.0%`.

```dax
Participação dos dez maiores % = DIVIDE ( CALCULATE ( [Registros], REMOVEFILTERS ( dim_bairro ), dim_bairro[grupo] = "Dez maiores" ), CALCULATE ( [Registros], REMOVEFILTERS ( dim_bairro ) ) )
```

## 4. Risco

**Registros com grau**: Registros com R1 a R4. Formato: `#,0`.

```dax
Registros com grau = CALCULATE ( [Registros], KEEPFILTERS ( dim_grau[id_grau] > 0 ) )
```

**Preenchimento do grau %**: Mostre sempre ao lado dos indicadores de risco. Formato: `0.0%`.

```dax
Preenchimento do grau % = DIVIDE ( [Registros com grau], [Registros] )
```

**Alto risco**: Registros R3 ou R4. Formato: `#,0`.

```dax
Alto risco = CALCULATE ( [Registros], KEEPFILTERS ( dim_grau[alto_risco] = 1 ) )
```

**Alto risco %**: Entre os registros com grau preenchido. Formato: `0.0%`.

```dax
Alto risco % = DIVIDE ( [Alto risco], [Registros com grau] )
```

**Alto risco vindo de monitoramento %**: Explica por que o total de R3 e R4 não serve para comparar bairros. Formato: `0.0%`.

```dax
Alto risco vindo de monitoramento % = DIVIDE ( CALCULATE ( [Alto risco], KEEPFILTERS ( dim_servico[servico] = "Monitoramento" ) ), [Alto risco] )
```

**Monitoramento %**: Parte do monitoramento nos registros. Formato: `0.0%`.

```dax
Monitoramento % = DIVIDE ( CALCULATE ( [Registros], KEEPFILTERS ( dim_servico[servico] = "Monitoramento" ) ), [Registros] )
```

## 5. Lonas

**Lonas**: Registros de colocação ou reposição de lonas. Formato: `#,0`.

```dax
Lonas = SUM ( fato_atendimentos[lonas] )
```

**Lonas %**: Parte das lonas nos registros. Formato: `0.0%`.

```dax
Lonas % = DIVIDE ( [Lonas], [Registros] )
```

**Vistorias de alto risco**: Vistorias R3 ou R4. Ignora os filtros de serviço e grau. Formato: `#,0`.

```dax
Vistorias de alto risco = CALCULATE ( [Registros], REMOVEFILTERS ( dim_servico ), REMOVEFILTERS ( dim_grau ), dim_servico[servico] = "Vistoria", dim_grau[alto_risco] = 1 )
```

**Lonas por vistoria de alto risco**: Medida corrigida na E5. Use só nos bairros comparáveis. Formato: `0.00`.

```dax
Lonas por vistoria de alto risco = DIVIDE ( CALCULATE ( [Lonas], REMOVEFILTERS ( dim_servico ), REMOVEFILTERS ( dim_grau ) ), [Vistorias de alto risco] )
```

**Média dos bairros comparáveis**: Linha de referência: 21 bairros juntos, no ano filtrado. Formato: `0.00`.

```dax
Média dos bairros comparáveis = CALCULATE ( [Lonas por vistoria de alto risco], REMOVEFILTERS ( dim_bairro ), dim_bairro[comparavel] = "Sim" )
```

**Situação das lonas**: Texto para a tabela.

```dax
Situação das lonas = IF ( ISBLANK ( [Lonas por vistoria de alto risco] ), BLANK (), IF ( [Lonas por vistoria de alto risco] < [Média dos bairros comparáveis], "Abaixo da média", "Na média ou acima" ) )
```

**Anos abaixo da média**: De 0 a 3, sem filtro de ano. O 3 indica diferença que se repete. Formato: `0`.

```dax
Anos abaixo da média = SUMX ( VALUES ( dim_tempo[ano] ), IF ( NOT ISBLANK ( [Lonas por vistoria de alto risco] ) && [Lonas por vistoria de alto risco] < [Média dos bairros comparáveis], 1, 0 ) )
```

## 6. Ocorrências

**Registros com ocorrência**: Registros com o campo de ocorrência preenchido. Formato: `#,0`.

```dax
Registros com ocorrência = SUM ( fato_atendimentos[com_ocorrencia] )
```

**Preenchimento da ocorrência %**: Mostre ao lado dos deslizamentos. Formato: `0.0%`.

```dax
Preenchimento da ocorrência % = DIVIDE ( [Registros com ocorrência], [Registros] )
```

**Deslizamentos**: Não leia a queda como tendência (veja a E5). Formato: `#,0`.

```dax
Deslizamentos = SUM ( fato_atendimentos[deslizamentos] )
```

## 7. Serviços

**Participação do serviço %**: Parte do serviço nos registros. Formato: `0.0%`.

```dax
Participação do serviço % = DIVIDE ( [Registros], CALCULATE ( [Registros], REMOVEFILTERS ( dim_servico ) ) )
```

## 8. Apoio

**Cor das lonas**: Cor das barras: escuro abaixo da média.

```dax
Cor das lonas = IF ( [Lonas por vistoria de alto risco] < [Média dos bairros comparáveis], "#262626", "#BDBDBD" )
```

**Cor da diferença**: Cor das barras: escuro na queda.

```dax
Cor da diferença = IF ( [Diferença 2024 - 2022] < 0, "#262626", "#A6A6A6" )
```

**Aviso do grau**: Cartão de texto da página de risco.

```dax
Aviso do grau = "Grau de risco preenchido em " & FORMAT ( [Preenchimento do grau %], "0.0%" ) & " dos registros"
```
