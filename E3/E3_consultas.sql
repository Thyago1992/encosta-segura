-- E3 · Integração e consultas · Encosta Segura
-- DuckDB. Rode a partir da raiz do repositório:  duckdb < E3/E3_consultas.sql   ou   python E3/executa_e3.py
-- Os CSVs originais ficam em dados/brutos (fora do Git). Nenhum resultado traz endereço.

-- =============================================================== 1. LEITURA
-- 2022 não traz Regional e tem o endereço em duas colunas: os nomes abaixo já o realinham.
CREATE OR REPLACE TEMP TABLE bruto_2022 AS
SELECT NULL::VARCHAR AS regional, * EXCLUDE (ano_txt, end1, end2) FROM read_csv('dados/brutos/atendimentos-2022.csv',
  auto_detect=false, header=true, delim=';', quote='"', escape='"', columns={
  'ano_txt':'VARCHAR','mes':'VARCHAR','data':'VARCHAR','ocorrencia':'VARCHAR','solicitacao':'VARCHAR','end1':'VARCHAR','end2':'VARCHAR',
  'bairro':'VARCHAR','localidade':'VARCHAR','grau':'VARCHAR','data_acao':'VARCHAR','tipo_acao':'VARCHAR',
  'quantidade':'VARCHAR','altura':'VARCHAR','largura':'VARCHAR','area':'VARCHAR'});

CREATE OR REPLACE TEMP TABLE bruto_2023_2024 AS
SELECT * EXCLUDE (endereco, ano_txt, filename), CASE WHEN filename LIKE '%2023.csv' THEN 2023 ELSE 2024 END AS ano
FROM read_csv(['dados/brutos/atendimentos-2023.csv','dados/brutos/atendimentos-2024.csv'],
  auto_detect=false, header=true, delim=';', quote='"', escape='"', filename=true, columns={
  'regional':'VARCHAR','ano_txt':'VARCHAR','mes':'VARCHAR','data':'VARCHAR','ocorrencia':'VARCHAR','solicitacao':'VARCHAR','endereco':'VARCHAR',
  'bairro':'VARCHAR','localidade':'VARCHAR','grau':'VARCHAR','data_acao':'VARCHAR','tipo_acao':'VARCHAR',
  'quantidade':'VARCHAR','altura':'VARCHAR','largura':'VARCHAR','area':'VARCHAR'});

CREATE OR REPLACE TEMP TABLE bruto AS
SELECT *, 2022 AS ano FROM bruto_2022 UNION ALL BY NAME SELECT * FROM bruto_2023_2024;

-- De-para das grafias (E2). Só entram as linhas com situação 'aplicada'.
CREATE OR REPLACE TEMP TABLE depara AS
SELECT campo, original, padronizado FROM read_csv('E3/depara_grafias.csv', auto_detect=false, header=true, delim=',', quote='"', escape='"',
  columns={'campo':'VARCHAR','original':'VARCHAR','padronizado':'VARCHAR','situacao':'VARCHAR'}) WHERE situacao = 'aplicada';

-- =============================================================== 2. INTEGRAÇÃO
-- Uma linha por registro. Nada é removido. Campo vazio vira NULL.
CREATE OR REPLACE TEMP TABLE atendimentos AS
WITH p AS (
  SELECT b.ano, TRY_CAST(b.data AS DATE) AS data_registro,
    CASE WHEN rg.original IS NOT NULL THEN rg.padronizado ELSE b.regional    END AS regional,
    CASE WHEN ms.original IS NOT NULL THEN ms.padronizado ELSE b.mes         END AS mes_nome,
    CASE WHEN oc.original IS NOT NULL THEN oc.padronizado ELSE b.ocorrencia  END AS ocorrencia,
    CASE WHEN so.original IS NOT NULL THEN so.padronizado ELSE b.solicitacao END AS solicitacao,
    CASE WHEN tp.original IS NOT NULL THEN tp.padronizado ELSE b.tipo_acao   END AS tipo_acao,
    CASE WHEN gr.original IS NOT NULL THEN gr.padronizado ELSE b.grau        END AS grau,
    CASE WHEN ba.original IS NOT NULL THEN ba.padronizado ELSE b.bairro      END AS bairro
  FROM bruto b
  LEFT JOIN depara rg ON rg.campo='regional'    AND rg.original=b.regional
  LEFT JOIN depara ms ON ms.campo='mes'         AND ms.original=b.mes
  LEFT JOIN depara oc ON oc.campo='ocorrencia'  AND oc.original=b.ocorrencia
  LEFT JOIN depara so ON so.campo='solicitacao' AND so.original=b.solicitacao
  LEFT JOIN depara tp ON tp.campo='tipo_acao'   AND tp.original=b.tipo_acao
  LEFT JOIN depara gr ON gr.campo='grau'        AND gr.original=b.grau
  LEFT JOIN depara ba ON ba.campo='bairro'      AND ba.original=b.bairro)
