from openpyxl import load_workbook
def bal(f):
    w=load_workbook(f,data_only=True).active; R={}; I=None; head=[]
    for r in w.iter_rows(values_only=True):
        if I is None:
            if 'Classificação' in r: I={h:i for i,h in enumerate(r) if h}
            else: head.append(' '.join(str(x) for x in r if x))
            continue
        if r[I['Conta']] in (None,''): continue
        def v(k):
            x=r[I[k]]
            if isinstance(x,str):
                n='(' in x or x.strip().startswith('-'); y=''.join(c for c in x if c.isdigit() or c=='.'); x=float(y or 0)*(-1 if n else 1)
            return float(x or 0)
        R[int(float(r[I['Conta']]))]=dict(cl=str(r[I['Classificação']]).strip(),nm=r[I['Descrição Conta']],ant=v('Saldo Anterior'),d=v('Débito'),c=v('Crédito'),sal=v('Saldo Atual'),sint=r[I['Sintético']]=='Sim')
    return head,R
