"""Lê as planilhas FAT mensais do Domínio (aba "Empresa NN" = Resumo por Acumulador) e soma por acumulador.

Uso: python3 dominio_faturamento.py <pasta com MM.xlsx> <saida.json>
Saída: {mes: {"S": {acum: {d, vc, bicms, icms, ipi}}, "E": {...}, "total_dominio": x}} + tabela no terminal
com todos os acumuladores (código, descrição, meses em que aparece, total) para classificar as vendas
(produção tributada/isenta, revenda, exportação, serviço, devolução).
"""
import glob, json, os, sys
from collections import defaultdict

import openpyxl


def ler(arq):
    wb = openpyxl.load_workbook(arq, read_only=True, data_only=True)
    ws = next(w for w in wb.worksheets if w.title.startswith("Empresa"))
    sec, E, S, total = None, {}, {}, None
    for r in ws.iter_rows(values_only=True):
        r = [x for x in r if x not in (None, "")]
        if not r:
            continue
        if r[0] == "ENTRADAS":
            sec = E; continue
        if r[0] in ("SAÍDAS", "SAIDAS"):
            sec = S; continue
        if isinstance(r[0], int) and sec is not None and len(r) >= 10:
            sec[str(r[0])] = dict(d=r[1], vc=r[2], bicms=r[3], icms=r[4], ipi=r[7])
        if isinstance(r[0], str) and r[0].strip().upper() == "TOTAL":
            nums = [x for x in r[1:] if isinstance(x, (int, float))]
            if nums:
                total = nums[-1]
        elif len(r) == 1 and isinstance(r[0], (int, float)) and total is None:
            total = r[0]
    return dict(E=E, S=S, total_dominio=total)


def main(pasta, saida):
    out = {os.path.basename(f)[:-5]: ler(f) for f in sorted(glob.glob(os.path.join(pasta, "*.xlsx")))}
    json.dump(out, open(saida, "w"), ensure_ascii=False, indent=0, default=str)
    tab = defaultdict(lambda: [None, 0, 0.0])
    for m, v in out.items():
        for lado in ("S", "E"):
            for c, x in v[lado].items():
                t = tab[(lado, c)]; t[0] = x["d"]; t[1] += 1; t[2] += float(x["vc"] or 0)
    for (lado, c), (d, n, vc) in sorted(tab.items(), key=lambda z: (z[0][0], int(z[0][1]))):
        print(f"{'SAÍDA ' if lado == 'S' else 'ENTRADA'} {c:>5} {str(d)[:45]:45} meses={n:2} total={vc:,.2f}")
    print({m: v["total_dominio"] for m, v in out.items()})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
