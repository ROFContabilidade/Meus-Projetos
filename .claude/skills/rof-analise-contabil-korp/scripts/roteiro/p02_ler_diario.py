#!/usr/bin/env python3
"""Passo 2 - Diário: notas de fornecedor x conta de despesa, pagamento sem nota, folha na 2230, lançamentos de 0,01."""
import sys,os,re,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comum import *
c=config(); V=visoes(c); nm={k:a['nm'] for R in V.values() for k,a in R.items()}
limpa=lambda o:re.sub(r'VLR\.? ?(REF\.?|DOCUMENTO Nro\.:)\s*','',o)[:70]
for pdf in c['diarios']:
    E=diario(pdf); G=collections.defaultdict(list)
    for e in E: G[(e['data'],e['emp'],e['n'])].append(e)
    print('\n###',os.path.basename(pdf),len(E),'linhas | débitos',br(sum(e['deb'] for e in E)),'| créditos',br(sum(e['cred'] for e in E)))
    if not E: print('NADA LIDO - conferir o layout do PDF'); continue
    print('== notas (2230 a crédito): conferir se a conta de despesa está certa')
    for (d,emp,n),L in sorted(G.items(),key=lambda x:x[0][2]):
        if any(e['conta']==2230 and e['cred'] for e in L):
            print(f'  {n} emp{emp} {d[:5]} | '+' + '.join(f"{e['conta']} {nm.get(e['conta'],'?')[:30]} {br(e['deb'])}" for e in L if e['deb'])+f" | {limpa(L[0]['obs'])}")
    print('== pagamentos na 2230 (débito); folha/encargos aqui é erro')
    for e in E:
        if e['conta']==2230 and e['deb']>0.01:
            alerta='  <- PARECE FOLHA' if re.search(r'SAL[AÁ]RIO|F[EÉ]RIAS|RESCIS|FGTS|INSS|13[º°]|13 ?SAL|D[EÉ]CIMO',e['obs'].upper()) else ''
            print(f"  {e['n']} emp{e['emp']} {e['data'][:5]} {br(e['deb']):>12} {limpa(e['obs'])}{alerta}")
    print('== lançamentos de 0,01 (TROCO da folha é legítimo)')
    for e in E:
        if 0.01 in (e['deb'],e['cred']): print(f"  {e['n']} emp{e['emp']} {e['data']} conta {e['conta']} {limpa(e['obs'])}")
