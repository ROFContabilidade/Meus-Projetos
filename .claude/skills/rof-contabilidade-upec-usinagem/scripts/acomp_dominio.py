"""Soma o 'Acompanhamento de Saídas/Entradas' do Domínio por participante, separando
acumuladores sem efeito financeiro (remessa/retorno/industrialização de material de terceiros)."""
import sys, openpyxl, collections
SEM_FIN = {'530','535','149','154','263'}   # remessa 5.901, retorno 5.902, entradas 1.901/1.902/2.924
f, aba = sys.argv[1], sys.argv[2]
ws = openpyxl.load_workbook(f, data_only=True)[aba]
fin = collections.defaultdict(float); sem = collections.defaultdict(float); acum = collections.defaultdict(float)
for r in ws.iter_rows(values_only=True):
    if len(r) < 21 or not r[4] or not r[12] or r[0] == 'Código': continue
    try: v = float(r[20])
    except (TypeError, ValueError): continue
    ac = str(r[15]); nome = str(r[12])[:42]
    acum[ac] += v
    (sem if ac in SEM_FIN else fin)[nome] += v
print(f'## {f} [{aba}]  com efeito financeiro: {sum(fin.values()):,.2f} | sem efeito (remessa/retorno/terceiros): {sum(sem.values()):,.2f}')
for k, v in sorted(fin.items(), key=lambda x: -x[1]): print(f'   {k:42} {v:12,.2f}')
print('   acumuladores:', {k: round(v, 2) for k, v in sorted(acum.items())})
