#!/usr/bin/env python3
"""Passo 4 - DRE no modelo do cliente, De-Para conta -> linha e aba 'Vincular contas' (compara com o DRE (BI) do sistema)."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comum import *
import xlrd
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
c=config(); V=visoes(c); nomes=list(V); cons=V[nomes[-1]]; nv=len(nomes); BI=c.get('bi_hoje',{}); JA=c.get('ja_vinculadas',{})
acc={}
s=xlrd.open_workbook(c['plano_de_contas'],ignore_workbook_corruption=True,logfile=open(os.devnull,'w')).sheet_by_index(0)
for i in range(1,s.nrows):
    r=s.row_values(i); h=[str(x) for x in r[:10] if x!='']; cl=str(r[10])
    if h and '-' not in h and cl.startswith('3'): acc[int(float(h[0]))]=(cl,str(r[13]).strip())
for R in V.values():
    for k,a in R.items():
        if a['cl'].startswith('3') and not a['sint']: acc.setdefault(k,(a['cl'],a['nm']))
L=[x.split('|') for x in '''G_RB|(=) RECEITA BRUTA TOTAL|MRR,RSD,RCI,RLDU,ORB
MRR|MRR – Receita Mensal Recorrente
RSD|RSD – Receita de Serviços de Desenvolvimento
RCI|RCI – Receita de Consultoria por Implantação
RLDU|RLDU – Receita com Licença de Uso
ORB|Outras receitas brutas (não está no modelo)
G_DED|(=) Deduções e Impostos sobre Vendas|PIS,COF,ISS,ODED
PIS|PIS
COF|COFINS
ISS|ISS
ODED|Outras deduções (não está no modelo)
RL|(=) RECEITA LÍQUIDA TOTAL (NR)|G_RB,G_DED
G_CO|(-) CUSTOS OPERACIONAIS (CO)|G_D,G_Q,G_S,G_C,G_OC
G_D|Total Desenvolvedores|FD,PJD
FD|Folha Desenvolvedores
PJD|PJ Desenvolvedores
G_Q|Total Qualidade|FQ,PJQ
FQ|Folha Qualidade
PJQ|PJ Qualidade
G_S|Total Suporte|FS,PJS
FS|Folha Suporte
PJS|PJ Suporte
G_C|Total Consultores|FC,PJC
FC|Folha Consultores (Implantação/Consultoria)
PJC|PJ Consultores
G_OC|(=) Outros custos operacionais|INF,FER,SW,OCO
INF|Infra de entrega (cloud/servidores) vinculada a produto/serviço
FER|Ferramentas de desenvolvimento/atendimento
SW|Softwares
OCO|Outros custos (não está no modelo)
LB|(=) LUCRO BRUTO OPERACIONAL / MARGEM DE CONTRIBUIÇÃO|RL,G_CO
G_CA|(-) CUSTOS ADMINISTRATIVOS (CA)|FADM,ALU,CONT,CADM,TRE,ENE,CON,TELA,NET,SWA,ODA
FADM|Folha Administrativa / Diretoria / Financeiro / RH
ALU|Aluguel
CONT|Contabilidade
CADM|Consultoria Administrativa
TRE|Treinamentos
ENE|Energia Elétrica
CON|Condomínio
TELA|Telefonia
NET|Internet
SWA|Software
ODA|Outras despesas administrativas (não está no modelo)
G_CC|(-) CUSTOS COMERCIAIS (CC)|CLT,CPJ,COMIS,MKT,EVE,VIAG,EST,PASS,TELC,SWC,ODC
CLT|Folha Comercial (Fixo CLT)
CPJ|Folha Comercial (Fixo PJ)
COMIS|Folha Comercial (Comissão)
MKT|Marketing
EVE|Eventos
VIAG|Despesas de Viagem
EST|Estadias
PASS|Passagens
TELC|Telefonia
SWC|Software
ODC|Outras despesas comerciais (não está no modelo)
EBITDA|(=) EBITDA|LB,G_CA,G_CC
G_FIN|(=) RESULTADO FINANCEIRO|RF,DF
RF|(+) Receitas Financeiras (Rendimentos/Juros)
DF|(-) Despesas Financeiras (Tarifas/Juros Passivos)
ORD|Outras receitas e despesas (não está no modelo)
LAIR|(=) LUCRO BRUTO|EBITDA,G_FIN,ORD
DEP|(-) Depreciação e Amortização
IR|(-) Provisão de IR e CSLL
LL|(=) LUCRO LÍQUIDO|LAIR,DEP,IR'''.split('\n')]
rot={x[0]:x[1] for x in L}; TOTAIS={'RL','LB','EBITDA','LAIR','LL'}
linhas=[]
for k,(cl,nome) in sorted(acc.items(),key=lambda x:ordem(x[1][0])):
    cod=linha_dre(k,cl,nome)
    if cod!='FORA': linhas.append([k,cl,nome,cod,rot[cod]]+[round(V[n].get(k,{}).get('sal',0),2) for n in nomes])
soma=lambda cod: round(sum(r[-1] for r in linhas if r[3]==cod),2)
NUM='#,##0.00;-#,##0.00;0.00'; F=lambda x:PatternFill('solid',fgColor=x); H=F('14324A'); G=F('DDEBF7'); line=Border(bottom=Side(style='hair',color='BBBBBB'))
wb=Workbook(); d=wb.active; d.title='DRE'; v=wb.create_sheet('Vincular contas'); p=wb.create_sheet('De-Para')
def cab(ws,vals):
    ws.append(vals)
    for x in ws[ws.max_row]: x.font=Font(bold=True,color='FFFFFF'); x.fill=H
p.append(['Conta','Classificação','Nome da conta','Cód. linha','Linha da DRE']+nomes)
for x in p[1]: x.font=Font(bold=True,color='FFFFFF'); x.fill=H
for r in linhas: p.append(r)
for row in p.iter_rows(min_row=2):
    for x in row[5:]: x.number_format=NUM
for i,w in zip('ABCDEFGH',[8,19,46,9,52,14,14,16]): p.column_dimensions[i].width=w
p.freeze_panes='D2'; p.auto_filter.ref=p.dimensions; n=p.max_row
d.append([f"{c['empresa']} – DRE (modelo do cliente) – {c['mes']}"]); d['A1'].font=Font(bold=True,size=13); d.append([]); cab(d,['Linha da DRE']+nomes)
pos={x[0]:4+i for i,x in enumerate(L)}; col='ABCDEFGH'
for i,x in enumerate(L):
    r=4+i; d.cell(r,1,x[1])
    for j in range(nv):
        src=col[5+j]
        d.cell(r,2+j,'='+'+'.join(f'{col[1+j]}{pos[k]}' for k in x[2].split(',')) if len(x)>2 else f"=SUMIF('De-Para'!$D$2:$D${n},\"{x[0]}\",'De-Para'!{src}$2:{src}${n})").number_format=NUM
    for j in range(nv+1):
        cel=d.cell(r,1+j)
        if len(x)>2: cel.font=Font(bold=True)
        if x[0] in TOTAIS: cel.fill=G
    if len(x)==2: d.cell(r,1).alignment=Alignment(indent=2)
d.column_dimensions['A'].width=66
for j in range(nv): d.column_dimensions[col[1+j]].width=16
v.append([f"O que vincular na DRE (BI) do sistema – {c['mes']}"]); v['A1'].font=Font(bold=True,size=14)
v.append(['Siga de cima para baixo. Marque x em "Feito". No fim o DRE (BI) tem de bater com o balancete.']); v.append([])
cab(v,['Feito','Ação','Conta','Nome da conta','Classificação','Valor no mês'])
dv=DataValidation(type='list',formula1='"x"',allow_blank=True); v.add_data_validation(dv); passo=0; vinc=0
for x in L:
    cod=x[0]
    if len(x)>2: continue
    total=soma(cod); tem_bi=cod in BI
    if BI:
        if abs(abs(total)-abs(BI.get(cod,0)))<0.01: continue
        modo='criar' if not tem_bi else 'somar' if cod in JA else 'todas' if BI[cod]==0 else 'trocar'
    else:
        if not any(r[3]==cod and abs(r[-1])>0.004 for r in linhas): continue
        modo='novo'
    contas=[r for r in linhas if r[3]==cod and (modo!='criar' or abs(r[-1])>0.004)]
    if not contas: continue
    passo+=1; v.append([]); v.append([f'{passo}. {x[1]}']); v.cell(v.max_row,1).font=Font(bold=True,size=12)
    v.append(['',{'criar':'CRIE esta linha no modelo e vincule as contas.','somar':'Acrescente as contas marcadas VINCULAR.','todas':'A linha está zerada: vincule todas.','trocar':'APAGUE o vínculo atual desta linha e vincule só as contas abaixo.','novo':'Vincule as contas abaixo.'}[modo]]); v.cell(v.max_row,2).font=Font(bold=True)
    ini=v.max_row+1
    for r in sorted(contas,key=lambda r:(abs(r[-1])<=0.004,ordem(r[1]))):
        tem=abs(r[-1])>0.004
        acao='Já está (só conferir)' if r[0] in JA.get(cod,[]) else 'VINCULAR' if tem else 'Vincular também (sem valor no mês)'
        vinc+=acao=='VINCULAR'
        v.append(['',acao,r[0],r[2],r[1],r[-1]]); dv.add(v.cell(v.max_row,1)); v.cell(v.max_row,6).number_format=NUM
        for j in range(1,7): v.cell(v.max_row,j).border=line
        if acao=='VINCULAR': v.cell(v.max_row,2).fill=F('BDD7EE' if modo=='trocar' else 'F8CBAD')
        if not tem:
            for j in range(1,7): v.cell(v.max_row,j).font=Font(color='808080')
    v.append(['','','','Total que a linha tem de mostrar','',f'=SUM(F{ini}:F{v.max_row})']); v.cell(v.max_row,6).number_format=NUM
for i,w in zip('ABCDEF',[8,36,9,52,19,16]): v.column_dimensions[i].width=w
v.freeze_panes='A5'
for ws in (d,v,p): ws.page_setup.orientation='landscape'; ws.sheet_properties.pageSetUpPr.fitToPage=True; ws.page_setup.fitToWidth=1; ws.page_setup.fitToHeight=0
out=os.path.join(c['saida'],f"DRE_BI_{c['empresa']}_{c['mes'].replace('/','-')}.xlsx"); wb.save(out)
res=round(sum(r[-1] for r in linhas),2); assert abs(res-grupo(cons,'3'))<0.01,(res,grupo(cons,'3'))
print(out,'| resultado',br(res),'= balancete | passos',passo,'| contas a VINCULAR',vinc)
