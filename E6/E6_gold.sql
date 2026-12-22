-- E6 · Camada Gold (modelo estrela) · Encosta Segura
-- DuckDB, a partir da raiz do repositório:  duckdb < E6/E6_gold.sql
-- Lê dados/tratados/base_tratada.csv (E4) e grava as 5 tabelas em E6/dados_gold.

CREATE OR REPLACE TEMP TABLE t AS
SELECT ano, mes, bairro, servico, grau_risco, lona, deslizamento, ocorrencia, bairro_a_confirmar
FROM read_csv('dados/tratados/base_tratada.csv', sample_size=-1);

-- Nomes com acento, só para exibição
CREATE OR REPLACE TEMP TABLE acentos(sem, com) AS VALUES
 ('Agua Fria','Água Fria'),('Alto Jose Bonifacio','Alto José Bonifácio'),('Alto Jose do Pinho','Alto José do Pinho'),('Alto do Maracana','Alto do Maracanã'),
 ('Bairro Nao Cadastrado','Bairro não cadastrado'),('Sem Bairro','Sem bairro (origem)'),('Bomba do Hemeterio','Bomba do Hemetério'),('Brasilia Teimosa','Brasília Teimosa'),('Cacote','Caçote'),('Caxanga','Caxangá'),
 ('Chao de Estrelas','Chão de Estrelas'),('Cidade Operaria','Cidade Operária'),('Cidade Universitaria','Cidade Universitária'),('Corrego da Bica','Córrego da Bica'),
 ('Corrego da Fortuna','Córrego da Fortuna'),('Corrego da Padaria','Córrego da Padaria'),('Corrego do Carroceiro','Córrego do Carroceiro'),('Corrego do Fernandinho','Córrego do Fernandinho'),
 ('Corrego do Jenipapo','Córrego do Jenipapo'),('Corrego do Joaquim','Córrego do Joaquim'),('Corrego do Marreco','Córrego do Marreco'),('Dois Irmaos','Dois Irmãos'),('Estancia','Estância'),
 ('Fundao','Fundão'),('Gracas','Graças'),('Hipodromo','Hipódromo'),('Jardim Sao Paulo','Jardim São Paulo'),('Jd. Sao Paulo','Jd. São Paulo'),('Jiquia','Jiquiá'),('Jordao','Jordão'),
 ('Morro da Conceicao','Morro da Conceição'),('Poco da Panela','Poço da Panela'),('Santo Antonio','Santo Antônio'),('Sao Jose','São José'),('Sitio dos Pintos','Sítio dos Pintos'),
 ('Sitio Sao Bras','Sítio São Brás'),('Tejipio','Tejipió'),('Torreao','Torreão'),('Torroes','Torrões'),('Toto','Totó'),('Tres Carneiros','Três Carneiros'),('Tres Morros','Três Morros'),
 ('Varzea','Várzea'),('Vila das Criancas','Vila das Crianças');

-- =============================================================== DIMENSÕES
CREATE OR REPLACE TEMP TABLE dim_tempo AS
WITH m(mes_num, mes_abrev, mes_nome) AS (VALUES (1,'jan','Janeiro'),(2,'fev','Fevereiro'),(3,'mar','Março'),(4,'abr','Abril'),(5,'mai','Maio'),(6,'jun','Junho'),
  (7,'jul','Julho'),(8,'ago','Agosto'),(9,'set','Setembro'),(10,'out','Outubro'),(11,'nov','Novembro'),(12,'dez','Dezembro'))
SELECT a.ano*100 + mes_num AS id_mes, make_date(a.ano::INT, mes_num, 1) AS data, a.ano AS ano, mes_num, mes_abrev, mes_nome, mes_abrev || '/' || right(a.ano::VARCHAR, 2) AS mes_rotulo,
  (mes_num + 2) // 3 AS trimestre, CASE WHEN mes_num BETWEEN 3 AND 5 THEN 'Março a maio' ELSE 'Outros meses' END AS periodo
FROM (VALUES (2022),(2023),(2024)) a(ano), m ORDER BY id_mes;

-- comparavel = Sim: pelo menos 100 registros e 100 vistorias de alto risco (critério da E5)
CREATE OR REPLACE TEMP TABLE dim_bairro AS
WITH b AS (SELECT bairro, count(*) n, count(*) FILTER (grau_risco IN ('R3','R4')) ar, count(*) FILTER (grau_risco IN ('R3','R4') AND servico='Vistoria') v,
    max(bairro_a_confirmar) c FROM t WHERE bairro IS NOT NULL GROUP BY bairro),
 o AS (SELECT row_number() OVER (ORDER BY n DESC, bairro) AS posicao, * FROM b)