SELECT ano,
  -- Mês da Data; se ela for inválida ou de outro ano, vale o mês escrito
  CASE WHEN year(data_registro) = ano THEN month(data_registro)
       ELSE list_position(['Janeiro','Fevereiro','Março','Abril','Maio','Junho','Julho','Agosto','Setembro','Outubro','Novembro','Dezembro'], mes_nome) END AS mes,
  NULLIF(regional,'') AS regional, NULLIF(bairro,'') AS bairro, NULLIF(ocorrencia,'') AS ocorrencia,
  NULLIF(solicitacao,'') AS solicitacao, NULLIF(tipo_acao,'') AS tipo_acao, NULLIF(grau,'') AS grau,
  coalesce(grau IN ('R3','R4'), false) AS alto_risco, coalesce(solicitacao LIKE '%Lonas%', false) AS lona,
  coalesce(ocorrencia LIKE 'Deslizamentos%', false) AS deslizamento
FROM p;

-- Grão da análise: mês × bairro
CREATE OR REPLACE TEMP VIEW vw_mes_bairro AS
SELECT ano, mes, bairro, count(*) AS registros, count(grau) AS com_grau, count(*) FILTER (alto_risco) AS alto_risco,
  count(*) FILTER (lona) AS lonas, count(*) FILTER (deslizamento) AS deslizamentos
FROM atendimentos GROUP BY ALL;

CREATE OR REPLACE TEMP VIEW vw_bairro AS
SELECT bairro, sum(registros)::INT AS registros, sum(com_grau)::INT AS com_grau, sum(alto_risco)::INT AS alto_risco, sum(lonas)::INT AS lonas
FROM vw_mes_bairro WHERE bairro IS NOT NULL GROUP BY bairro;

-- =============================================================== 3. CONFERÊNCIA COM A E2
CREATE OR REPLACE TEMP VIEW q_conferencia AS
WITH e2(ano, registros, com_grau, alto_risco, lonas, deslizamentos) AS (VALUES
  (2022, 90425, 43407, 25504, 10807, 1348), (2023, 83164, 40860, 26193, 11688, 159), (2024, 80173, 31361, 17803, 8940, 44)),
e3 AS (SELECT ano, count(*) registros, count(grau) com_grau, count(*) FILTER (alto_risco) alto_risco, count(*) FILTER (lona) lonas,
  count(*) FILTER (deslizamento) deslizamentos FROM atendimentos GROUP BY ano),
a AS (UNPIVOT e2 ON COLUMNS(* EXCLUDE ano) INTO NAME medida VALUE valor_e2), b AS (UNPIVOT e3 ON COLUMNS(* EXCLUDE ano) INTO NAME medida VALUE valor_e3)
SELECT ano, medida, valor_e2, valor_e3, CASE WHEN valor_e2 = valor_e3 THEN 'ok' ELSE 'DIVERGE' END AS situacao
FROM a JOIN b USING (ano, medida) ORDER BY medida, ano;

