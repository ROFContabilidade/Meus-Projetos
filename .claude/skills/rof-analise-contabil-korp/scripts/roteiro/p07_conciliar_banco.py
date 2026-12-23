#!/usr/bin/env python3
"""Passo 7 - extrato bancário x razão do sistema, dia a dia e lançamento a lançamento.
No config: "conciliacao": [{"nome":"Filial Sicredi","conta":"2871","empresa":9,"razao":"razao.pdf","extratos":["09.pdf","10.ofx"]}]
Extrato: .ofx, PDF com texto (data, histórico, valor, saldo) ou .pkl gerado por parse_ext.py (extrato que é só imagem: ocr.py antes).
"empresa" é opcional (razão com mais de uma empresa)."""
import sys,os,re,pickle,subprocess,collections; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comum import config,br
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill
v=lambda s:round(float(s.replace('.','').replace(',','.')),2)
chave=lambda d:(d[6:],d[3:5],d[:2])

def texto(f):
    if f.lower().endswith('.pdf'): return subprocess.run(['pdftotext','-layout',f,'-'],capture_output=True,text=True,check=True).stdout
    return open(f,encoding='utf-8',errors='replace').read()

def extrato(f):
    """(saldo inicial ou None, [dict(data,desc,valor,saldo)])"""
    if f.endswith('.pkl'):
        d=pickle.load(open(f,'rb')); return d['ini'],d['recs']
    if f.lower().endswith('.ofx'):
        t=open(f,encoding='latin-1').read(); R=[]
        for b in re.findall(r'<STMTTRN>(.*?)(?=</STMTTRN>|<STMTTRN>|</BANKTRANLIST>)',t,re.S):
            g=lambda k:(re.search(rf'<{k}>([^<\r\n]*)',b) or [0,''])[1].strip()
            d=g('DTPOSTED'); R.append(dict(data=f'{d[6:8]}/{d[4:6]}/{d[:4]}',desc=g('MEMO'),valor=round(float(g('TRNAMT').replace(',','.')),2),saldo=None))
        m=re.search(r'<LEDGERBAL>.*?<BALAMT>([-\d.,]+)',t,re.S)
        ini=round(float(m[1].replace(',','.'))-sum(r['valor'] for r in R),2) if m else None
        return ini,R
    ini=None; R=[]
    for l in texto(f).split('\n'):
        s=l.strip()
        if s.startswith('SALDO ANTERIOR') and ini is None: ini=v(s.split()[-1]); continue
        m=re.match(r'^(\d{2}/\d{2}/\d{4})\s+(.*?)\s+(-?[\d\.]+,\d{2})\s+(-?[\d\.]+,\d{2})\s*$',s)
        if m: R.append(dict(data=m[1],desc=re.split(r'\s{2,}',m[2].strip())[0],valor=v(m[3]),saldo=v(m[4]))); continue
        m=re.match(r'^(\d{2}/\d{2}/\d{4})\s+(.*?)\s+(-?[\d\.]+,\d{2})$',s)   # sem saldo por linha (Itaú)
        if m and 'SALDO' not in m[2].upper(): R.append(dict(data=m[1],desc=re.split(r'\s{2,}',m[2].strip())[0],valor=v(m[3]),saldo=None))
    return ini,R

