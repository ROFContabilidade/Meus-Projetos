"""Crédito de CBS/IBS nota a nota a partir dos relatórios de entradas do Domínio.

Uso:
  python3 credito_entradas.py --entradas <pasta com MM.xlsx> --grupos <grupos.json> --saida <pasta>
        [--meses-ano 12] [--cache-cnpj <pasta>]

<pasta com MM.xlsx>: um xlsx por mês (nome = mês, ex. 01.xlsx). Lê a aba "Entradas" (Relatório/Acompanhamento
de entradas do Domínio, com ou sem coluna de CNPJ) ou "Todas as notas" (planilha de conferência), e usa a aba
"download_excel" (NF-e sincronizadas) para achar o CNPJ pela chave.
<grupos.json>: ver modelos/grupos_acumuladores_exemplo.json (acumulador -> grupo; exclusões; CNAEs com redução).
--cnpjs: JSON {fornecedor: CNPJ} (cadastro de fornecedores do Domínio) para quem o relatório não traz CNPJ.
Saída: notas.json, credito.json e Creditos_CBS_IBS.xlsx (resumo por regime, por grupo e por fornecedor).
"""
import argparse, datetime, glob, json, os, re, subprocess
from collections import defaultdict

import openpyxl
from openpyxl.styles import Alignment, Font, PatternFill

R = json.load(open(os.path.join(os.path.dirname(__file__), "..", "references", "regras.json")))
CHEIA = R["cbs"]["aliquota"] + R["ibs"]["aliquota"]


def num(x):
    try:
        return float(x or 0)
    except (TypeError, ValueError):
        return 0.0


def nome(s):
    return re.sub(r"\s*\(\d+\)\s*$", "", str(s or "")).strip().upper()


def so_dig(s):
    return re.sub(r"\D", "", str(s or ""))


def ler_mes(arq, mes):
    wb = openpyxl.load_workbook(arq, read_only=True, data_only=True)
    notas, chaves = [], {}
    if "download_excel" in wb.sheetnames:
        for r in wb["download_excel"].iter_rows(values_only=True):
            ch = [x.strip() for x in r if isinstance(x, str) and re.fullmatch(r"\d{44}", x.strip())]
            txt = [x for x in r if isinstance(x, str) and len(x) > 3 and not x.strip().isdigit() and "/" not in x]
            if ch and txt:
                chaves.setdefault(nome(txt[-2] if len(txt) > 2 else txt[-1]), ch[0][6:20])
    if "Serviços tomados" in wb.sheetnames:
        H = None
        for r in wb["Serviços tomados"].iter_rows(values_only=True):
            if H is None:
                if r and r[0] == "Situação":
                    H = {x: i for i, x in enumerate(r) if x}
                continue
            if r[H["Participante"]] and r[H["CNPJ"]]:
                chaves.setdefault(nome(r[H["Participante"]]), so_dig(r[H["CNPJ"]]))
    if "Todas as notas" in wb.sheetnames:
        H = None
        for r in wb["Todas as notas"].iter_rows(values_only=True):
            if H is None:
                if r and r[0] == "Situação":
                    H = {x: i for i, x in enumerate(r) if x}
                continue
            if not r[H["Participante"]] or "ancel" in str(r[H["Situação"]] or ""):
                continue
            notas.append(dict(mes=mes, nota=r[H["Número"]], forn=nome(r[H["Participante"]]), cnpj=so_dig(r[H["CNPJ"]]),
                              cfop=r[H["CFOP"]], ac=str(r[H["Acumulador"]] or "").strip(), vc=num(r[H["Valor contábil"]]),
                              icms=num(r[H["ICMS"]]), ipi=num(r[H["IPI"]])))
        return notas, chaves
    ws = wb["Entradas"]
    H, cur = None, None
    for r in ws.iter_rows(values_only=True):
        if H is None:
            if "Fornecedor" in r:
                H = {}
                for i, x in enumerate(r):
                    if x is not None and x not in H:
                        H[x] = i
            continue
        dcol = H.get("Data Emissão", H.get("Data", H.get("Data Entrada")))
        d = r[dcol] if dcol is not None else None
        if isinstance(r[H["Código"]], int) and isinstance(d, datetime.datetime):
            cur = dict(mes=mes, nota=r[H["Nota"]], forn=nome(r[H["Fornecedor"]]),
                       cnpj=so_dig(r[H["CNPJ/CPF/CEI/CAEPF"]]) if "CNPJ/CPF/CEI/CAEPF" in H else "",
                       cfop=r[H["CFOP"]], ac=str(r[H["AC."]] or "").strip(), vc=num(r[H["Valor Contábil"]]),
                       icms=0.0, ipi=num(r[H["IPI"]]) if "IPI" in H else 0.0)
            if str(r[H["Tipo"]]).strip() == "ICMS":
                cur["icms"] = num(r[H["Valor"]])
            notas.append(cur)
        elif cur and "IPI" not in H and str(r[H["Tipo"]] or "").strip() == "IPI":
            cur["ipi"] = num(r[H["Valor"]])
    return notas, chaves


