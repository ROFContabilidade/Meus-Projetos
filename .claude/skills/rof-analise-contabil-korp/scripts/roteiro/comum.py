"""Funções comuns do roteiro mensal (Korp e DCK: mesmo sistema e mesmo plano de contas)."""
import json,os,re,shutil,subprocess,sys,tempfile,unicodedata
from openpyxl import load_workbook

def config():
    if len(sys.argv)<2: sys.exit(f'uso: python3 {os.path.basename(sys.argv[0])} config.json')
    f=os.path.abspath(sys.argv[1]); c=json.load(open(f,encoding='utf-8')); base=os.path.dirname(f)
    abs_=lambda p: p if os.path.isabs(p) else os.path.normpath(os.path.join(base,p))
    for chave in ('balancetes','balancetes_ano'):
        c[chave]={k:abs_(v) for k,v in c.get(chave,{}).items()}
    c['diarios']=[abs_(p) for p in c.get('diarios',[])]
    for k in ('plano_de_contas','saida'):
        if c.get(k): c[k]=abs_(c[k])
    os.makedirs(c['saida'],exist_ok=True)
    return c

def num(x):
    if isinstance(x,str):
        neg='(' in x or x.strip().startswith('-'); y=''.join(ch for ch in x if ch.isdigit() or ch=='.'); return float(y or 0)*(-1 if neg else 1)
    return float(x or 0)

def balancete(caminho):
    """Lê o balancete exportado (o .xls do sistema é um xlsx). Devolve (cabeçalho, {conta: dados})."""
    tmp=None
    if not caminho.lower().endswith('.xlsx'):
        tmp=tempfile.mkdtemp(); shutil.copy(caminho,os.path.join(tmp,'b.xlsx')); caminho=os.path.join(tmp,'b.xlsx')
    w=load_workbook(caminho,data_only=True).active; R={}; I=None; cab=[]
    for r in w.iter_rows(values_only=True):
        if I is None:
            if 'Classificação' in r: I={h:i for i,h in enumerate(r) if h}
            else: cab.append(' '.join(str(x) for x in r if x))
            continue
        if r[I['Conta']] in (None,''): continue
        R[int(float(r[I['Conta']]))]=dict(cl=str(r[I['Classificação']]).strip(),nm=str(r[I['Descrição Conta']]).strip(),
            ant=num(r[I['Saldo Anterior']]),d=num(r[I['Débito']]),c=num(r[I['Crédito']]),sal=num(r[I['Saldo Atual']]),sint=r[I['Sintético']]=='Sim')
    if tmp: shutil.rmtree(tmp)
    return ' '.join(x for x in cab if x),R

def visoes(c,chave='balancetes'):
    """{nome da visão: contas}, com os ajustes manuais do config (ex.: lançamento corrigido depois da emissão)."""
    V={}
    for nome,f in c[chave].items():
        cab,R=balancete(f); V[nome]=R
        for aj in c.get('ajustes',[]) if chave=='balancetes' else []:
            if nome not in aj['visoes']: continue
            for conta in aj['contas']:
                cl=R[conta]['cl'].split('.')
                for a in R.values():
                    p=a['cl'].split('.')
                    if cl[:len(p)]==p: a['ant']+=aj['valor']; a['sal']+=aj['valor']
    return V

def grupo(R,cl): return round(sum(a['sal'] for a in R.values() if a['cl']==cl),2)
def ordem(cl): return [int(x) for x in cl.split('.')]
def br(v,d=2):
    t=f'{abs(v):,.{d}f}'.replace(',','X').replace('.',',').replace('X','.'); return ('−' if v<-0.004 else '')+t

def diario(pdf):
    """Lê o Diário (PDF) e devolve linhas: data, empresa, nº, conta, histórico, débito, crédito."""
    t=subprocess.run(['pdftotext','-layout',pdf,'-'],capture_output=True,text=True,check=True).stdout
    pat=re.compile(r'^\s*(\d{6})\s+(\d{4})\s+(.*?)\s+([\d\.]+,\d\d)\s+([\d\.]+,\d\d)\s*$')
    v=lambda s:round(float(s.replace('.','').replace(',','.')),2)
    E=[];cur=None;data=emp=''
    for l in t.split('\n'):
        if 'Data:' in l: data=l.split('Data:')[1].strip(); cur=None; continue
        m=re.match(r'^\s*Empresa:\s*(\d+)',l)
        if m: emp=int(m[1]); cur=None; continue
        m=pat.match(l)
        if m:
            partes=re.split(r'\s{2,}',m[3],maxsplit=1)
            obs=partes[1] if len(partes)>1 else partes[0]
            cur=dict(data=data,emp=emp,n=int(m[1]),conta=int(m[2]),obs=obs,deb=v(m[4]),cred=v(m[5])); E.append(cur); continue
        if 'Total' in l: cur=None
        elif cur and l.strip() and len(l)-len(l.lstrip())>=35 and not re.search(r'CNPJ|Período|Diário|Mês /',l): cur['obs']+=' '+l.strip()
    return E

def linha_dre(conta,cl,nome):
    """Conta contábil -> código da linha da DRE (plano de contas Korp/DCK)."""
    t=''.join(ch for ch in unicodedata.normalize('NFD',nome.lower()) if not unicodedata.combining(ch))
    u=lambda p: cl==p or cl.startswith(p+'.'); has=lambda *p: any(re.search(x,t) for x in p)
    fixas={2283:'MRR',2284:'RSD',2281:'RCI',2280:'RLDU',2567:'PIS',2568:'COF',2569:'ISS',3139:'PJD',3138:'PJQ',3065:'PJC',2859:'INF',2628:'CONT'}
    if conta in fixas: return fixas[conta]
    if u('3.7'): return 'IR' if has('irpj','csll','contribuicao social','imposto de renda') else 'FORA'
    if u('3.1.1.1'): return 'ORB'
    if u('3.1.1'): return 'ODED'
    if has('depreciac','amortizac'): return 'DEP'
    for p,c in (('3.1.2.2.1.1','FD'),('3.1.2.2.1.2','FS'),('3.1.2.2.1.3','FQ'),('3.1.2.2.1.5','FC'),('3.1.2','OCO'),('3.1.3.3.1','DF'),('3.1.3.3.2','RF')):
        if u(p): return c
    if u('3.1.3.1.1'): return 'COMIS' if 'comiss' in t else 'CLT'
    if u('3.1.3.2.1'): return 'FADM'
    if u('3.1.3.2.2'): return 'CADM'
    com=u('3.1.3.1')
    if has('passage'): return 'PASS'
    if has('estadia','hosped','hotel'): return 'EST'
    if has('viage','taxi','deslocamento','combust','pedagio','estacionamento'): return 'VIAG'
    if has('telefon'): return 'TELC' if com else 'TELA'
    if has('software'): return 'SWC' if com else 'SWA'
    if com:
        if has('publicidade','propaganda','marketing'): return 'MKT'
        return 'EVE' if has('evento','feira') else 'ODC'
    if u('3.1.3.2'):
        for p,c in (('alugue','ALU'),('energia','ENE'),('condominio','CON'),('internet','NET'),('treinamento|curso','TRE')):
            if has(p): return c
        return 'ODA'
    return 'ORD'
