import pickle,sys
from collections import defaultdict
B=pickle.load(open(sys.argv[1],'rb')); Z=pickle.load(open(sys.argv[2],'rb'))
pre=sys.argv[3]
b=defaultdict(float); z=defaultdict(float)
for m in ('09','10','11'):
    for r in B[f'{pre}_{m}']['recs']: b[r['data']]+=r['valor']
for r in Z['recs']: z[r['data']]+=r['deb']-r['cred']
key=lambda d:(d[6:],d[3:5],d[:2])
ac=0
for d in sorted(set(b)|set(z),key=key):
    df=round(z[d]-b[d],2)
    if abs(df)>0.005: ac=round(ac+df,2); print(d,f"banco {b[d]:>12.2f} razao {z[d]:>12.2f} dif {df:>11.2f} acum {ac:>11.2f}")