def regime(cnpj, cache):
    os.makedirs(cache, exist_ok=True)
    f = os.path.join(cache, cnpj + ".json")
    if not os.path.exists(f) or os.path.getsize(f) < 50:
        subprocess.run(["curl", "-s", "-m", "30", "--retry", "3", "https://minhareceita.org/" + cnpj, "-o", f])
    try:
        d = json.load(open(f))
    except Exception:
        return None
    if not d.get("razao_social"):
        return None
    return dict(nome=d["razao_social"], simples=bool(d.get("opcao_pelo_simples")), mei=bool(d.get("opcao_pelo_mei")),
                cnae=str(d.get("cnae_fiscal") or ""))


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--entradas", required=True); a.add_argument("--grupos", required=True)
    a.add_argument("--saida", required=True); a.add_argument("--meses-ano", type=float, default=12)
    a.add_argument("--cache-cnpj")
    a.add_argument("--cnpjs", help="JSON {nome do fornecedor: CNPJ} para quem o relatório não traz CNPJ")
    o = a.parse_args()
    G = json.load(open(o.grupos))
    os.makedirs(o.saida, exist_ok=True)
    cache = o.cache_cnpj or os.path.join(o.saida, "cnpj")
    notas, mapa = [], {}
    for arq in sorted(glob.glob(os.path.join(o.entradas, "*.xlsx"))):
        n, ch = ler_mes(arq, os.path.basename(arq)[:-5])
        notas += n; mapa.update(ch)
    for n in notas:
        if n["cnpj"]:
            mapa.setdefault(n["forn"], n["cnpj"])
    if o.cnpjs:
        for k, v in json.load(open(o.cnpjs)).items():
            mapa.setdefault(nome(k), so_dig(v))
    for n in notas:
        n["cnpj"] = n["cnpj"] or mapa.get(n["forn"], "")
    json.dump(notas, open(os.path.join(o.saida, "notas.json"), "w"), ensure_ascii=False, default=str)

    def grupo(ac):
        if ac in G["acumuladores"]:
            return G["acumuladores"][ac]
        for faixa in G.get("faixas", []):
            if ac.isdigit() and faixa["de"] <= int(ac) <= faixa["ate"] and ac not in faixa.get("exceto", []):
                return faixa["grupo"]
        return None

    red_cnae = tuple(G.get("cnae_com_reducao", []))
    red = G.get("reducao", 0.6)
    excl_forn = G.get("excluir_fornecedores", {})
    excl_acum = G.get("excluir_acumuladores", {})
    linhas = defaultdict(lambda: dict(vc=0.0, base=0.0, cred=0.0, notas=0))
    fora = defaultdict(float)
    for n in notas:
        if n["ac"] in excl_acum:
            fora[excl_acum[n["ac"]]] += n["vc"]; continue
        g = grupo(n["ac"])
        if not g:
            continue
        if n["forn"] in excl_forn:
            fora[excl_forn[n["forn"]]] += n["vc"]; continue
        r = regime(n["cnpj"], cache) if len(n["cnpj"]) == 14 else None
        if not r:
            reg, t = "CNPJ não localizado no relatório", 0.0
        elif r["mei"]:
            reg, t = "MEI", 0.0
        elif r["simples"]:
            reg, t = "Simples Nacional", R.get("credito_fornecedor_simples_conservador", 0.01)
        elif r["cnae"].startswith(red_cnae):
            reg, t = f"Regime normal (produto com redução {red:.0%})", CHEIA * (1 - red)
        else:
            reg, t = "Regime normal", CHEIA
        base = max(n["vc"] - n["icms"] - n["ipi"], 0.0)
        k = (g, n["forn"], n["cnpj"], reg, t)
        L = linhas[k]; L["vc"] += n["vc"]; L["base"] += base; L["cred"] += base * t; L["notas"] += 1
    rows = [dict(grupo=k[0], fornecedor=k[1], cnpj=k[2], regime=k[3], aliquota=k[4], **v) for k, v in linhas.items()]
    rows.sort(key=lambda r: -r["vc"])
    tot = sum(r["cred"] for r in rows)
    meses = len({n["mes"] for n in notas})
    res = dict(meses=meses, compras=sum(r["vc"] for r in rows), credito_periodo=tot,
               credito_ano=tot * o.meses_ano / meses if meses else 0, fora_da_conta=fora, linhas=rows)
    json.dump(res, open(os.path.join(o.saida, "credito.json"), "w"), ensure_ascii=False, indent=1)
    planilha(res, os.path.join(o.saida, "Creditos_CBS_IBS.xlsx"))
    por = defaultdict(lambda: [0.0, 0.0])
    for r in rows:
        por[r["regime"]][0] += r["vc"]; por[r["regime"]][1] += r["cred"]
    print(f"{len(notas)} notas, {meses} meses | compras com crédito possível {res['compras']:,.2f} | "
          f"crédito {tot:,.2f} | no ano {res['credito_ano']:,.2f}")
    for k, v in por.items():
        print(f"  {k}: compras {v[0]:,.2f} crédito {v[1]:,.2f}")
    print("  fora da conta:", {k: round(v, 2) for k, v in fora.items()})


