"""Gera E2_exploracao.xlsx a partir dos CSVs em dados/brutos. Uso: python E2/gera_e2.py
Requer pandas e openpyxl. Nenhum endereço vai para a planilha."""
from pathlib import Path
import pandas as pd
from openpyxl import Workbook
from openpyxl.chart import LineChart, Reference
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter as L

RAIZ = Path(__file__).resolve().parents[1]
ANOS = (2022, 2023, 2024)
MESES = "Janeiro Fevereiro Março Abril Maio Junho Julho Agosto Setembro Outubro Novembro Dezembro".split()
COLS = ["Regional", "Ano", "Mês", "Data", "Ocorrencia", "Solicitacao", "Endereco", "Bairro", "Localidade",
        "Grau_de_Risco", "Data_da_Acao", "Tipo_da_Acao", "Quantidade", "Altura", "Largura", "Area_m"]

# ---------------------------------------------------------------- leitura
def carrega():
    partes = []
    for a in ANOS:
        x = pd.read_csv(RAIZ / f"dados/brutos/atendimentos-{a}.csv", sep=";", dtype=str, keep_default_na=False)
        if a == 2022:  # sem Regional e com o endereço em duas colunas
            x.columns = ["Ano", "Mês", "Data", "Ocorrencia", "Solicitacao", "e1", "e2"] + COLS[7:]
            x["Endereco"], x["Regional"] = x.e1 + "," + x.e2, ""
            x = x[COLS]
        partes.append(x.assign(arq=a))
    return pd.concat(partes, ignore_index=True)

def chave(s):
    """Maiúsculas, sem espaços extras e sem os caracteres acentuados (perdidos em 2022)."""
    s = s.str.strip().str.replace(r"\s+", " ", regex=True)
    return s.str.encode("ascii", "ignore").str.decode("ascii").str.upper()

MANUAL = {
    "Solicitacao": {"CAPINAAO": "Capinação", "CAPINAO": "Capinação", "CONCLUSO DE OBRAS": "Conclusão de Obras",
                    "REMOO": "Remoção", "ENTULHOS": "Entulhos", "CORTE DE ARVORE": "Corte de Árvore",
                    "CONTATO TELEFONICO": "Contato Telefônico", "CORTE DE BANANEIRA": "Corte de Bananeira"},
    "Ocorrencia": {"ELEVAO DO NVEL DO RIO": "Elevação do Nível do Rio"},
    "Tipo_da_Acao": {"ORIENTADOS A SAIR DO IMOVEL EM CASO DE CHUVA": "Orientado a Sair do Imovel em Caso de Chuva"},
    "Grau_de_Risco": {"R3 RCC": "R3", "RCC": "(vazio)", "R": "(vazio)", "R$": "(vazio)", "S/R": "(vazio)"},
}
CONFIRMAR = {("Grau_de_Risco", k) for k in MANUAL["Grau_de_Risco"]}
# bairros parecidos: só sugestão, não aplicada nos resumos
SUGESTAO_BAIRRO = {"CASA AMAREAL": "Casa Amarela", "BREJO BEBERIBE": "Brejo de Beberibe",
                   "BREJO GUABIRABA": "Brejo da Guabiraba", "IBURA BAIXO": "Ibura de Baixo",
                   "JD. SAO PAULO": "Jardim Sao Paulo", "BAIRRO NAO CADASTRADO": "(vazio)",
                   "NAO INFORMADO": "(vazio)", "SEM BAIRRO": "(vazio)", "RECIFE": "(vazio)"}

def padroniza(d, col):
    k = chave(d[col]); bruto = d[col].str.strip().str.replace(r"\s+", " ", regex=True)
    ref = pd.DataFrame({"k": k, "v": bruto, "a": d.arq})
    ref = ref[(ref.v != "")]
    ref["p"] = (ref.a > 2022).astype(int)          # 2023/24 mantêm os acentos
    alvo = (ref.groupby(["k", "p", "v"]).size().rename("n").reset_index()
            .sort_values(["p", "n"], ascending=False).drop_duplicates("k").set_index("k").v.to_dict())
    alvo.update(MANUAL.get(col, {}))
    return k.map(alvo).fillna("(vazio)")

