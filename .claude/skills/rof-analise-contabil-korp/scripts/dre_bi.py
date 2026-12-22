import sys,re,unicodedata,xlrd
import os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lb import bal
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
S='/tmp/claude-0/s/491461864124/scratchpad/bal3/'
M=bal(S+'Matriz_11.26.xlsx')[1];F=bal(S+'Filial_11.26.xlsx')[1];C=bal(S+'Consolidado11_26.xlsx')[1]
s=xlrd.open_workbook('/home/user/Meus-Projetos/Korp/Analise_Balancete/Plano_de_Contas_Korp.xls',ignore_workbook_corruption=True).sheet_by_index(0)
acc={}
for i in range(1,s.nrows):
    r=s.row_values(i); h=[str(x) for x in r[:10] if x!='']; cl=str(r[10])
    if not h or '-' in h or not cl.startswith('3'): continue
    acc[int(float(h[0]))]=(cl,str(r[13]).strip())
for k,a in C.items():
    if a['cl'].startswith('3') and not a['sint']: acc.setdefault(k,(a['cl'],a['nm']))
def n(t): return ''.join(c for c in unicodedata.normalize('NFD',t.lower()) if not unicodedata.combining(c))
def has(t,*p): return any(re.search(x,t) for x in p)
def line(k,cl,nm):
    t=n(nm); u=lambda p: cl==p or cl.startswith(p+'.')
    fixed={2283:'MRR',2284:'RSD',2281:'RCI',2280:'RLDU',2567:'PIS',2568:'COF',2569:'ISS',3139:'PJD',3138:'PJQ',3065:'PJC',2859:'INF',2628:'CONT'}
    if k in fixed: return fixed[k]
    if u('3.7'): return 'IR' if has(t,'irpj','csll','contribuicao social','imposto de renda') else 'FORA'
    if u('3.1.1.1'): return 'ORB'
    if u('3.1.1'): return 'ODED'
    if has(t,'depreciac','amortizac'): return 'DEP'
    if u('3.1.2.2.1.1'): return 'FD'
    if u('3.1.2.2.1.2'): return 'FS'
    if u('3.1.2.2.1.3'): return 'FQ'
    if u('3.1.2.2.1.5'): return 'FC'
    if u('3.1.2'): return 'OCO'
    if u('3.1.3.3.1'): return 'DF'
    if u('3.1.3.3.2'): return 'RF'
    if u('3.1.3.1.1'): return 'COMIS' if 'comiss' in t else 'CLT'
    if u('3.1.3.2.1'): return 'FADM'
    if u('3.1.3.2.2'): return 'CADM'
    com=u('3.1.3.1')
    if has(t,'passage'): return 'PASS'
    if has(t,'estadia','hosped','hotel'): return 'EST'
    if has(t,'viage','taxi','deslocamento','combust','pedagio','estacionamento'): return 'VIAG'
    if has(t,'telefon'): return 'TELC' if com else 'TELA'
    if has(t,'software'): return 'SWC' if com else 'SWA'
    if com:
        if has(t,'publicidade','propaganda','marketing'): return 'MKT'
        if has(t,'evento','feira'): return 'EVE'
        return 'ODC'
    if u('3.1.3.2'):
        if has(t,'aluguel','alugueis'): return 'ALU'
        if has(t,'energia'): return 'ENE'
        if has(t,'condominio'): return 'CON'
        if has(t,'internet'): return 'NET'
        if has(t,'treinamento','curso'): return 'TRE'
        return 'ODA'
    return 'ORD'
