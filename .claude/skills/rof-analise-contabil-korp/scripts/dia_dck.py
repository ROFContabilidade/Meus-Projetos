import pickle,sys
Z=pickle.load(open('raz_2871.pkl','rb'))['recs']
for d in sys.argv[1:]:
    m=d[3:5];B=pickle.load(open(f'ext_{m}.pkl','rb'))['recs']
    bb=[r for r in B if r['data']==d]; zz=[dict(r,v=round(r['deb']-r['cred'],2)) for r in Z if r['data']==d]
    ub=set();uz=set()
    for i,r in enumerate(bb):
        k=next((j for j,x in enumerate(zz) if j not in uz and abs(x['v']-r['valor'])<.005),None)
        if k is not None: ub.add(i);uz.add(k)
    print('=====',d)
    for i,r in enumerate(bb):
        if i not in ub: print('  BANCO',r['valor'],r['desc'],r['doc'])
    for j,x in enumerate(zz):
        if j not in uz: print('  RAZAO',x['lanc'],x['v'],x['cc'],x['obs'][:90])
