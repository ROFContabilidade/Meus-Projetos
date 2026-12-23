#!/usr/bin/env python3
"""Passo 3 - resultado do ano (balancetes 01/01 até o mês, com 'Desconsiderar Zeramento' marcado) e suspensão (Lucro Real)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comum import *
c=config()
if not c.get('balancetes_ano'): sys.exit('Sem balancetes_ano no config.')
for n,f in c['balancetes_ano'].items():
    cab,R=balancete(f)
    if 'Zeramento: Sim' not in cab: print(f'ATENÇÃO {n}: emitir com "Desconsiderar Zeramento" marcado')
    antes,liq=grupo(R,'3.1'),grupo(R,'3')
    print(f'{n}: antes do IRPJ/CSLL {br(antes)} | provisão {br(liq-antes)} | líquido {br(liq)}')
if c['regime']=='real':
    print('SUSPENDE' if antes<=0 else 'CALCULAR IRPJ/CSLL','(consolidado, antes das demais adições e exclusões - conferir)')
else: print('Lucro Presumido: não há balanço de suspensão; apurar IRPJ/CSLL pela receita, no trimestre.')