d = carrega()
P = {c: padroniza(d, c) for c in ["Regional", "Mês", "Ocorrencia", "Solicitacao", "Bairro", "Grau_de_Risco", "Tipo_da_Acao"]}
P["Mês"] = chave(d["Mês"]).map({chave(pd.Series([m]))[0]: m for m in MESES})
data, acao = (pd.to_datetime(d[c], errors="coerce") for c in ("Data", "Data_da_Acao"))
mes_nome = P["Mês"].map({m: i + 1 for i, m in enumerate(MESES)})
assert mes_nome.notna().all()
fora = data.isna() | (data.dt.year != d.arq)
mes = data.dt.month.where(~fora, mes_nome).astype(int)
q, alt, lar, area = (pd.to_numeric(d[c], errors="coerce") for c in ("Quantidade", "Altura", "Largura", "Area_m"))
lona = P["Solicitacao"].str.contains("Lonas")
g = P["Grau_de_Risco"]

# ---------------------------------------------------------------- bases agregadas
base = pd.DataFrame({"ano": d.arq, "mes": mes, "bairro": P["Bairro"], "registros": 1,
    **{r: (g == r).astype(int) for r in ("R1", "R2", "R3", "R4")}, "sem_grau": (g == "(vazio)").astype(int),
    "lonas": lona.astype(int), "deslizamentos": P["Ocorrencia"].str.contains("Deslizamentos").astype(int),
    "com_ocorrencia": (P["Ocorrencia"] != "(vazio)").astype(int)}).groupby(["ano", "mes", "bairro"], as_index=False).sum()
bsol = (pd.DataFrame({"ano": d.arq, "solicitacao": P["Solicitacao"], "registros": 1, "sem_grau": (g == "(vazio)").astype(int),
        "lona_sem_quantidade": (lona & q.isna()).astype(int)}).groupby(["ano", "solicitacao"], as_index=False).sum())

# ---------------------------------------------------------------- estilo
F = "Arial"; ESC, CLA, LIN = "333333", "F2F2F2", "BFBFBF"
fina = Side(style="thin", color=LIN); wrap = Alignment(wrap_text=True, vertical="top")
wb = Workbook(); wb.remove(wb.active)
def aba(nome, titulo, sub, larg):
    ws = wb.create_sheet(nome); ws.sheet_view.showGridLines = False
    for i, w in enumerate(larg, 1): ws.column_dimensions[L(i)].width = w
    ws["B1"] = titulo; ws["B1"].font = Font(name=F, size=15, bold=True)
    ws["B2"] = sub; ws["B2"].font = Font(name=F, size=10, color="666666")
    return ws
def cab(ws, r, c, vals):
    for i, v in enumerate(vals):
        x = ws.cell(r, c + i, v); x.font = Font(name=F, size=10, bold=True, color="FFFFFF")
        x.fill = PatternFill("solid", fgColor=ESC); x.alignment = Alignment(wrap_text=True, vertical="center", horizontal="left" if i == 0 else "center")
def lin(ws, r, c, vals, fmts=None, bold=False, quebra=False):
    for i, v in enumerate(vals):
        x = ws.cell(r, c + i, v); x.font = Font(name=F, size=10, bold=bold); x.border = Border(bottom=fina)
        if fmts and i < len(fmts) and fmts[i]: x.number_format = fmts[i]
        if quebra: x.alignment = Alignment(wrap_text=True, vertical="top", indent=1 if isinstance(v, str) and i else 0)
        if bold: x.fill = PatternFill("solid", fgColor=CLA)
def sec(ws, r, t, nota=None):
    ws.cell(r, 2, t).font = Font(name=F, size=12, bold=True)
    if nota: ws.cell(r + 1, 2, nota).font = Font(name=F, size=9, italic=True, color="666666")
N, PC, X1 = "#,##0", "0.0%", "0.00"
nb, ns = len(base) + 1, len(bsol) + 1
def B(c): i = L(list(base.columns).index(c) + 1); return f"Base_mes_bairro!${i}$2:${i}${nb}"
def S(c): i = L(list(bsol.columns).index(c) + 1); return f"Base_solicitacao!${i}$2:${i}${ns}"

