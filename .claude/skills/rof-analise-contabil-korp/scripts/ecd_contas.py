import sys
def parse(fn, contas=('3085','3086')):
    out=[]; cur=None; sal={}
    for line in open(fn,encoding='latin-1'):
        p=line.rstrip('\n').split('|')
        if len(p)<2: continue
        r=p[1]
        if r=='I150': per=(p[2],p[3])
        elif r=='I155' and p[2] in contas:
            sal.setdefault(p[2],[]).append((per,p[4],p[5],p[6],p[7],p[8],p[9]))
        elif r=='I200': cur=(p[2],p[3],p[5])
        elif r=='I250' and p[2] in contas:
            v=float(p[4].replace('.','').replace(',','.'))
            out.append((cur[1],cur[0],p[2],v if p[5]=='D' else -v,p[8],cur[2]))
    return out,sal
fn=sys.argv[1]
out,sal=parse(fn)
for c,l in sal.items():
    print('SALDOS',c)
    for x in l: print('  ',x)
for x in out: print(x[0][4:]+x[0][2:4]+x[0][:2], x[1], x[2], f'{x[3]:>12,.2f}', x[5], x[4][:90])