-- =============================================================== 4. PERGUNTAS DA E1
-- (a) Em quais meses o volume cresce?
CREATE OR REPLACE TEMP VIEW q_mes AS
SELECT mes, count(*) FILTER (ano=2022) AS r2022, count(*) FILTER (ano=2023) AS r2023, count(*) FILTER (ano=2024) AS r2024, count(*) AS total
FROM atendimentos GROUP BY mes ORDER BY mes;

-- H1: março a maio contra os outros meses
CREATE OR REPLACE TEMP VIEW q_sazonalidade AS
SELECT ano, round(count(*) FILTER (mes BETWEEN 3 AND 5)/3.0) AS media_mar_mai, round(count(*) FILTER (mes NOT BETWEEN 3 AND 5)/9.0) AS media_outros,
  round((count(*) FILTER (mes BETWEEN 3 AND 5)/3.0) / (count(*) FILTER (mes NOT BETWEEN 3 AND 5)/9.0), 2) AS razao
FROM atendimentos GROUP BY ano ORDER BY ano;

-- (b) Quais bairros concentram registros e alto risco? H2: concentração
CREATE OR REPLACE TEMP VIEW q_bairro AS
SELECT row_number() OVER (ORDER BY registros DESC, bairro) AS posicao, bairro, registros,
  round(100.0*registros/(SELECT count(*) FROM atendimentos), 1) AS pct_total,
  round(100.0*sum(registros) OVER (ORDER BY registros DESC, bairro)/(SELECT count(*) FROM atendimentos), 1) AS pct_acumulado,
  com_grau, alto_risco, round(100.0*alto_risco/nullif(com_grau,0), 1) AS pct_alto_risco
FROM vw_bairro ORDER BY posicao;

-- (c) Bairros com mais alto risco recebem mais lonas? Só bairros com 100 ou mais registros de alto risco.
CREATE OR REPLACE TEMP VIEW q_lonas_risco_bairro AS
SELECT bairro, alto_risco, lonas, rank() OVER (ORDER BY alto_risco DESC) AS posicao_risco, rank() OVER (ORDER BY lonas DESC) AS posicao_lonas,
  round(1.0*lonas/alto_risco, 2) AS lonas_por_alto_risco,
  round(sum(lonas) OVER ()/sum(alto_risco) OVER (), 2) AS media_do_grupo
FROM vw_bairro WHERE alto_risco >= 100 ORDER BY alto_risco DESC;

-- H3: correlação entre bairros, em volume e em proporção (que tira o efeito do tamanho)
CREATE OR REPLACE TEMP VIEW q_correlacao_lonas_risco AS
WITH b AS (SELECT *, rank() OVER (ORDER BY alto_risco) ra, rank() OVER (ORDER BY lonas) rl,
    rank() OVER (ORDER BY 1.0*alto_risco/com_grau) pa, rank() OVER (ORDER BY 1.0*lonas/registros) pl FROM vw_bairro WHERE alto_risco >= 100)
SELECT 'volume: registros R3+R4 x registros de lonas' AS comparacao, count(*) AS bairros, round(corr(alto_risco, lonas), 2) AS pearson, round(corr(ra, rl), 2) AS spearman FROM b
UNION ALL SELECT 'proporção: % alto risco x % de lonas nos registros', count(*), round(corr(1.0*alto_risco/com_grau, 1.0*lonas/registros), 2), round(corr(pa, pl), 2) FROM b;

-- As lonas acompanham os meses de maior volume?
CREATE OR REPLACE TEMP VIEW q_lonas_mes AS
SELECT ano, mes, count(*) AS registros, count(*) FILTER (lona) AS lonas, round(100.0*count(*) FILTER (lona)/count(*), 1) AS pct_lonas
FROM atendimentos GROUP BY ano, mes ORDER BY ano, mes;

-- (d) O que mudou entre 2022 e 2024?
CREATE OR REPLACE TEMP VIEW q_ano AS
SELECT ano, count(*) AS registros, count(grau) AS com_grau, round(100.0*count(grau)/count(*), 1) AS pct_com_grau, count(*) FILTER (alto_risco) AS alto_risco,
  round(100.0*count(*) FILTER (alto_risco)/count(grau), 1) AS pct_alto_risco, count(*) FILTER (lona) AS lonas FROM atendimentos GROUP BY ano ORDER BY ano;