# ---------------------------------------------------------------- Leia-me
ws = aba("Leia-me", "E2 · Exploração e qualidade dos dados", "Encosta Segura · Defesa Civil do Recife · 2022 a 2024", [3, 24, 100])
cab(ws, 4, 2, ["aba", "o que mostra"])
for i, v in enumerate([
    ("Mapa_colunas", "As 16 colunas: tipo, exemplo, valores distintos, vazios por ano e papel na análise."),
    ("Resumos", "Fórmulas sobre as bases agregadas: visão por ano, mês, bairro e tipo de solicitação."),
    ("Problemas_qualidade", "Problemas encontrados, com impacto, linhas afetadas por ano e tratamento proposto para a E4."),
    ("Grafias", "De-para de cada grafia divergente para a forma padronizada."),
    ("Base_mes_bairro", "Contagens por ano, mês e bairro. Alimenta os Resumos."),
    ("Base_solicitacao", "Contagens por ano e tipo de solicitação. Alimenta os Resumos.")]): lin(ws, 5 + i, 2, v, quebra=True)
sec(ws, 13, "Como os números foram feitos")
for i, t in enumerate([
    "Fonte: Registro de Atendimentos da Defesa Civil, Portal de Dados Abertos da Prefeitura do Recife (licença ODbL).",
    "O arquivo de 2022 foi realinhado antes de qualquer contagem. Os CSVs originais não foram alterados.",
    "Nenhuma linha foi removida: os totais batem com os arquivos originais.",
    "Ano = ano do arquivo. Mês = mês da coluna Data; quando a Data é inválida ou de outro ano, vale a coluna Mês.",
    "Nos Resumos, as grafias já estão padronizadas, menos os bairros marcados como 'confirmar' na aba Grafias.",
    "Um registro é um atendimento, não um imóvel nem uma pessoa.",
    "Endereços não entram nesta planilha. Para refazer: python E2/gera_e2.py."]):
    c = ws.cell(14 + i, 2, "• " + t); c.font = Font(name=F, size=10); ws.merge_cells(start_row=14 + i, end_row=14 + i, start_column=2, end_column=3)

# ---------------------------------------------------------------- Mapa
ws = aba("Mapa_colunas", "Mapa de colunas", "Vazios medidos nos CSVs, depois de realinhar 2022 e antes de qualquer limpeza.", [3, 17, 12, 30, 12, 12, 12, 12, 62])
cab(ws, 4, 2, ["coluna", "tipo", "exemplo", "valores distintos", "vazios 2022", "vazios 2023", "vazios 2024", "papel / observação"])
info = {"Regional": ("texto", "Região administrativa. Sem valor em todo o ano de 2022."), "Ano": ("número", "Ano do registro."),
 "Mês": ("texto", "Nome do mês, com várias grafias."), "Data": ("data", "Data do registro. Define a época na análise."),
 "Ocorrencia": ("texto", "O que aconteceu. Quase sempre vazia: usar só como apoio."),
 "Solicitacao": ("texto", "Serviço pedido. Identifica lonas, vistorias e monitoramento."),
 "Endereco": ("texto", "Rua, com o número trocado por símbolos. Não identifica o imóvel."),
 "Bairro": ("texto", "Chave geográfica principal."), "Localidade": ("texto", "Subdivisão do bairro. 'Sem Localidade' equivale a vazio."),
 "Grau_de_Risco": ("texto", "R1 a R4. O portal não traz a definição; a leitura adotada é de R1 (menor) a R4 (maior)."),
 "Data_da_Acao": ("data", "Data da ação. Quase sempre igual à Data."), "Tipo_da_Acao": ("texto", "Ação realizada. Complementa a Solicitacao."),
 "Quantidade": ("número", "Usada quase só em lonas, roçagem e capinação."), "Altura": ("número", "Medida da lona. Unidade não informada."),
 "Largura": ("número", "Medida da lona. Unidade não informada."), "Area_m": ("número", "Quantidade × Altura × Largura. Zero quando falta medida.")}
