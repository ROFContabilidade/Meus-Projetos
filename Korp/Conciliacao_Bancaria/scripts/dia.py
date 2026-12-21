import pickle,sys
B=pickle.load(open(sys.argv[1],'rb')); Z=pickle.load(open(sys.argv[2],'rb')); pre=sys.argv[3]
for d in sys.argv[4].split(','):
    print('=====',d)
    for r in B[f'{pre}_{d[3:5]}']['recs']:
        if r['data']==d: print(f"  BANCO {r['valor']:>11.2f}  {r['desc'][:60]} {r['doc']}")
    for r in Z['recs']:
        if r['data']==d: print(f"  RAZAO {r['deb']-r['cred']:>11.2f}  {r['lanc']} {r['cc']:6} {r['obs'][:90]}")
