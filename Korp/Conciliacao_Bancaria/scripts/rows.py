import json,sys,re
D=json.load(open(sys.argv[1]))
def rows(items):
    items=sorted(items,key=lambda i:i['y']); R=[]
    for it in items:
        if R and abs(it['y']-R[-1][0])< max(12,it['h']*0.5): R[-1][1].append(it)
        else: R.append([it['y'],[it]])
    return [(y,sorted(r,key=lambda i:i['x0'])) for y,r in R]
if __name__=='__main__':
    for k in sys.argv[2:]:
        print('=====',k)
        for y,r in rows(D[k]): print(int(y),' || '.join(f"{int(i['x0'])}:{i['t']}" for i in r))