for i, c in enumerate(COLS):
    v = d[c]; ex = "(rua omitida)" if c == "Endereco" else v[(v != "") & (d.arq == 2023)].iloc[0]
    lin(ws, 5 + i, 2, [c, info[c][0], ex, v[v != ""].nunique()] + [float(((v == "") & (d.arq == a)).sum() / (d.arq == a).sum()) for a in ANOS] + [info[c][1]],
        [None, None, None, N, PC, PC, PC], quebra=True)
    for k in range(3):
        if ws.cell(5 + i, 6 + k).value > .5: ws.cell(5 + i, 6 + k).fill = PatternFill("solid", fgColor="D9D9D9")
ws.cell(22, 2, "Em cinza: mais da metade dos valores vazia.").font = Font(name=F, size=9, italic=True, color="666666")
ws.freeze_panes = "C5"

# ---------------------------------------------------------------- Resumos
ws = aba("Resumos", "Resumos", "Fórmulas sobre Base_mes_bairro e Base_solicitacao.", [3, 34] + [13] * 10)
sec(ws, 4, "1. Visão por ano"); cab(ws, 5, 2, ["indicador", *ANOS, "total"])
def linha_ano(r, nome, num, den=None, fmt=N):
    f = lambda cs, a: "+".join(f"SUMIFS({B(c)},{B('ano')},{a})" if a else f"SUM({B(c)})" for c in cs)
    vs = [f"=({f(num, L(3 + i) + '$5')})" + (f"/({f(den, L(3 + i) + '$5')})" if den else "") for i in range(3)]
    vs.append(f"=({f(num, None)})" + (f"/({f(den, None)})" if den else "")); lin(ws, r, 2, [nome] + vs, [None] + [fmt] * 4)
linha_ano(6, "Registros", ["registros"]); linha_ano(7, "Registros com grau preenchido", ["R1", "R2", "R3", "R4"])
linha_ano(8, "Preenchimento do grau", ["R1", "R2", "R3", "R4"], ["registros"], PC)
linha_ano(9, "Alto risco (R3 + R4)", ["R3", "R4"]); linha_ano(10, "Alto risco ÷ grau preenchido", ["R3", "R4"], ["R1", "R2", "R3", "R4"], PC)
linha_ano(11, "Lonas (colocação + reposição)", ["lonas"]); linha_ano(12, "Deslizamentos registrados", ["deslizamentos"])
linha_ano(13, "Preenchimento da ocorrência", ["com_ocorrencia"], ["registros"], PC)
sec(ws, 16, "2. Registros por mês"); cab(ws, 17, 2, ["mês", *ANOS, "total"])
for i, m in enumerate(MESES):
    r = 18 + i; lin(ws, r, 2, [m] + [f"=SUMIFS({B('registros')},{B('ano')},{L(3+k)}$17,{B('mes')},{i+1})" for k in range(3)] + [f"=SUM(C{r}:E{r})"], [None] + [N] * 4)
lin(ws, 30, 2, ["Total"] + [f"=SUM({L(c)}18:{L(c)}29)" for c in range(3, 7)], [None] + [N] * 4, bold=True)
lin(ws, 31, 2, ["Média mensal, março a maio"] + [f"=AVERAGE({L(c)}20:{L(c)}22)" for c in range(3, 7)], [None] + [N] * 4)
lin(ws, 32, 2, ["Média mensal, outros meses"] + [f"=(SUM({L(c)}18:{L(c)}19)+SUM({L(c)}23:{L(c)}29))/9" for c in range(3, 7)], [None] + [N] * 4)
lin(ws, 33, 2, ["Março a maio ÷ outros meses"] + [f"={L(c)}31/{L(c)}32" for c in range(3, 7)], [None] + [X1] * 4)
ch = LineChart(); ch.title = "Registros por mês"; ch.height, ch.width = 8.6, 15.5; ch.roundedCorners = False
ch.add_data(Reference(ws, min_col=3, max_col=5, min_row=17, max_row=29), titles_from_data=True); ch.set_categories(Reference(ws, min_col=2, min_row=18, max_row=29))
for s, (cor, dash) in zip(ch.series, [("000000", "solid"), ("595959", "sysDash"), ("A6A6A6", "solid")]):
    s.graphicalProperties.line.solidFill = cor; s.graphicalProperties.line.dashStyle = dash; s.graphicalProperties.line.width = 28000; s.smooth = False