# layout: (code, label, kind)  kind: l=linha, g=grupo(soma), t=total
L=[('G_RB','(=) RECEITA BRUTA TOTAL','g',['MRR','RSD','RCI','RLDU','ORB']),
('MRR','MRR – Receita Mensal Recorrente','l'),('RSD','RSD – Receita de Serviços de Desenvolvimento','l'),('RCI','RCI – Receita de Consultoria por Implantação','l'),('RLDU','RLDU – Receita com Licença de Uso','l'),('ORB','Outras receitas brutas (não está no modelo)','l'),
('G_DED','(=) Deduções e Impostos sobre Vendas','g',['PIS','COF','ISS','ODED']),('PIS','PIS','l'),('COF','COFINS','l'),('ISS','ISS','l'),('ODED','Outras deduções (não está no modelo)','l'),
('RL','(=) RECEITA LÍQUIDA TOTAL (NR)','t',['G_RB','G_DED']),
('G_CO','(-) CUSTOS OPERACIONAIS (CO)','g',['G_D','G_Q','G_S','G_C','G_OC']),
('G_D','Total Desenvolvedores','g',['FD','PJD']),('FD','Folha Desenvolvedores','l'),('PJD','PJ Desenvolvedores','l'),
('G_Q','Total Qualidade','g',['FQ','PJQ']),('FQ','Folha Qualidade','l'),('PJQ','PJ Qualidade','l'),
('G_S','Total Suporte','g',['FS','PJS']),('FS','Folha Suporte','l'),('PJS','PJ Suporte','l'),
('G_C','Total Consultores','g',['FC','PJC']),('FC','Folha Consultores (Implantação/Consultoria)','l'),('PJC','PJ Consultores','l'),
('G_OC','(=) Outros custos operacionais','g',['INF','FER','SW','OCO']),('INF','Infra de entrega (cloud/servidores) vinculada a produto/serviço','l'),('FER','Ferramentas de desenvolvimento/atendimento','l'),('SW','Softwares','l'),('OCO','Outros custos (não está no modelo)','l'),
('LB','(=) LUCRO BRUTO OPERACIONAL / MARGEM DE CONTRIBUIÇÃO','t',['RL','G_CO']),
('G_CA','(-) CUSTOS ADMINISTRATIVOS (CA)','g',['FADM','ALU','CONT','CADM','TRE','ENE','CON','TELA','NET','SWA','ODA']),
('FADM','Folha Administrativa / Diretoria / Financeiro / RH','l'),('ALU','Aluguel','l'),('CONT','Contabilidade','l'),('CADM','Consultoria Administrativa','l'),('TRE','Treinamentos','l'),('ENE','Energia Elétrica','l'),('CON','Condomínio','l'),('TELA','Telefonia','l'),('NET','Internet','l'),('SWA','Software','l'),('ODA','Outras despesas administrativas (não está no modelo)','l'),
('G_CC','(-) CUSTOS COMERCIAIS (CC)','g',['CLT','CPJ','COMIS','MKT','EVE','VIAG','EST','PASS','TELC','SWC','ODC']),
('CLT','Folha Comercial (Fixo CLT)','l'),('CPJ','Folha Comercial (Fixo PJ)','l'),('COMIS','Folha Comercial (Comissão)','l'),('MKT','Marketing','l'),('EVE','Eventos','l'),('VIAG','Despesas de Viagem','l'),('EST','Estadias','l'),('PASS','Passagens','l'),('TELC','Telefonia','l'),('SWC','Software','l'),('ODC','Outras despesas comerciais (não está no modelo)','l'),
('EBITDA','(=) EBITDA','t',['LB','G_CA','G_CC']),
('G_FIN','(=) RESULTADO FINANCEIRO','g',['RF','DF']),('RF','(+) Receitas Financeiras (Rendimentos/Juros)','l'),('DF','(-) Despesas Financeiras (Tarifas/Juros Passivos)','l'),
('ORD','Outras receitas e despesas (não está no modelo)','l'),
('LAIR','(=) LUCRO BRUTO','t',['EBITDA','G_FIN','ORD']),
('DEP','(-) Depreciação e Amortização','l'),('IR','(-) Provisão de IR e CSLL','l'),
('LL','(=) LUCRO LÍQUIDO','t',['LAIR','DEP','IR'])]
BI=dict(G_RB=524369.19,MRR=457481.19,RSD=11088,RCI=21800,RLDU=34000,G_DED=-30343.70,PIS=-3408.38,COF=-15731.11,ISS=-11204.21,RL=494025.49,G_CO=-527547.24,G_D=-371867.28,FD=-261004.82,PJD=-110862.46,G_Q=-25003.98,FQ=-18059.08,PJQ=-6944.90,G_S=-75137.88,FS=-75137.88,PJS=0,G_C=-43597.04,FC=0,PJC=-43597.04,G_OC=-11941.06,INF=-11941.06,FER=0,SW=0,LB=-33521.75,G_CA=-72766.26,FADM=-29284.47,ALU=0,CONT=-6160,CADM=-33650.63,TRE=0,ENE=0,CON=-3671.16,TELA=0,NET=0,SWA=0,G_CC=-18432.39,CLT=-6460.37,CPJ=0,COMIS=-4180.26,MKT=-989,EVE=0,VIAG=-6217.72,EST=0,PASS=0,TELC=-585.04,SWC=0,EBITDA=-124720.40,G_FIN=2285.45,RF=2867.56,DF=-582.11,LAIR=-122434.95,DEP=0,IR=0,LL=-122434.95)
labels={x[0]:x[1] for x in L}
grp={'G_D':'Desenvolvedores','G_Q':'Qualidade','G_S':'Suporte','G_C':'Consultores','G_CA':'Administrativo','G_CC':'Comercial','G_OC':'Outros custos','G_RB':'Receita','G_DED':'Deduções','G_FIN':'Financeiro'}
parent={c:grp[x[0]] for x in L if x[2]=='g' and x[0] in grp for c in x[3]}
wb=Workbook();d=wb.active;d.title='DRE 11-2026';p=wb.create_sheet('De-Para')
B=Font(bold=True);H=PatternFill('solid',fgColor='1F4E78');G=PatternFill('solid',fgColor='DDEBF7');Y=PatternFill('solid',fgColor='FFF2CC')
p.append(['Conta','Classificação','Nome da conta','Cód. linha','Grupo da DRE','Linha da DRE','Matriz 11/26','Filial 11/26','Consolidado 11/26','Observação'])
obs={3094:'',2647:'Conta administrativa; colocada em Viagem (Comercial), como o BI faz hoje',2680:'Conta administrativa; colocada em Viagem (Comercial), como o BI faz hoje'}
for k,(cl,nm) in sorted(acc.items(),key=lambda x:[int(v) for v in x[1][0].split('.')]):
    c=line(k,cl,nm)
    if c=='FORA': continue
    o=obs.get(k,'')
    if c=='FC': o='Grupo "Consultor/CS Interno": confirmar se é Consultores ou Suporte'
    mv=lambda R: round(R.get(k,{}).get('sal',0),2)
    p.append([k,cl,nm,c,parent.get(c,''),labels[c],mv(M),mv(F),mv(C),o])