SELECT posicao AS id_bairro, coalesce(com, bairro) AS bairro, bairro AS bairro_origem, posicao, CASE WHEN posicao <= 10 THEN 'Dez maiores' ELSE 'Demais bairros' END AS grupo,
  CASE WHEN ar >= 100 AND v >= 100 THEN 'Sim' ELSE 'Não' END AS comparavel, CASE WHEN c = 1 THEN 'Sim' ELSE 'Não' END AS nome_a_confirmar
FROM o LEFT JOIN acentos ON sem = bairro
UNION ALL SELECT 0, 'Sem bairro', '', 999, 'Sem bairro', 'Não', 'Não' ORDER BY id_bairro;

CREATE OR REPLACE TEMP TABLE dim_servico AS
SELECT row_number() OVER (ORDER BY CASE servico WHEN 'Outros' THEN 1 WHEN 'Não informado' THEN 2 ELSE 0 END, count(*) DESC) AS id_servico, servico FROM t GROUP BY servico ORDER BY 1;

CREATE OR REPLACE TEMP TABLE dim_grau(id_grau, grau, alto_risco, classe) AS VALUES
 (0,'Sem grau',0,'Sem grau'),(1,'R1',0,'R1 e R2'),(2,'R2',0,'R1 e R2'),(3,'R3',1,'Alto risco (R3 e R4)'),(4,'R4',1,'Alto risco (R3 e R4)');

-- =============================================================== FATO
-- Grão: mês × bairro × serviço × grau
CREATE OR REPLACE TEMP TABLE fato_atendimentos AS
SELECT t.ano*100 + t.mes AS id_mes, coalesce(b.id_bairro, 0) AS id_bairro, s.id_servico, coalesce(g.id_grau, 0) AS id_grau,
  count(*) AS registros, sum(lona)::INT AS lonas, sum(deslizamento)::INT AS deslizamentos, count(ocorrencia) AS com_ocorrencia
FROM t LEFT JOIN dim_bairro b ON b.bairro_origem = t.bairro JOIN dim_servico s USING (servico) LEFT JOIN dim_grau g ON g.grau = t.grau_risco
GROUP BY ALL ORDER BY 1,2,3,4;

-- =============================================================== CONFERÊNCIA (totais da E3 e da E5)
CREATE OR REPLACE TEMP VIEW conferencia AS
WITH f AS (SELECT * FROM fato_atendimentos JOIN dim_tempo USING (id_mes) JOIN dim_bairro USING (id_bairro) JOIN dim_servico USING (id_servico) JOIN dim_grau USING (id_grau)),
c(medida, esperado, obtido) AS (
  SELECT 'Registros', 253762, sum(registros) FROM f UNION ALL SELECT 'Registros 2022', 90425, sum(registros) FROM f WHERE ano=2022
  UNION ALL SELECT 'Registros 2023', 83164, sum(registros) FROM f WHERE ano=2023 UNION ALL SELECT 'Registros 2024', 80173, sum(registros) FROM f WHERE ano=2024
  UNION ALL SELECT 'Registros com grau', 115628, sum(registros) FROM f WHERE id_grau>0 UNION ALL SELECT 'Alto risco', 69500, sum(registros) FROM f WHERE alto_risco=1
  UNION ALL SELECT 'Lonas', 31435, sum(lonas) FROM f UNION ALL SELECT 'Deslizamentos', 1551, sum(deslizamentos) FROM f
  UNION ALL SELECT 'Registros com ocorrência', 11785, sum(com_ocorrencia) FROM f UNION ALL SELECT 'Dez maiores bairros', 174007, sum(registros) FROM f WHERE grupo='Dez maiores'
  UNION ALL SELECT 'Bairros comparáveis', 21, count(*) FROM dim_bairro WHERE comparavel='Sim'
  UNION ALL SELECT 'Lonas por vistoria de alto risco × 100 (comparáveis)', 266, round(100.0*sum(lonas)/sum(registros) FILTER (servico='Vistoria' AND alto_risco=1)) FROM f WHERE comparavel='Sim')
SELECT *, CASE WHEN esperado = obtido THEN 'ok' ELSE 'DIVERGE' END AS situacao FROM c;
FROM conferencia;

COPY dim_tempo TO 'E6/dados_gold/dim_tempo.csv' (HEADER);
COPY (SELECT * EXCLUDE bairro_origem FROM dim_bairro) TO 'E6/dados_gold/dim_bairro.csv' (HEADER);
COPY dim_servico TO 'E6/dados_gold/dim_servico.csv' (HEADER);
COPY dim_grau TO 'E6/dados_gold/dim_grau.csv' (HEADER);
COPY fato_atendimentos TO 'E6/dados_gold/fato_atendimentos.csv' (HEADER);