ch.legend.position = "b"; ch.legend.overlay = False; ch.title.overlay = False; ch.x_axis.delete = ch.y_axis.delete = False; ch.y_axis.numFmt = "#,##0"; ch.y_axis.number_format = "#,##0"
ws.add_chart(ch, "H16")
top = base.groupby("bairro").registros.sum().drop("(vazio)").sort_values(ascending=False).head(15).index
sec(ws, 36, "3. Quinze bairros com mais registros", "Lonas por alto risco = registros de lonas ÷ registros R3 + R4. Compara volumes, não moradias protegidas.")
cab(ws, 38, 2, ["bairro", *ANOS, "total", "% do total", "% acumulado", "R3 + R4", "alto risco ÷ grau preenchido", "lonas", "lonas por alto risco"]); ws.row_dimensions[38].height = 42
for i, b in enumerate(top):
    r = 39 + i; sb = lambda c: f"SUMIFS({B(c)},{B('bairro')},$B{r})"
    lin(ws, r, 2, [b] + [f"=SUMIFS({B('registros')},{B('ano')},{L(3+k)}$38,{B('bairro')},$B{r})" for k in range(3)] +
        [f"=SUM(C{r}:E{r})", f"=F{r}/$F$6", f"=SUM(G$39:G{r})", f"={sb('R3')}+{sb('R4')}", f"=IF(I{r}=0,0,I{r}/({sb('R1')}+{sb('R2')}+I{r}))", f"={sb('lonas')}", f"=IF(I{r}=0,0,K{r}/I{r})"],
        [None, N, N, N, N, PC, PC, N, PC, N, X1])
sol = bsol.groupby("solicitacao").registros.sum().sort_values(ascending=False).head(10).index
sec(ws, 57, "4. Tipo de solicitação e falta do grau de risco"); cab(ws, 58, 2, ["solicitação", *ANOS, "total", "sem grau", "% sem grau"])
for i, s in enumerate(sol):
    r = 59 + i; lin(ws, r, 2, [s] + [f"=SUMIFS({S('registros')},{S('ano')},{L(3+k)}$58,{S('solicitacao')},$B{r})" for k in range(3)] +
        [f"=SUM(C{r}:E{r})", f"=SUMIFS({S('sem_grau')},{S('solicitacao')},$B{r})", f"=G{r}/F{r}"], [None, N, N, N, N, N, PC])

