import re,sys
from decimal import Decimal as D
LIQ_ANT=D(sys.argv[3]); RDB_INI=D(sys.argv[4]); MES=sys.argv[5]
rows=[l.rstrip('\n').split('|') for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
out=['|0000|68396130000129|']; ent=sai=D(0); rdb=RDB_INI; pago188=D(0)
rec=[];ret=[];alert=[]
def lan(d,deb,cre,v,h):
    out.append('|6000|X||||'); out.append(f'|6100|{d}|{deb}|{cre}|{str(v).replace(".",",")}||{h}||||')
for d,h,v in rows:
    v=D(v.replace('.','').replace(',','.')); a=abs(v); u=h.upper()
    if v>0: ent+=a
    else: sai+=a
    if u.startswith('APLICAÇÃO RDB'): rdb+=a; lan(d,11,8,a,h)
    elif u.startswith('RESGATE RDB'):
        rdb-=a; lan(d,8,11,a,h)
    elif v>0:
        if 'LUCAS ZEN' in u and 'NU PAGAMENTOS' in u: lan(d,8,526,a,h); ret.append((d,-a,'526 devolução'))
        else: lan(d,8,504,a,h); rec.append((d,h.split(' - ')[1],a))
    elif 'LUCAS ZEN' in u:
        p=min(a,max(D(0),LIQ_ANT-pago188)); x=a-p
        if p: lan(d,188,8,p,h); pago188+=p; ret.append((d,p,'188 pró-labore a pagar (saldo da conta)'))
        if x: lan(d,526,8,x,h); ret.append((d,x,'526 adiantamento'))
    elif 'DAS-SIMPLES' in u: lan(d,479,8,a,h)
    elif 'DARF' in u: lan(d,191,8,a,h)
    elif 'ROF CONTABILIDADE' in u: lan(d,510,8,a,h)
    elif re.search('INOVE BEACH|CARPE DIEM|SOCIAL FIT|FOURBIO',u): lan(d,467,8,a,h)
    else: lan(d,362,8,a,h); alert.append((d,h.split(' - ')[1],a))
if rdb<0: lan(MES,11,432,-rdb,'Rendimento RDB'); rdb=D(0)
open(sys.argv[2],'w',encoding='utf-8',newline='\r\n').write('\n'.join(out)+'\n')
print('entradas',ent,'saidas',sai,'confere',ent==sai,'| saldo 11 em 31/10',rdb)
print('RECEBIMENTOS'); [print(*r,sep=' | ') for r in rec]; print('TOTAL',sum(r[2] for r in rec))
print('RETIRADAS'); [print(*r,sep=' | ') for r in ret]; print('TOTAL',sum(r[1] for r in ret))
print('362 ALERTA',alert)
