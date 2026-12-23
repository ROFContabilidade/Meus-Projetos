#!/usr/bin/env python3
"""Passo 1 - o balancete fecha? Bancos x extrato, contas que devem zerar, receita, impostos, saldos invertidos."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comum import *
c=config(); V=visoes(c); erros=[]; nomes=list(V); cons=V[nomes[-1]]
def chk(n,a,e,tol=0.005):
    ok=abs(a-e)<=tol; print(f"{'OK  ' if ok else 'ERRO'} {n}: {br(a)} (esperado {br(e)}, dif {br(a-e)})")
    if not ok: erros.append(n)
for n,R in V.items():
    A=[x for x in R.values() if not x['sint']]
    chk(f'{n} débitos x créditos',sum(x['d'] for x in A),sum(x['c'] for x in A))
    chk(f'{n} ativo x passivo + resultado',grupo(R,'1'),grupo(R,'2')+grupo(R,'3'))
for n,contas in c.get('extratos',{}).items():
    for conta,saldo in contas.items(): chk(f'{n} {conta} x extrato',V[n].get(int(conta),{}).get('sal',0),saldo)
for conta in c.get('zerar_no_consolidado',[]): chk(f'{conta} zerada no consolidado',cons.get(conta,{}).get('sal',0),0)
for n,fat in c.get('faturamento',{}).items():
    R=V[n]; mov=lambda k: R.get(k,{}).get('d',0)-R.get(k,{}).get('c',0)
    chk(f'{n} receita x relatório de serviços',grupo(R,'3.1.1.1'),fat['valor'])
    chk(f'{n} PIS',mov(2567),fat['valor']*c['aliquotas']['pis'],0.05)
    chk(f'{n} COFINS',mov(2568),fat['valor']*c['aliquotas']['cofins'],0.05)
    chk(f'{n} ISS',mov(2569),fat['iss'],0.05)
for conta,valor in c.get('retidos',{}).items():  # DARF do mês x crédito na conta de retidos (2498 = 1708; 2822 = 5952)
    chk(f'DARF retido conta {conta}',sum(V[n].get(int(conta),{}).get('c',0) for n in nomes[:-1] or nomes),valor)
print('== saldos invertidos no consolidado (olhar)')
for k,x in cons.items():
    if not x['sint'] and x['cl'][0] in '12' and k not in c.get('zerar_no_consolidado',[])+[2872] and x['sal']<-0.005: print('VER ',k,x['nm'],br(x['sal']))
print('RESULTADO:','PODE FECHAR' if not erros else f'{len(erros)} erro(s): '+'; '.join(erros))