# ---------------------------------------------------------------- Problemas
rua = d.Endereco.str.replace('"', "", regex=False).str.strip().str.rsplit(",", n=1).str[0].str.strip()
sem = d.drop(columns=["Endereco"]).assign(rua=rua)
def pa(m): return [int((m & (d.arq == a)).sum()) for a in ANOS]
def variantes(c): return (d[c].str.strip() != P[c]) & (d[c].str.strip() != "")
dias = (acao - data).dt.days
prob = [
 ("Alto", "Regional", "Coluna sem valor em 2022.", pa(d.Regional == ""), "Deixar vazia. Análise por regional só com 2023 e 2024."),
 ("Alto", "Várias", "2022 com colunas fora do lugar: falta a Regional e o endereço ocupa duas colunas.", pa(d.arq == 2022), "Realinhar na leitura. Já feito nesta E2."),
 ("Alto", "Grau_de_Risco", "Grau de risco vazio.", pa(d.Grau_de_Risco == ""), "Não preencher. Calcular alto risco só sobre os preenchidos e mostrar a cobertura."),
 ("Alto", "Grau_de_Risco", "Registros de lonas sem grau de risco.", pa(lona & (g == "(vazio)")), "Comparar lonas e risco por bairro, nunca linha a linha."),
 ("Alto", "Ocorrencia", "Ocorrência vazia.", pa(d.Ocorrencia == ""), "Usar só como apoio. Mostrar o preenchimento ao lado de qualquer tendência."),
 ("Alto", "Endereco", "Linhas idênticas a outra, mas o número da casa está mascarado. Os 19 símbolos da máscara têm frequência quase igual e não parecem identificar o imóvel.", pa(d.groupby("arq")[COLS].transform(lambda s: s).assign(arq=d.arq).duplicated()), "Não remover: podem ser casas vizinhas atendidas no mesmo dia. Marcar com um indicador."),
 ("Médio", "Endereco", "Linhas iguais a outra quando a máscara é ignorada. Mostra o tamanho da dúvida do item anterior.", pa(sem.duplicated()), "Contar registros, não imóveis. Declarar o limite nos resultados."),
 ("Médio", "Solicitacao", "Solicitação vazia. A maior parte tem Tipo_da_Acao preenchido.", pa(d.Solicitacao == ""), "Manter e classificar pelo Tipo_da_Acao."),
 ("Médio", "Solicitacao, Tipo_da_Acao, Ocorrencia", "Os três campos vazios: não se sabe o que foi feito.", pa((d.Solicitacao == "") & (d.Tipo_da_Acao == "") & (d.Ocorrencia == "")), "Marcar como 'não informado'."),
 ("Médio", "Solicitacao", "Grafia diferente do padrão (acento perdido, maiúsculas).", pa(variantes("Solicitacao")), "Aplicar o de-para da aba Grafias."),
 ("Médio", "Ocorrencia", "Grafia diferente do padrão.", pa(variantes("Ocorrencia")), "Aplicar o de-para da aba Grafias."),
 ("Médio", "Tipo_da_Acao", "Grafia diferente do padrão.", pa(variantes("Tipo_da_Acao")), "Aplicar o de-para da aba Grafias."),
 ("Médio", "Bairro", "Espaço sobrando ou grafia diferente do padrão.", pa((d.Bairro != P["Bairro"]) & (d.Bairro.str.strip() != "")), "Limpar espaços e aplicar o de-para."),
 ("Médio", "Bairro", "Bairros que parecem repetidos ou genéricos (ex.: Casa Amareal, Jd. Sao Paulo, Recife).", pa(chave(d.Bairro).isin(SUGESTAO_BAIRRO)), "Confirmar as sugestões da aba Grafias antes de juntar."),
 ("Médio", "Localidade", "'Sem Localidade'.", pa(chave(d.Localidade) == "SEM LOCALIDADE"), "Tratar como vazio. Usar Bairro como chave."),
 ("Médio", "Quantidade, Altura, Largura", "Quantidade, altura e largura preenchidas só em parte.", pa((q.notna().astype(int) + alt.notna() + lar.notna()).isin([1, 2])), "Conferir com o tipo de ação. Não calcular área nesses casos."),
 ("Baixo", "Solicitacao, Quantidade", "Lonas sem quantidade.", pa(lona & q.isna()), "Contar o registro e deixar a quantidade vazia."),
 ("Baixo", "Largura", "Largura acima de 100. Nos casos mais comuns, a altura é 1 e a largura parece trazer a área.", pa(lar > 100), "Usar Area_m. Não calcular médias de largura."),
 ("Baixo", "Mês", "Grafia diferente do padrão.", pa((d["Mês"] != P["Mês"])), "Recriar o mês a partir da Data."),
 ("Baixo", "Mês, Data", "Mês escrito não bate com o mês da Data.", pa(data.notna() & (mes_nome != data.dt.month)), "Usar a Data, salvo quando ela é de outro ano."),
 ("Baixo", "Data", "Data inválida ou de ano diferente do arquivo.", pa(fora), "Usar a coluna Mês e o ano do arquivo."),
 ("Baixo", "Data_da_Acao", "Ação com data anterior ao registro.", pa(dias < 0), "Usar só a Data na análise de época."),
 ("Baixo", "Data_da_Acao", "Data da ação vazia ou inválida.", pa(acao.isna()), "Deixar vazia."),
 ("Baixo", "Grau_de_Risco", "Códigos sem definição: R3 RCC, RCC, R, R$ e S/R.", pa(chave(d.Grau_de_Risco).isin(MANUAL["Grau_de_Risco"])), "R3 RCC como R3 e os demais como vazio, até confirmar."),
]
ws = aba("Problemas_qualidade", "Problemas de qualidade", "Linhas afetadas, medidas nos CSVs. Uma linha pode ter mais de um problema.", [3, 5, 10, 22, 52, 11, 11, 11, 11, 10, 52])
cab(ws, 4, 2, ["impacto", "", "problemas"]); p0, p1 = 12, 11 + len(prob)
for i, k in enumerate(["Alto", "Médio", "Baixo"]): lin(ws, 5 + i, 2, [k, None, f'=COUNTIFS($C${p0}:$C${p1},B{5+i})'])
lin(ws, 8, 2, ["Total", None, "=SUM(D5:D7)"], bold=True)
for r in range(4, 9): ws.cell(r, 4).alignment = Alignment(horizontal="left"); ws.merge_cells(start_row=r, end_row=r, start_column=2, end_column=3)
cab(ws, 11, 2, ["nº", "impacto", "coluna", "problema", *ANOS, "total", "% das linhas", "tratamento proposto (E4)"])
for i, (im, co, pr, v, tr) in enumerate(prob):
    r = p0 + i; lin(ws, r, 2, [i + 1, im, co, pr, *v, f"=SUM(F{r}:H{r})", f"=I{r}/Resumos!$F$6", tr], [None] * 4 + [N] * 4 + [PC], quebra=True)
    ws.row_dimensions[r].height = 14 * max(1, -(-len(pr) // 48), -(-len(tr) // 48), -(-len(co) // 20)) + 3
    if im == "Alto": ws.cell(r, 3).font = Font(name=F, size=10, bold=True)
ws.freeze_panes = "A12"; ws.auto_filter.ref = f"B11:K{p1}"

# ---------------------------------------------------------------- Grafias
ws = aba("Grafias", "Grafias divergentes", "Colchetes mostram espaços sobrando. 'confirmar' = sugestão ainda não aplicada ou código sem definição.", [3, 16, 52, 48, 11, 11, 11, 11, 13])
cab(ws, 4, 2, ["coluna", "como está no arquivo", "forma padronizada", *ANOS, "total", "situação"]); r = 5
for c in ["Regional", "Mês", "Ocorrencia", "Solicitacao", "Tipo_da_Acao", "Grau_de_Risco", "Bairro"]:
    t = pd.DataFrame({"v": d[c], "p": P[c], "k": chave(d[c]), "a": d.arq})
    t["conf"] = [(c, k) in CONFIRMAR or (c == "Bairro" and k in SUGESTAO_BAIRRO) for k in t.k]
    if c == "Bairro": t["p"] = t.k.map(SUGESTAO_BAIRRO).fillna(t.p)
    t = t[(t.v.str.strip() != "") & ((t.v != t.p) | t.conf)]
    pv = t.groupby(["v", "p", "conf", "a"]).size().unstack("a", fill_value=0).reindex(columns=ANOS, fill_value=0)
    for (v, p, cf), n in pv.assign(t=pv.sum(axis=1)).sort_values("t", ascending=False).drop(columns="t").iterrows():
        lin(ws, r, 2, [c, f"[{v}]" if v != v.strip() else v, p, *map(int, n), f"=SUM(E{r}:G{r})", "confirmar" if cf else "segura"], [None] * 3 + [N] * 4); r += 1
ws.freeze_panes = "A5"; ws.auto_filter.ref = f"B4:I{r-1}"

# ---------------------------------------------------------------- bases
for nome, t, larg in (("Base_mes_bairro", base, [8, 8, 28] + [13] * 9), ("Base_solicitacao", bsol, [8, 44, 12, 12, 20])):
    ws = wb.create_sheet(nome); cab(ws, 1, 1, list(t.columns)); fonte = Font(name=F, size=10)
    for row in t.itertuples(index=False): ws.append([v.item() if hasattr(v, "item") else v for v in row])
    for row in ws.iter_rows(min_row=2):
        for x in row: x.font = fonte
    for i, w in enumerate(larg, 1): ws.column_dimensions[L(i)].width = w
    ws.freeze_panes = "A2"; ws.auto_filter.ref = ws.dimensions
for ws in wb:
    ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0; ws.sheet_properties.pageSetUpPr.fitToPage = True
assert base.registros.sum() == bsol.registros.sum() == len(d)
wb.save(RAIZ / "E2/E2_exploracao.xlsx"); print("ok", len(d), "registros")
