# Encosta Segura: relatório analítico

Atendimentos da Defesa Civil do Recife, 2022 a 2024 · Entrega E5 · 22/12/2026

Números e gráficos: [`E5_eda.ipynb`](E5_eda.ipynb)

## 1. Resumo

A Defesa Civil do Recife registrou 253.762 atendimentos entre 2022 e 2024. A demanda se concentra em poucos meses e poucos bairros, e esse padrão se repete todo ano.

- **Época:** de março a maio há de 1,7 a 2,6 vezes mais registros por mês que no resto do ano.
- **Lugar:** dez bairros reúnem 68,6% dos registros. Cohab, Nova Descoberta e Dois Unidos somam 39,3%.
- **Lonas e risco:** onde há mais registros de alto risco, há mais registros de lonas (correlação de 0,88).
- **Onde olhar primeiro:** Bomba do Hemetério, Alto Santa Terezinha, Água Fria, Linha do Tiro e Dois Unidos têm menos lonas por vistoria de alto risco que a média, nos três anos.
- **Correção da E3:** a razão usada antes apontava Macaxeira, Alto José Bonifácio, Nova Descoberta e Vasco da Gama. Ela é distorcida pelo monitoramento e não deve ser usada para comparar bairros.

## 2. Base e método

A análise usa as bases da E4, geradas a partir do Portal de Dados Abertos da Prefeitura do Recife. As contagens são de registros, não de imóveis nem de pessoas. Alto risco significa grau R3 ou R4, lido como os dois graus maiores, já que o portal não traz a definição.

As correlações são de Spearman, com intervalo de 95%. Os resultados mostram associação, não causa.

## 3. Quando a demanda cresce

![Registros por mês, 2022 a 2024.](resultados/figs/01_registros_mes.png)

*Registros por mês, 2022 a 2024.*

O perfil dos meses é muito parecido entre os anos (correlação de 0,85 a 0,97). O maior mês foi maio em 2022, março em 2023 e abril em 2024. Entre os 35 bairros com 500 ou mais registros, 28 também têm mais atendimentos de março a maio.

![Lonas como parte dos registros do mês.](resultados/figs/03_lonas_mes.png)

*Lonas como parte dos registros do mês.*

A fatia de lonas é maior em junho: 22,8% em 2022, 28,7% em 2023 e 17,1% em 2024. Neste último ano, maio fica praticamente igual (17,0%).

## 4. Onde a demanda se concentra

![Dez bairros com mais registros.](resultados/figs/02_bairros.png)

*Dez bairros com mais registros.*

O volume mostra onde a Defesa Civil mais atua. Sem a população de cada bairro, ele não diz onde o risco por morador é maior.

## 5. Lonas e alto risco

A E3 dividiu os registros de lonas pelos registros R3 e R4 de cada bairro. O teste desta etapa mostra o problema: 78,1% dos registros R3 e R4 vêm de monitoramento, que pode se repetir no mesmo lugar. Quanto mais monitorado o bairro, menor a razão (correlação de −0,85), mesmo que não faltem lonas.

![Cada ponto é um bairro com 100 ou mais vistorias R3 ou R4.](resultados/figs/04_razao_monitoramento.png)

*Cada ponto é um bairro com 100 ou mais vistorias R3 ou R4.*

A segunda medida usa só as vistorias R3 e R4 no lugar de todos os registros. Ela não tem relação clara com o monitoramento (0,27, com intervalo de −0,21 a 0,64), e a lista de bairros abaixo da média muda.

![As duas medidas, nos mesmos 21 bairros.](resultados/figs/05_duas_medidas.png)

*As duas medidas, nos mesmos 21 bairros.*

Entre os bairros com 250 ou mais vistorias de alto risco, cinco ficam abaixo da média em todos os anos:

| Bairro | Vistorias R3 ou R4 | Lonas | Lonas por vistoria |
|---|---|---|---|
| Bomba do Hemetério | 296 | 245 | 0,83 |
| Alto Santa Terezinha | 257 | 251 | 0,98 |
| Água Fria | 1.034 | 1.195 | 1,16 |
| Linha do Tiro | 679 | 1.046 | 1,54 |
| Dois Unidos | 2.298 | 3.914 | 1,70 |
| Média dos 21 bairros |  |  | 2,66 |

Dois Unidos ficou quase na média em 2022 (1,74 contra 1,77). Bomba do Hemetério é o único dos cinco que também fica abaixo na primeira medida.

Isso indica onde investigar, não prova que faltam lonas. O bairro pode ter obras de contenção, outro tipo de moradia ou vistorias repetidas.

## 6. Deslizamentos

![Registros com ocorrência de deslizamento.](resultados/figs/06_deslizamentos.png)

*Registros com ocorrência de deslizamento.*

Foram 1.348 registros em 2022, 159 em 2023 e 44 em 2024. Mais da metade dos de 2022 (727) tem data entre 25 de maio e 4 de junho, então o ano foi marcado por um evento concentrado. O campo de ocorrência também passou de 6,1% para 2,9% de preenchimento, por isso a queda não deve ser lida como tendência.

## 7. O que mudou de 2022 a 2024

![Diferença em registros por serviço.](resultados/figs/08_servicos.png)

*Diferença em registros por serviço.*

O atendimento social cresceu 38%, de 10.093 para 13.958 registros. As vistorias caíram 36%, de 10.770 para 6.878, e o monitoramento caiu 14%. Os dados não mostram se isso é mudança de demanda, de equipe ou de forma de registrar.

## 8. Hipóteses da E1

| Hipótese | Resultado | Evidência |
|---|---|---|
| H1. Mais registros de março a maio | Sustentada | Razões de 2,61, 1,71 e 1,93 |
| H2. Dez bairros reúnem mais da metade | Sustentada | 68,6% dos registros |
| H3. Mais alto risco, mais lonas | Sustentada em volume, incerta em proporção | 0,88 em volume; 0,35 em proporção, com intervalo de −0,05 a 0,65 |
| H4. Deslizamentos caíram | Inconclusiva | 2022 teve um evento concentrado, e o campo ficou menos preenchido |
| H5. A falta do grau varia com o serviço | Sustentada | De 21,4% em monitoramento a 99,9% em lonas |

## 9. Limitações

- O grau de risco falta em 54,4% dos registros e quase só aparece em monitoramento e vistoria.
- O número da casa é mascarado. Não dá para saber se linhas parecidas são o mesmo imóvel. Sem elas, a ordem dos bairros na segunda medida quase não muda (correlação de 0,95).
- A base não traz chuva, população nem obras de contenção.
- O agrupamento por serviço é deste projeto, não da Defesa Civil.
- A regional não tem valor em 2022.

## 10. Recomendações

1. **Preparar lonas e equipes antes de março**, com reforço até junho, quando a fatia de lonas é maior.
2. **Conferir em campo os cinco bairros da seção 5**, começando por Bomba do Hemetério, que fica abaixo da média nas duas medidas.
3. **Registrar o grau de risco também nos atendimentos de lonas.** Hoje ele falta em 99,9% deles, o que impede saber se a lona chegou a quem tem mais risco.
4. **Publicar um dicionário de dados e um código anônimo por imóvel.** Isso permitiria contar moradias, e não só registros, sem expor endereços.

Para a E6, o painel deve usar a segunda medida de lonas e mostrar o preenchimento do grau ao lado dos indicadores de risco.
