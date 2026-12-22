#!/usr/bin/env python3
"""Conferência de fechamento mensal da Korp (Matriz + Filial).
uso: python3 fechamento.py balancete_matriz.xlsx balancete_filial.xlsx servicos_matriz.pdf servicos_filial.pdf extratos.json
extratos.json = saldos finais do mês e DARF de retidos: {"2871_matriz":0.0,"2871_filial":0.0,"3029":0.0,"darf_1708":0.0,"darf_5952":0.0}
(balancete .xls que na verdade é xlsx: copiar com extensão .xlsx)"""
import sys,re,json,subprocess
from openpyxl import load_workbook
def bal(f):
    w=load_workbook(f,data_only=True).active; R={}; I=None
    for r in w.iter_rows(values_only=True):
        if I is None:
            if 'Classificação' in r: I={h:i for i,h in enumerate(r) if h}
            continue
        if r[I['Conta']] in (None,''): continue
        g=lambda k: float(r[I[k]] or 0)
        x=dict(cl=str(r[I['Classificação']]).strip(),ds=str(r[I['Descrição Conta']]).strip(),ant=g('Saldo Anterior'),d=g('Débito'),c=g('Crédito'),s=g('Saldo Atual'),sint=r[I['Sintético']]=='Sim')
        R[int(float(r[I['Conta']]))]=x
    return R
num=lambda s:float(s.replace('.','').replace(',','.'))
def servicos(pdf):
    t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True,check=True).stdout
    tot=re.findall(r'^\S*\s*Total Geral.*?\n(.*?ISS.*)$',t,re.M)
    if not tot: sys.exit(f'Total Geral não achado em {pdf}')
    v=[num(x) for x in re.findall(r'[\d\.]+,\d\d',tot[-1])]
    return v[0],v[2]   # faturamento, ISS
if len(sys.argv)!=6: sys.exit(__doc__)
M,F=bal(sys.argv[1]),bal(sys.argv[2]); EXT=json.load(open(sys.argv[5]))
fat={'Matriz':servicos(sys.argv[3]),'Filial':servicos(sys.argv[4])}
def v(B,c,k='s'): return B[c][k] if c in B else 0.0
T=lambda c,k='s':round(v(M,c,k)+v(F,c,k),2)
erros=[]
def chk(nome,achado,esperado,tol=0.005):
    ok=abs(achado-esperado)<=tol
    print(f"{'OK  ' if ok else 'ERRO'} {nome}: {achado:,.2f} (esperado {esperado:,.2f}, dif {achado-esperado:,.2f})")
    if not ok: erros.append(nome)
print('== 1. Balancete fecha')
for n,B in (('Matriz',M),('Filial',F)):
    A=[x for x in B.values() if not x['sint']]
    chk(f'{n} débitos x créditos do mês',sum(x['d'] for x in A),sum(x['c'] for x in A))
print('== 2. Bancos e contas de ligação')
chk('2871 Matriz x extrato',v(M,2871),EXT['2871_matriz'])
chk('2871 Filial x extrato',v(F,2871),EXT['2871_filial'])
chk('3029 Itaú x extrato',v(M,3029),EXT['3029'])
chk('2872 consolidado',T(2872),0)
chk('3086 (conta da DCK) zerada na Korp',T(3086),0)
print('== 3. Receita x relatório de serviços')
for n,B in (('Matriz',M),('Filial',F)):
    rec=sum(x['c']-x['d'] for x in B.values() if not x['sint'] and x['cl'].startswith('3.1.1.1.'))
    chk(f'{n} receita',rec,fat[n][0])
print('== 4. Impostos s/ receita (centavos de arredondamento aceitos)')
for n,B in (('Matriz',M),('Filial',F)):
    chk(f'{n} ISS',v(B,2569,'d')-v(B,2569,'c'),fat[n][1],0.05)
    chk(f'{n} PIS 0,65%',v(B,2567,'d')-v(B,2567,'c'),fat[n][0]*0.0065,0.05)
    chk(f'{n} COFINS 3%',v(B,2568,'d')-v(B,2568,'c'),fat[n][0]*0.03,0.05)
tot=fat['Matriz'][0]+fat['Filial'][0]
print(f'GUIAS: PIS {tot*0.0065:,.2f} | COFINS {tot*0.03:,.2f} | ISS Matriz {fat["Matriz"][1]:,.2f} | ISS Filial {fat["Filial"][1]:,.2f}')
print('== Retenções de fornecedores: DARF x provisão do mês (crédito)')
for chave,conta,nome in (('darf_1708',2498,'IRRF 1708'),('darf_5952',2822,'PIS/COFINS/CSLL 5952')):
    if chave in EXT:
        chk(nome,T(conta,'c'),EXT[chave])
        if abs(T(conta))>0.005: print(f'VER  {conta} saldo {T(conta):,.2f} (deve ser só o DARF do mês a pagar)')
print('== 5. Saldos invertidos no consolidado (olhar; não impede sozinho)')
for c in sorted(set(M)|set(F)):
    x=M.get(c) or F.get(c)
    if x['sint'] or c==2872 or x['cl'][0] not in '12': continue
    if T(c)<-0.005: print(f"VER  {c} {x['ds']}: {T(c):,.2f}")
print('\nRESULTADO:', 'PODE FECHAR' if not erros else f'{len(erros)} erro(s): '+'; '.join(erros))