last=p.max_row
for c in p[1]: c.font=Font(bold=True,color='FFFFFF');c.fill=H
for r in p.iter_rows(min_row=2):
    for c in r[6:9]: c.number_format='#,##0.00;-#,##0.00;-'
    if r[9].value or (r[5].value and 'não está' in r[5].value and r[8].value):
        for c in r: c.fill=Y
for i,w in zip('ABCDEFGHIJ',[8,19,46,9,16,52,14,14,16,70]): p.column_dimensions[i].width=w
p.freeze_panes='D2';p.auto_filter.ref=f'A1:J{last}'
d['A1']='KORP INFORMÁTICA – DRE (BI) – 01/11/2026 a 30/11/2026';d['A1'].font=Font(bold=True,size=13)
d['A2']='Valores vindos dos balancetes de 11/2026 pelo vínculo da aba De-Para'
d.append([]);d.append(['Linha da DRE','Matriz','Filial','Consolidado','BI de hoje','BI - Correto','Cód.'])
for c in d[4]: c.font=Font(bold=True,color='FFFFFF');c.fill=H
pos={x[0]:5+i for i,x in enumerate(L)}
for i,x in enumerate(L):
    r=5+i;code,lab,kind=x[0],x[1],x[2];d.cell(r,1,lab);d.cell(r,7,code)
    for col,src,letter in ((2,'G','B'),(3,'H','C'),(4,'I','D')):
        if kind=='l': f=f"=SUMIF('De-Para'!$D$2:$D${last},$G{r},'De-Para'!{src}$2:{src}${last})"
        else: f='='+'+'.join(f'{letter}{pos[c]}' for c in x[3])
        d.cell(r,col,f)
    if code in BI: d.cell(r,5,BI[code])
    d.cell(r,6,f'=E{r}-D{r}')
    for col in range(2,7): d.cell(r,col).number_format='#,##0.00;-#,##0.00;0.00'
    if kind!='l':
        for col in range(1,7):
            d.cell(r,col).font=B
            if kind=='t': d.cell(r,col).fill=G
    else: d.cell(r,1).alignment=Alignment(indent=2)
for i,w in zip('ABCDEFG',[66,15,15,16,15,15,9]): d.column_dimensions[i].width=w
d.freeze_panes='B5'
d.page_setup.orientation='landscape';d.page_setup.fitToWidth=1;d.page_setup.fitToHeight=0;d.sheet_properties.pageSetUpPr.fitToPage=True
wb.save('/home/user/Meus-Projetos/Korp/Analise_Balancete/DRE_BI_Korp_11-2026.xlsx')