def planilha(res, arq):
    M = "#,##0.00;[Red]-#,##0.00"; H = Font(bold=True, color="FFFFFF"); HF = PatternFill("solid", fgColor="1F4E79")
    wb = openpyxl.Workbook(); k = wb.active; k.title = "Créditos CBS-IBS"
    k["A1"] = f"CRÉDITO DE CBS/IBS DAS COMPRAS — nota a nota ({res['meses']} meses)"; k["A1"].font = Font(bold=True, size=12)

    def hdr(r, v):
        for j, x in enumerate(v, 1):
            c = k.cell(r, j, x); c.font = H; c.fill = HF; c.alignment = Alignment(wrap_text=True, horizontal="center")
    rows = res["linhas"]; n0 = 26; nl = n0 + len(rows) - 1
    hdr(3, ["Regime do fornecedor", "Compras", "Crédito", "Crédito no período"])
    regs = sorted({r["regime"] for r in rows}, key=lambda x: ["Regime normal", "Simples Nacional", "MEI"].index(x) if x in ("Regime normal", "Simples Nacional", "MEI") else 1.5)
    for i, rg in enumerate(regs, 4):
        al = next(r["aliquota"] for r in rows if r["regime"] == rg)
        k.cell(i, 1, rg); k.cell(i, 2, f"=SUMIF($D${n0}:$D${nl},A{i},$E${n0}:$E${nl})").number_format = M
        k.cell(i, 3, f"{al:.1%}".replace(".", ",") if al else "sem crédito")
        k.cell(i, 4, f"=SUMIF($D${n0}:$D${nl},A{i},$H${n0}:$H${nl})").number_format = M
    t = 4 + len(regs)
    k.cell(t, 1, "Total").font = Font(bold=True); k.cell(t, 2, f"=SUM(B4:B{t-1})").number_format = M
    k.cell(t, 4, f"=SUM(D4:D{t-1})").number_format = M
    k.cell(t + 1, 1, "CRÉDITO NO ANO").font = Font(bold=True)
    k.cell(t + 1, 4, f"=D{t}*{res['credito_ano'] / res['credito_periodo'] if res['credito_periodo'] else 1}").number_format = M
    r0 = t + 3; k.cell(r0, 1, "Fora da conta (sem crédito ou não recorrente)").font = Font(bold=True)
    for i, (a, v) in enumerate(res["fora_da_conta"].items(), r0 + 1):
        k.cell(i, 1, a); k.cell(i, 2, v).number_format = M
    k.cell(n0 - 2, 1, "Base do crédito = valor da nota sem ICMS e IPI.").font = Font(italic=True, color="666666")
    hdr(n0 - 1, ["Grupo", "Fornecedor", "CNPJ", "Regime", "Compras", "Base (sem ICMS/IPI)", "% crédito", "Crédito"])
    for i, r in enumerate(rows, n0):
        c = r["cnpj"]; c = f"{c[:2]}.{c[2:5]}.{c[5:8]}/{c[8:12]}-{c[12:]}" if len(c) == 14 else ""
        for j, v in enumerate([r["grupo"], r["fornecedor"], c, r["regime"], r["vc"], r["base"], r["aliquota"], f"=F{i}*G{i}"], 1):
            x = k.cell(i, j, v)
            if j in (5, 6, 8): x.number_format = M
            if j == 7: x.number_format = "0.0%"
    k.freeze_panes = f"A{n0}"
    for j, w in zip("ABCDEFGH", [46, 44, 20, 36, 16, 16, 10, 14]):
        k.column_dimensions[j].width = w
    wb.save(arq)


if __name__ == "__main__":
    main()
