import sys,csv,glob
import os
S=os.environ.get('KORP_TRABALHO','./'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lb import bal
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
N={k:bal(S+'bal3/'+f+'.xlsx')[1] for k,f in (('M','Matriz_11.26'),('F','Filial_11.26'),('C','Consolidado11_26'))}
Y={k:bal(S+'bal4/'+k+'.xlsx')[1] for k in 'MFC'}
# ajuste 148144 (31/08): 452,90 sai do débito de 2230 e do crédito de 3114 (Filial e Consolidado)
def adj(R):
    for k in (3114,2230):
        if k not in R: continue
        cl=R[k]['cl'].split('.')
        for a in R.values():
            p=a['cl'].split('.')
            if cl[:len(p)]==p:
                a['ant']=round(a['ant']+452.90,2); a['sal']=round(a['sal']+452.90,2)
adj(N['F']); adj(N['C'])
assert abs(N['F'][3114]['sal']-281575.29)<0.005 and abs(N['F'][3114]['ant']-281542.31)<0.005
NUM='#,##0.00;-#,##0.00;0.00'
B=Font(bold=True); WH=Font(bold=True,color='FFFFFF'); H=PatternFill('solid',fgColor='1F4E78'); G=PatternFill('solid',fgColor='DDEBF7'); Ln=Border(bottom=Side(style='hair',color='BBBBBB'))
wb=Workbook()
def title(s,t,sub):
    s.append([t]); s['A1'].font=Font(bold=True,size=14); s.append([sub]); s['A2'].font=Font(italic=True,color='555555'); s.append([])
def header(s,vals):
    s.append(vals)
    for c in s[s.max_row]: c.font=WH; c.fill=H; c.alignment=Alignment(horizontal='center',vertical='center',wrap_text=True)
def line(s,vals,bold=False,fill=False,indent=0):
    s.append(vals); r=s[s.max_row]
    r[0].alignment=Alignment(indent=indent)
    for c in r:
        c.border=Ln
        if isinstance(c.value,(int,float)) and c.column>1: c.number_format=NUM
        if bold: c.font=B
        if fill: c.fill=G
def page(s,widths,land=True):
    for i,w in enumerate(widths): s.column_dimensions['ABCDEFGHIJ'[i]].width=w
    s.page_setup.orientation='landscape' if land else 'portrait'; s.page_setup.paperSize=9
    s.sheet_properties.pageSetUpPr.fitToPage=True; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0
def g(R,cl): return round(sum(a['sal'] for a in R.values() if a['cl']==cl),2)
CNPJ='KORP INFORMÁTICA – Matriz 03.623.045/0001-00 e Filial 03.623.045/0002-91'
# DRE contábil
def dre(s,D):
    header(s,['Demonstração do Resultado','Matriz','Filial','Consolidado'])
    def v(f): return [f(D[k]) for k in 'MFC']
    def L(n,f,**kw): line(s,[n]+v(f),**kw)
    c=lambda cl:(lambda R:g(R,cl))
    L('Receita bruta',c('3.1.1.1'),bold=True)
    L('(-) Deduções (PIS, COFINS, ISS)',c('3.1.1.2'),indent=1)
    L('(=) Receita líquida',c('3.1.1'),bold=True,fill=True)
    L('(-) Custo – folha e encargos (salários das áreas)',c('3.1.2.2.1'),indent=1)
    L('(-) Custo – terceiros, software e demais',lambda R:round(g(R,'3.1.2')-g(R,'3.1.2.2.1'),2),indent=1)
    L('(=) Lucro bruto',lambda R:round(g(R,'3.1.1')+g(R,'3.1.2'),2),bold=True,fill=True)
    L('(-) Despesas comerciais',c('3.1.3.1'),indent=1)
    L('(-) Despesas administrativas',c('3.1.3.2'),indent=1)
    L('(+/-) Resultado financeiro',c('3.1.3.3'),indent=1)
    L('(+/-) Outras receitas e despesas',lambda R:round(g(R,'3.1')-g(R,'3.1.1')-g(R,'3.1.2')-g(R,'3.1.3.1')-g(R,'3.1.3.2')-g(R,'3.1.3.3'),2),indent=1)
    L('(=) Resultado antes do IRPJ e da CSLL',c('3.1'),bold=True,fill=True)
    L('(-) Provisão IRPJ e CSLL',lambda R:round(g(R,'3')-g(R,'3.1'),2),indent=1)
    L('(=) RESULTADO LÍQUIDO',c('3'),bold=True,fill=True)
res=wb.active; res.title='Resumo e análise'
s=wb.create_sheet('DRE Novembro'); title(s,'DRE – 01/11/2026 a 30/11/2026',CNPJ); dre(s,N); page(s,[52,18,18,18],False)
s=wb.create_sheet('DRE Jan-Nov'); title(s,'DRE acumulada – 01/01/2026 a 30/11/2026',CNPJ); dre(s,Y); page(s,[52,18,18,18],False)
# formato do cliente (valores da planilha DRE_BI, recalculada)
s=wb.create_sheet('DRE formato cliente'); title(s,'DRE no formato do cliente – 11/2026',CNPJ)
header(s,['Linha','Matriz','Filial','Consolidado'])
rows=list(csv.reader(open(glob.glob(S+'rc/*DRE 11*.csv')[0])))[4:]
for r in rows:
    code=r[6]; tot=code in('RL','LB','EBITDA','LAIR','LL'); grp=code.startswith('G_')
    line(s,[r[0]]+[round(float(x or 0),2) for x in r[1:4]],bold=tot or grp,fill=tot,indent=0 if tot or grp else 2)
page(s,[66,16,16,16],False)
assert abs(float(rows[-1][3])-g(N['C'],'3'))<0.01
# balancetes
for k,nome in (('M','Matriz'),('F','Filial'),('C','Consolidado')):
    s=wb.create_sheet('Balancete '+nome); title(s,f'Balancete {nome} – 01/11/2026 a 30/11/2026',CNPJ)
    header(s,['Classificação','Conta','Descrição','Saldo anterior','Débito','Crédito','Saldo atual'])
    for cod,a in sorted(N[k].items(),key=lambda x:[int(p) for p in x[1]['cl'].split('.')]):
        if not any(abs(a[x])>0.004 for x in ('ant','d','c','sal')): continue
        lv=a['cl'].count('.')
        s.append([a['cl'],cod,a['nm'].strip(),a['ant'],a['d'],a['c'],a['sal']]); r=s[s.max_row]
        r[2].alignment=Alignment(indent=min(lv,8))
        for c in r:
            c.border=Ln
            if c.column>3: c.number_format=NUM
            if a['sint']: c.font=B
            if lv==0: c.fill=G
    page(s,[20,8,62,18,16,16,18]); s.freeze_panes='D5'; s.print_title_rows='4:4'
# resumo
title(res,'KORP – Análise de 11/2026',CNPJ+'  |  emitido em 22/12/2026')
header(res,['Indicador','Matriz','Filial','Consolidado'])
def q(n,f,**kw): line(res,[n]+[f(k) for k in 'MFC'],**kw)
line(res,['NOVEMBRO'],bold=True,fill=True)
q('Receita bruta',lambda k:g(N[k],'3.1.1.1'))
q('Deduções (PIS, COFINS, ISS)',lambda k:g(N[k],'3.1.1.2'))
q('Custos, despesas e resultado financeiro',lambda k:round(g(N[k],'3.1')-g(N[k],'3.1.1'),2))
q('Resultado líquido',lambda k:g(N[k],'3'),bold=True)
line(res,['JANEIRO A NOVEMBRO'],bold=True,fill=True)
q('Receita bruta',lambda k:g(Y[k],'3.1.1.1'))
q('Resultado antes do IRPJ e da CSLL',lambda k:g(Y[k],'3.1'))
q('Provisão IRPJ e CSLL',lambda k:round(g(Y[k],'3')-g(Y[k],'3.1'),2))
q('Resultado líquido',lambda k:g(Y[k],'3'),bold=True)
line(res,['SALDOS EM 30/11'],bold=True,fill=True)
def sal(k,c): return N[k][c]['sal'] if c in N[k] else 0
q('Banco Sicredi (2871)',lambda k:sal(k,2871)); q('Banco Itaú (3029)',lambda k:sal(k,3029)); q('Aplicação Sicredi (3114)',lambda k:sal(k,3114))
q('Transferência entre Matriz e Filial (2872)',lambda k:sal(k,2872))
q('Fornecedores (2230) – negativo = pago sem nota/adiantado',lambda k:sal(k,2230))
q('Mútuo DCK (3085) – a pagar',lambda k:sal(k,3085))
def T(t):
    res.append([]); res.append([t]); res.cell(res.max_row,1).font=Font(bold=True,size=12)
def P(t):
    res.append(['• '+t]); r=res.max_row; res.merge_cells(start_row=r,start_column=1,end_row=r,end_column=4)
    res.cell(r,1).alignment=Alignment(wrap_text=True,vertical='top'); res.row_dimensions[r].height=15*(1+len(t)//105)
T('Matriz')
P('Novembro: receita de 23.893,43 e prejuízo de 359.194,44. A Matriz concentra a maior parte dos custos e despesas e fatura pouco.')
P('Ano: receita líquida de 235.465,83 e prejuízo líquido de 5.771.975,85 (inclui 393.070,86 de provisão de IRPJ e CSLL).')
P('Fornecedores 2230 com saldo devedor de 166.651,74: há pagamentos sem nota. De novembro, 17 pagamentos somam 87.722,29 (conferir em dezembro se as notas entraram). O saldo que já vinha de outubro (80.072,74) ainda precisa ter a origem conferida.')
T('Filial')
P('Novembro: receita de 500.475,76 e lucro de 285.902,54. É onde está o faturamento (95% da receita do mês).')
P('Ano: receita líquida de 6.853.688,67 e lucro de 5.265.176,16.')
P('Aplicação Sicredi 3114: 281.575,29 em 30/11, igual ao extrato (após o ajuste do lançamento 148144, de 452,90).')
T('Consolidado')
P('Novembro: prejuízo de 73.291,90. Receita líquida de 494.025,49 contra custo dos serviços de 475.151,50 (96%): sobra 18.873,99 para cobrir 94.451,34 de despesas; o financeiro soma 2.285,45.')
P('Ano: prejuízo líquido de 506.799,69; antes do IRPJ e da CSLL, prejuízo de 113.728,83. Novembro suspende a estimativa, salvo adições líquidas acima desse valor (ainda não conferidas). Transcrever o balanço de suspensão no Diário e no LALUR até 30/12/2026.')
P('A conta 2872 (Matriz x Filial) se anula no consolidado. Por isso o resultado e os saldos devem ser lidos pelo consolidado.')
P('Pendências fora deste fechamento: DCK (conferir o mútuo e os lançamentos em aberto) e exclusão dos lançamentos a 1 centavo (148144, 151418, 153562, 154565).')
T('Observação sobre os saldos')
P('Os balancetes são os emitidos em 22/12/2026 antes do ajuste do 148144; nas abas, o ajuste de 452,90 (contas 3114 e 2230 da Filial e do Consolidado) já foi aplicado. O resultado não muda. Vale reemitir pelo sistema para o arquivo definitivo.')
page(res,[60,18,18,18],False)
wb.save('/home/user/Meus-Projetos/Korp/Analise_Balancete/Korp_DRE_Analise_Balancete_11-2026.xlsx')
for k in 'MFC': print(k,g(N[k],'3'),g(Y[k],'3'),round(g(N[k],'1')-g(N[k],'2')-g(N[k],'3'),2))
