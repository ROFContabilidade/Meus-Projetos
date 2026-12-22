import json,re,sys,pickle
sys.path.insert(0,sys.argv[0].rsplit('/',1)[0])
from rows import rows
D=json.load(open(sys.argv[1]))
num=re.compile(r'^-?[\d\.]+,\d{2}$')
def v(s): return round(float(s.replace('.','').replace(',','.')),2)
ST={}
for key in ['MTZ_09','MTZ_10','MTZ_11','FIL_09','FIL_10','FIL_11']:
    pages=sorted([k for k in D if k.startswith(key)],key=lambda k:int(k.split('-')[1].split('.')[0]))
    recs=[];ini=None;fin_lines=[]
    for pg in pages:
        for y,r in rows(D[pg]):
            txt=[i['t'].strip() for i in r]
            if any('SALDO' in t.replace(' ','').upper() and 'ANTERIOR' in t.replace(' ','').upper() for t in txt):
                ini=v([t for t in txt if num.match(t.replace(' ',''))][-1]); continue
            if re.match(r'^\d{2}/\d{2}/\d{4}$',txt[0]) and len(txt)>=3:
                nums=[(i,t.replace(' ','')) for i,t in zip(r,txt) if num.match(t.replace(' ',''))]
                if len(nums)<2: fin_lines.append((pg,txt)); continue
                desc=' '.join(t for i,t in zip(r,txt) if 250<i['x0']<1040)
                doc=' '.join(t for i,t in zip(r,txt) if 1040<=i['x0']<1250 and not num.match(t.replace(' ','')))
                recs.append(dict(pg=pg,y=int(y),data=txt[0],desc=desc,doc=doc,valor=v(nums[-2][1]),saldo=v(nums[-1][1])))
            else:
                if any(num.match(t.replace(' ','')) for t in txt) or 'SALDO' in ' '.join(txt).upper(): fin_lines.append((pg,txt))
    # validate chain
    s=ini; bad=[]
    for i,r in enumerate(recs):
        s=round(s+r['valor'],2)
        if abs(s-r['saldo'])>0.005: bad.append((i,r,s)); s=r['saldo']
    ST[key]=dict(ini=ini,recs=recs)
    print(key,'ini',ini,'n',len(recs),'fim',recs[-1]['saldo'],'mov',round(sum(r['valor'] for r in recs),2),'quebras',len(bad))
    for b in bad: print('   QUEBRA',b)
    for f in fin_lines[-6:]: print('   extra',f)
pickle.dump(ST,open(sys.argv[2],'wb'))