def razao(f,conta,emp=None):
    L=texto(f).split('\n')
    ini_i=next((i for i,l in enumerate(L) if re.search(rf'Conta:.*?\b{conta} - ',l) and 'Saldo Anterior' in l),None)
    if ini_i is None: sys.exit(f'Conta {conta} não achada em {f}')
    ini=v(L[ini_i].split('Saldo Anterior:')[1].strip())
    fim=next((i for i in range(ini_i+1,len(L)) if re.match(r'^Conta: \d',L[i].strip()) and not re.search(rf'Conta:.*?\b{conta} - ',L[i])),len(L))
    pat=re.compile(r'^(\d{2}/\d{2}/\d{4})\s+(\d+)\s+(.*?)\s{2,}(\d+)\s+([\d\.]+,\d{2})\s+([\d\.]+,\d{2})\s+(CC\d+)?\s*(-?[\d\.]+,\d{2})\s*$')
    R=[]
    for l in L[ini_i:fim]:
        m=pat.match(l.strip())
        if m: R.append(dict(data=m[1],lanc=int(m[2]),obs=m[3].strip(),emp=int(m[4]),valor=round(v(m[5])-v(m[6]),2),saldo=v(m[8])))
    s=ini
    for r in R:
        s=round(s+r['valor'],2)
        if abs(s-r['saldo'])>0.005: print(f"ATENÇÃO razão: saldo não fecha no lançamento {r['lanc']} ({r['data']}) - leitura incompleta"); s=r['saldo']
    return ini,[r for r in R if emp is None or r['emp']==emp]

def aplicacoes(c,abs_,aba):
    """Aplicação financeira: os valores do mês são copiados do extrato para o config; o razão é lido do sistema."""
    for q in c.get('aplicacoes',[]):
        ini,Z=razao(abs_(q['razao']),q['conta'],q.get('empresa'))
        for mes,e in q['meses'].items():
            m,a=mes.split('/'); do_mes=[r for r in Z if r['data'][3:]==mes]
            saldo=round(ini+sum(r['valor'] for r in Z if chave(r['data'])[:2]<=(a,m)),2)
            linhas=[('Saldo bruto no fim do mês',e['saldo_bruto'],saldo),
                ('Entradas (aplicações + rendimento)',round(e.get('aplicado',0)+e.get('rendimento',0),2),round(sum(r['valor'] for r in do_mes if r['valor']>0),2)),
                ('Saídas (resgates + IR + IOF)',round(e.get('resgate',0)+e.get('ir',0)+e.get('iof',0),2),round(-sum(r['valor'] for r in do_mes if r['valor']<0),2))]
            for nome,ext,raz in linhas:
                dif=round(raz-ext,2); aba.append([q['nome'],mes,nome,ext,raz,dif,'OK' if abs(dif)<0.005 else 'CONFERIR'])
                print(f"  {q['nome']} {mes} {nome}: extrato {br(ext)} | razão {br(raz)} | dif {br(dif)}")

def conciliar(B,Z):
    """Devolve (dias com diferença, só no banco, só no razão)."""
    D=collections.defaultdict(lambda:([],[]))
    for r in B: D[r['data']][0].append(r)
    for r in Z: D[r['data']][1].append(r)
    dias=[];so_b=[];so_z=[];acum=0
    for d in sorted(D,key=chave):
        b,z=D[d]; tb=round(sum(r['valor'] for r in b),2); tz=round(sum(r['valor'] for r in z),2); dif=round(tz-tb,2)
        if abs(dif)<0.005: continue   # total do dia bate (ex.: cobrança única no banco = vários boletos no razão)
        acum=round(acum+dif,2); dias.append((d,tb,tz,dif,acum))
        livres=list(z)
        for r in b:
            k=next((x for x in livres if abs(x['valor']-r['valor'])<0.005),None)
            if k: livres.remove(k)
            else: so_b.append((d,r['valor'],r['desc']))
        so_z+=[(d,x['lanc'],x['valor'],x['obs']) for x in livres]
    return dias,so_b,so_z

