import re,sys,pickle
v=lambda s:round(float(s.replace('.','').replace(',','.')),2)
L=open(sys.argv[1]).read().split('\n')
ini=None;R=[]
pat=re.compile(r'^(\d{2}/\d{2}/\d{4})\s+(.*?)\s+(-?[\d\.]+,\d{2})\s+(-?[\d\.]+,\d{2})\s*$')
for l in L:
    s=l.strip()
    if s.startswith('SALDO ANTERIOR') and ini is None: ini=v(s.split()[-1]); continue
    m=pat.match(s)
    if m:
        d,desc,val,sal=m.groups(); parts=re.split(r'\s{2,}',desc.strip()); doc=parts[-1] if len(parts)>1 else ''
        R.append(dict(data=d,desc=parts[0] if len(parts)>1 else desc.strip(),doc=doc,valor=v(val),saldo=v(sal)))
s=ini;bad=0
for r in R:
    s=round(s+r['valor'],2)
    if abs(s-r['saldo'])>0.005: bad+=1;print('QUEBRA',r,s);s=r['saldo']
print('ini',ini,'n',len(R),'fim',R[-1]['saldo'],'quebras',bad)
pickle.dump(dict(ini=ini,recs=R),open(sys.argv[2],'wb'))
