import re,sys,pickle
def v(s): return round(float(s.replace('.','').replace(',','.')),2)
L=open(sys.argv[1],encoding='utf-8',errors='replace').read().split('\n')
start=next(i for i,l in enumerate(L) if 'Conta:' in l and sys.argv[2] in l and 'Saldo Anterior' in l)
ini=v(L[start].split('Saldo Anterior:')[1].strip())
end=next((i for i in range(start+1,len(L)) if re.match(r'^Conta: \d',L[i].strip())),len(L))
pat=re.compile(r'^(\d{2}/\d{2}/\d{4})\s+(\d+)\s+(.*?)\s{2,}(\d+)\s+([\d\.]+,\d{2})\s+([\d\.]+,\d{2})\s+(CC\d+)?\s*(-?[\d\.]+,\d{2})\s*$')
R=[];cur=None;mes=None
for l in L[start:end]:
    m=pat.match(l.strip())
    if m:
        d,n,obs,emp,deb,cred,cc,sal=m.groups()
        cur=dict(emp=int(emp),data=d,lanc=int(n),obs=obs.strip(),deb=v(deb),cred=v(cred),cc=cc or '',saldo=v(sal)); R.append(cur); continue
    s=l.strip()
    if cur and s and not s.startswith(('Mês','Total','Data','Razão','Período','Conta','Página')) and not re.search(r'(KORP INFORM|DCK SERVICOS).*CNPJ',s) and not re.match(r'^\d+-',s) and len(l)-len(l.lstrip())>15:
        cur['obs']+=' '+s
s=ini;bad=0
for r in R:
    s=round(s+r['deb']-r['cred'],2)
    if abs(s-r['saldo'])>0.005: bad+=1; print('QUEBRA',r,s); s=r['saldo']
print(sys.argv[1].split('/')[-1],'conta',sys.argv[2],'ini',ini,'n',len(R),'fim',R[-1]['saldo'],'quebras',bad)
for m in ("%02d"%i for i in range(1,12)):
    rr=[r for r in R if r['data'][3:5]==m]; print(m,'deb',round(sum(r['deb'] for r in rr),2),'cred',round(sum(r['cred'] for r in rr),2),'fim',rr[-1]['saldo'] if rr else None)
pickle.dump(dict(ini=ini,recs=R),open(sys.argv[3],'wb'))