def main():
    c=config(); base=os.path.dirname(os.path.abspath(sys.argv[1]))
    abs_=lambda p:p if os.path.isabs(p) else os.path.join(base,p)
    if not (c.get('conciliacao') or c.get('aplicacoes')): sys.exit('Falta "conciliacao" ou "aplicacoes" no config.')
    wb=Workbook(); wb.remove(wb.active)
    res=wb.create_sheet('Resumo'); res.append(['Conta','Mês','Saldo banco','Saldo razão','Diferença'])
    abas={n:wb.create_sheet(n) for n in ('Dias com diferença','Só no banco','Só no razão')}
    abas['Dias com diferença'].append(['Conta','Data','Banco no dia','Razão no dia','Diferença','Acumulada'])
    abas['Só no banco'].append(['Conta','Data','Valor','Histórico do banco','O que fazer'])
    abas['Só no razão'].append(['Conta','Data','Lançamento','Valor','Histórico do razão','O que fazer'])
    ap=wb.create_sheet('Aplicações'); ap.append(['Conta','Mês','Conferência','Extrato','Razão','Diferença','Situação'])
    aplicacoes(c,abs_,ap)
    for q in c.get('conciliacao',[]):
        B=[];ini_b=None
        for f in q['extratos']:
            ini,R=extrato(abs_(f))
            if not R: print(f'ERRO: nada lido em {f} (se for imagem, usar ocr.py)'); continue
            if ini is not None:
                if ini_b is None: ini_b=ini
                s=ini
                for r in R:
                    if r.get('saldo') is None: s=None; break
                    s=round(s+r['valor'],2)
                    if abs(s-r['saldo'])>0.005: print(f"ATENÇÃO extrato {os.path.basename(f)}: saldo não fecha em {r['data']} - leitura incompleta"); s=r['saldo']
            B+=R
        ini_z,Z=razao(abs_(q['razao']),q['conta'],q.get('empresa'))
        if not B or not Z: print(q['nome'],': sem movimento lido'); continue
        de,ate=min((chave(r['data']) for r in B)),max((chave(r['data']) for r in B))
        antes=[r for r in Z if chave(r['data'])<de]; Z=[r for r in Z if de<=chave(r['data'])<=ate]
        ini_z=round(ini_z+sum(r['valor'] for r in antes),2)
        if ini_b is None: print(q['nome'],': extrato sem saldo anterior - comparado só o movimento'); ini_b=ini_z
        meses=sorted({chave(r['data'])[:2] for r in B+Z}); sb,sz=ini_b,ini_z
        print(f"== {q['nome']}: saldo inicial banco {br(sb)} | razão {br(sz)} | dif {br(sz-sb)}")
        for m in meses:
            sb=round(sb+sum(r['valor'] for r in B if chave(r['data'])[:2]==m),2); sz=round(sz+sum(r['valor'] for r in Z if chave(r['data'])[:2]==m),2)
            res.append([q['nome'],f'{m[1]}/{m[0]}',sb,sz,round(sz-sb,2)])
            print(f"  {m[1]}/{m[0]}: banco {br(sb)} | razão {br(sz)} | dif {br(sz-sb)}")
        dias,so_b,so_z=conciliar(B,Z)
        for x in dias: abas['Dias com diferença'].append([q['nome'],*x])
        for x in so_b: abas['Só no banco'].append([q['nome'],*x,'Lançar ou conferir data/valor'])
        for x in so_z: abas['Só no razão'].append([q['nome'],*x,'Corrigir: conta, data, sinal, empresa ou duplicidade'])
        print(f'  dias com diferença: {len(dias)} | só no banco: {len(so_b)} | só no razão: {len(so_z)}')
    larg={'Resumo':[22,10,16,16,14],'Dias com diferença':[22,12,16,16,14,14],'Só no banco':[22,12,14,70,34],'Só no razão':[22,12,12,14,70,52],'Aplicações':[30,10,36,16,16,14,12]}
    for ws in wb:
        for x in ws[1]: x.font=Font(bold=True,color='FFFFFF'); x.fill=PatternFill('solid',fgColor='14324A')
        for i,w in enumerate(larg[ws.title]): ws.column_dimensions['ABCDEFG'[i]].width=w
        for row in ws.iter_rows(min_row=2):
            for x in row:
                if isinstance(x.value,float): x.number_format='#,##0.00;-#,##0.00;0.00'
        ws.freeze_panes='A2'
    out=os.path.join(c['saida'],f"Conciliacao_{c['empresa']}_{c['mes'].replace('/','-')}.xlsx"); wb.save(out); print(out)
if __name__=='__main__': main()