CREATE OR REPLACE TEMP VIEW q_tipo_ano AS
SELECT coalesce(tipo_acao,'(vazio)') AS tipo_acao, count(*) FILTER (ano=2022) AS r2022, count(*) FILTER (ano=2023) AS r2023, count(*) FILTER (ano=2024) AS r2024,
  count(*) FILTER (ano=2024) - count(*) FILTER (ano=2022) AS diferenca_2024_2022
FROM atendimentos GROUP BY 1 HAVING count(*) >= 500 ORDER BY count(*) DESC;

-- H4: deslizamentos, com o preenchimento do campo ao lado
CREATE OR REPLACE TEMP VIEW q_deslizamentos AS
SELECT ano, count(*) FILTER (deslizamento) AS deslizamentos, count(ocorrencia) AS com_ocorrencia, round(100.0*count(ocorrencia)/count(*), 1) AS pct_com_ocorrencia,
  round(100.0*count(*) FILTER (deslizamento)/count(ocorrencia), 1) AS pct_deslizamento_entre_preenchidos FROM atendimentos GROUP BY ano ORDER BY ano;

-- H5: falta do grau por tipo de solicitação
CREATE OR REPLACE TEMP VIEW q_grau_solicitacao AS
SELECT coalesce(solicitacao,'(vazio)') AS solicitacao, count(*) AS registros, count(*)-count(grau) AS sem_grau, round(100.0*(count(*)-count(grau))/count(*), 1) AS pct_sem_grau
FROM atendimentos GROUP BY 1 HAVING count(*) >= 100 ORDER BY registros DESC;

-- Regionais: só 2023 e 2024
CREATE OR REPLACE TEMP VIEW q_regional AS
SELECT regional, count(*) FILTER (ano=2023) AS r2023, count(*) FILTER (ano=2024) AS r2024, count(*) FILTER (alto_risco) AS alto_risco,
  round(100.0*count(*) FILTER (alto_risco)/count(grau), 1) AS pct_alto_risco, count(*) FILTER (lona) AS lonas
FROM atendimentos WHERE ano > 2022 GROUP BY regional ORDER BY r2023+r2024 DESC;

-- =============================================================== 5. RESULTADOS
COPY (FROM q_conferencia) TO 'E3/resultados_csv/E3_q_conferencia.csv' (HEADER);
COPY (FROM q_mes) TO 'E3/resultados_csv/E3_q_mes.csv' (HEADER);
COPY (FROM q_sazonalidade) TO 'E3/resultados_csv/E3_q_sazonalidade.csv' (HEADER);
COPY (FROM q_bairro) TO 'E3/resultados_csv/E3_q_bairro.csv' (HEADER);
COPY (FROM q_lonas_risco_bairro) TO 'E3/resultados_csv/E3_q_lonas_risco_bairro.csv' (HEADER);
COPY (FROM q_correlacao_lonas_risco) TO 'E3/resultados_csv/E3_q_correlacao_lonas_risco.csv' (HEADER);
COPY (FROM q_lonas_mes) TO 'E3/resultados_csv/E3_q_lonas_mes.csv' (HEADER);
COPY (FROM q_ano) TO 'E3/resultados_csv/E3_q_ano.csv' (HEADER);
COPY (FROM q_tipo_ano) TO 'E3/resultados_csv/E3_q_tipo_ano.csv' (HEADER);
COPY (FROM q_deslizamentos) TO 'E3/resultados_csv/E3_q_deslizamentos.csv' (HEADER);
COPY (FROM q_grau_solicitacao) TO 'E3/resultados_csv/E3_q_grau_solicitacao.csv' (HEADER);
COPY (FROM q_regional) TO 'E3/resultados_csv/E3_q_regional.csv' (HEADER);
COPY (FROM vw_mes_bairro ORDER BY ano, mes, bairro NULLS LAST) TO 'E3/resultados_csv/E3_vw_mes_bairro.csv' (HEADER);
