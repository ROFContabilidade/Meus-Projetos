#!/usr/bin/env python3
"""Lista os lançamentos com 0,01 em diários e razões da Korp (PDF).
Uso: python3 -I centavos.py diario1.pdf razao2.pdf ...
Requer pdftotext. 'TROCO DO MES' (folha) é legítimo e sai marcado como NÃO EXCLUIR."""
import re,subprocess,sys
for f in sys.argv[1:]:
    t=subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True).stdout
    dt=emp=''
    print('##',f)
    for l in t.split('\n'):
        m=re.search(r'Data:\s*(\d\d/\d\d/\d{4})',l)
        if m: dt=m[1]
        m=re.search(r'Empresa:\s*(\S.*?)\s*$',l)
        if m: emp=m[1][:14]
        if re.search(r'(?<![\d.,])0,01(?!\d)',l):
            flag='  <- troco da folha, NÃO EXCLUIR' if 'TROCO' in l.upper() else ''
            print(f'  [{dt} {emp}]',re.sub(r'\s{2,}',' | ',l.strip())[:190]+flag)
