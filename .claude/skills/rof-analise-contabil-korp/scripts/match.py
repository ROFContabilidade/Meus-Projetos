import pickle,sys
from collections import defaultdict
B=pickle.load(open(sys.argv[1],'rb'))['recs']; Z=pickle.load(open(sys.argv[2],'rb'))['recs']
b=defaultdict(float);z=defaultdict(float)
for r in B: b[r['data']]+=r['valor']
for r in Z: z[r['data']]+=r['deb']-r['cred']
for d in sorted(set(b)|set(z),key=lambda x:x[3:5]+x[:2]):
    df=round(z[d]-b[d],2)
    if abs(df)>0.004: print('DIA',d,'banco',round(b[d],2),'razao',round(z[d],2),'dif',df)
zl=[dict(r,v=round(r['deb']-r['cred'],2)) for r in Z]; used=set(); nb=[]
for r in B:
    k=next((i for i,x in enumerate(zl) if i not in used and abs(x['v']-r['valor'])<0.005 and x['data']==r['data']),None)
    if k is None: nb.append(r)
    else: used.add(k)
print('--- banco sem par exato no dia'); [print(r['data'],r['valor'],r['desc'],r['doc']) for r in nb]
print('--- razão sem par exato no dia'); [print(x['data'],x['lanc'],x['v'],x['cc'],x['obs'][:80]) for i,x in enumerate(zl) if i not in used]
