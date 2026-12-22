import sys,asyncio
import os
S=os.environ.get('KORP_TRABALHO','./'); sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lb import bal
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
N={k:bal(S+'bal3/'+f+'.xlsx')[1] for k,f in (('M','Matriz_11.26'),('F','Filial_11.26'),('C','Consolidado11_26'))}
for R in (N['F'],N['C']):  # ajuste do 148144 (452,90)
    for k in (3114,2230):
        cl=R[k]['cl'].split('.')
        for a in R.values():
            p=a['cl'].split('.')
            if cl[:len(p)]==p: a['ant']+=452.90; a['sal']+=452.90
assert abs(N['C'][3114]['sal']-281575.29)<0.005
def acc(*ks): return [round(sum(N[c][k]['sal'] for k in ks if k in N[c]),2) for c in 'MFC']
def grp(cl): return [round(sum(a['sal'] for a in N[c].values() if a['cl']==cl),2) for c in 'MFC']
def add(*v): return [round(sum(x),2) for x in zip(*v)]
def sub(a,*v): return [round(a[i]-sum(x[i] for x in v),2) for i in range(3)]
mens,dev,cons,ldu=acc(2283),acc(2284),acc(2281),acc(2280)
bruta=grp('3.1.1.1'); ded=grp('3.1.1.2'); liq=grp('3.1.1')
pj_d,pj_q,pj_c,soft=acc(3139),acc(3138),acc(3065),acc(2859)
a_dev=add(grp('3.1.2.2.1.1'),pj_d); a_sup=grp('3.1.2.2.1.2'); a_qua=add(grp('3.1.2.2.1.3'),pj_q); a_con=add(grp('3.1.2.2.1.5'),pj_c)
custo=grp('3.1.2'); assert abs(add(a_dev,a_sup,a_qua,a_con,soft)[2]-custo[2])<0.01
bruto=add(liq,custo)
com=grp('3.1.3.1'); com_p=grp('3.1.3.1.1'); com_o=sub(com,com_p)
adm=grp('3.1.3.2'); adm_p=grp('3.1.3.2.1'); adm_s=grp('3.1.3.2.2'); adm_g=grp('3.1.3.2.3')
oper=add(bruto,com,adm); rf,df=grp('3.1.3.3.2'),grp('3.1.3.3.1'); fin=grp('3.1.3.3'); res=grp('3')
assert abs(add(oper,fin)[2]-res[2])<0.01
RL=liq[2]
def br(v,d=2):
    t=f'{abs(v):,.{d}f}'.replace(',','X').replace('.',',').replace('X','.'); return ('−' if v<-0.004 else '')+t
# linhas: (tipo, nome, valores, explicação)
L=[('s','1. O que a empresa faturou',None,''),
('l','Mensalidades (receita recorrente)',mens,'Contratos que se repetem todo mês. É a base do negócio.'),
('l','Licença de uso (venda de LDU)',ldu,'Venda de licença; não se repete necessariamente.'),
('l','Consultoria e implantação',cons,'Serviço cobrado por projeto.'),
('l','Desenvolvimento sob encomenda',dev,'Serviço cobrado por projeto.'),
('g','Receita bruta',bruta,'Total das notas de serviço do mês.'),
('l','(−) PIS, COFINS e ISS',ded,'Impostos sobre a nota: PIS 3.408,38, COFINS 15.731,11 e ISS 11.204,21.'),
('t','Receita líquida',liq,'O que sobra da nota depois dos impostos. Base dos percentuais.'),
('s','2. Quanto custa entregar o serviço',None,''),
('l','Desenvolvimento',a_dev,f'Equipe CLT {br(-grp("3.1.2.2.1.1")[2])} + prestadores PJ {br(-pj_d[2])}.'),
('l','Suporte',a_sup,'Equipe CLT de atendimento ao cliente.'),
('l','Consultoria / CS interno',a_con,f'Equipe CLT {br(-grp("3.1.2.2.1.5")[2])} + consultores PJ {br(-pj_c[2])}.'),
('l','Qualidade (análise e testes)',a_qua,f'Equipe CLT {br(-grp("3.1.2.2.1.3")[2])} + PJ {br(-pj_q[2])}.'),
('l','Softwares, licenças e assinaturas',soft,'Ferramentas e infraestrutura usadas na entrega.'),
('g','Custo dos serviços',custo,'Tudo o que foi gasto para produzir e atender.'),
('t','Lucro bruto (sobra da operação)',bruto,'O que resta para pagar o comercial e a administração.'),
('s','3. Quanto custa vender e administrar',None,''),
('l','Equipe comercial',com_p,'Salários, comissões e encargos de quem vende.'),
('l','Marketing, telefone e viagens do comercial',com_o,'Publicidade 989,00, telefone 585,04 e deslocamento 916,63.'),
('l','Equipe administrativa',adm_p,'Salários, encargos e benefícios (inclui plano de saúde).'),
('l','Serviços de terceiros da administração',adm_s,'Gestão PJ 30.000,00, contabilidade 6.160,00, RH 2.132,63 e advocacia 1.518,00.'),
('l','Despesas gerais',adm_g,'Viagens, bens de pequeno valor, condomínio, sindicato, táxi e taxas.'),
('t','Resultado operacional',oper,'Resultado só da atividade, sem banco.'),
('s','4. Banco e aplicação',None,''),
('l','Rendimentos e juros recebidos',rf,'Aplicação Sicredi 2.720,05 e juros 147,51.'),
('l','(−) Tarifas bancárias',df,'Custo das contas.'),
('r','RESULTADO DE NOVEMBRO',res,'Prejuízo consolidado. Não há provisão de IRPJ e CSLL no mês.')]
# ---------- Excel ----------
wb=Workbook(); ws=wb.active; ws.title='DRE explicada'
NUM='#,##0.00;-#,##0.00;0.00'; H=PatternFill('solid',fgColor='14324A'); G=PatternFill('solid',fgColor='E3EEF6'); Sx=PatternFill('solid',fgColor='F2F2F2'); R_=PatternFill('solid',fgColor='FBE3E0'); line=Border(bottom=Side(style='hair',color='BBBBBB'))
ws.append(['KORP INFORMÁTICA – DRE explicada – novembro/2026']); ws['A1'].font=Font(bold=True,size=15,color='14324A')
ws.append(['Matriz 03.623.045/0001-00 e Filial 03.623.045/0002-91 – valores do balancete']); ws['A2'].font=Font(italic=True,color='555555'); ws.append([])
ws.append(['Linha','Matriz','Filial','Consolidado','% da receita líquida','O que é']); 
for c in ws[4]: c.font=Font(bold=True,color='FFFFFF'); c.fill=H; c.alignment=Alignment(horizontal='center',vertical='center')
for t,n,v,e in L:
    if t=='s':
        ws.append([n]); r=ws[ws.max_row]; 
        for i in range(1,7): ws.cell(ws.max_row,i).fill=Sx; ws.cell(ws.max_row,i).font=Font(bold=True,color='14324A')
        continue
    ws.append([n]+v+[v[2]/RL,e]); r=ws.max_row
    for i in range(1,7):
        c=ws.cell(r,i); c.border=line; c.alignment=Alignment(vertical='center',wrap_text=i in(1,6),indent=2 if i==1 and t=='l' else 0)
        if t in 'gtr': c.font=Font(bold=True)
        if t=='t': c.fill=G
        if t=='r': c.fill=R_
    for i in (2,3,4): ws.cell(r,i).number_format=NUM
    ws.cell(r,5).number_format='0.0%'
    ws.row_dimensions[r].height=30 if len(e)>68 else 18
for i,w in zip('ABCDEF',[46,15,15,16,13,72]): ws.column_dimensions[i].width=w
def page(s): s.page_setup.orientation='landscape'; s.page_setup.paperSize=9; s.sheet_properties.pageSetUpPr.fitToPage=True; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0
page(ws); ws.freeze_panes='B5'
for k,nome in (('M','Matriz'),('F','Filial'),('C','Consolidado')):
    s=wb.create_sheet('Balancete '+nome)
    s.append([f'KORP INFORMÁTICA – Balancete {nome} – 01/11/2026 a 30/11/2026']); s['A1'].font=Font(bold=True,size=14,color='14324A')
    s.append([{'M':'CNPJ 03.623.045/0001-00','F':'CNPJ 03.623.045/0002-91','C':'Matriz + Filial'}[k]]); s.append([])
    s.append(['Classificação','Conta','Descrição','Saldo anterior','Débito','Crédito','Saldo atual'])
    for c in s[4]: c.font=Font(bold=True,color='FFFFFF'); c.fill=H; c.alignment=Alignment(horizontal='center')
    for cod,a in sorted(N[k].items(),key=lambda x:[int(p) for p in x[1]['cl'].split('.')]):
        if not any(abs(a[x])>0.004 for x in ('ant','d','c','sal')): continue
        lv=a['cl'].count('.')
        s.append([a['cl'],cod,('   '*lv)+a['nm'].strip(),round(a['ant'],2),a['d'],a['c'],round(a['sal'],2)])
        for c in s[s.max_row]:
            c.border=line
            if c.column>3: c.number_format=NUM
            if a['sint']: c.font=Font(bold=True)
            if lv==0: c.fill=G
    for i,w in zip('ABCDEFG',[20,8,66,18,16,16,18]): s.column_dimensions[i].width=w
    page(s); s.freeze_panes='D5'; s.print_title_rows='4:4'
out='/home/user/Meus-Projetos/Korp/Analise_Balancete/'
wb.save(out+'Korp_DRE_e_Balancetes_11-2026.xlsx')
# ---------- PDF ----------
C=lambda v:v[2]
def waterfall():
    steps=[('Receita bruta',C(bruta),'t'),('Impostos',C(ded),'d'),('Desenvolvi-|mento',C(a_dev),'d'),('Suporte',C(a_sup),'d'),('Consultoria',C(a_con),'d'),('Qualidade',C(a_qua),'d'),('Softwares',C(soft),'d'),('Comercial',C(com),'d'),('Adminis-|tração',C(adm),'d'),('Banco',C(fin),'d'),('Resultado',C(res),'t')]
    W,Hh,top=720,250,18; mx=C(bruta); mn=min(0,C(res)); sc=(Hh-top-44)/(mx-mn); y=lambda v: top+(mx-v)*sc
    o=[f'<svg viewBox="0 0 {W} {Hh}" width="100%">',f'<line x1="0" x2="{W}" y1="{y(0)}" y2="{y(0)}" stroke="#8a96a3" stroke-width="1"/>']
    acc_=0; bw=44; gap=(W-bw*len(steps))/len(steps)
    for i,(n,v,t) in enumerate(steps):
        x=gap/2+i*(bw+gap)
        if t=='t': a,b=sorted([0,v]); col='#14324a' if v>0 else '#b3362b'; acc_=v if i==0 else acc_
        else:
            a,b=sorted([acc_,acc_+v]); col='#2f8f6b' if v>0 else '#d9776b'; acc_+=v
        o.append(f'<rect x="{x}" y="{y(b)}" width="{bw}" height="{max(1.5,(b-a)*sc)}" rx="2" fill="{col}"/>')
        lab=br(v/1000,1) if abs(v)>=1000 else br(v/1000,1)
        o.append(f'<text x="{x+bw/2}" y="{y(b)-4}" text-anchor="middle" font-size="10" fill="#222">{"+" if v>0 and t=="d" else ""}{lab}</text>')
        for j,p in enumerate(n.split('|')): o.append(f'<text x="{x+bw/2}" y="{Hh-20+j*11}" text-anchor="middle" font-size="10" fill="#445">{p}</text>')
    return ''.join(o)+'</svg>'
pct=lambda v: br(abs(v)/RL*100,1)
cem=[('Desenvolvimento',-C(a_dev),'#14324a'),('Suporte',-C(a_sup),'#2b5876'),('Consultoria',-C(a_con),'#4a7fa3'),('Administração',-C(adm),'#8d6a9f'),('Qualidade',-C(a_qua),'#76a6c4'),('Comercial',-C(com),'#c08a3e'),('Softwares',-C(soft),'#9aa9b5')]
tot=sum(v for _,v,_ in cem)
barra=''.join(f'<i style="width:{v/tot*100}%;background:{c}"></i>' for _,v,c in cem)
leg=''.join(f'<li><b style="background:{c}"></b>{n}<span>R$ {br(v/RL*100)}</span></li>' for n,v,c in cem)
pessoas=-(a_dev[2]+a_sup[2]+a_con[2]+a_qua[2])
rows=''
for t,n,v,e in L:
    if t=='s': rows+=f'<tr class="s"><td colspan="6">{n}</td></tr>'; continue
    rows+=f'<tr class="{t}"><td>{n}<small>{e}</small></td>'+''.join(f'<td class="n{" neg" if x<-0.004 and t in "tr" else ""}">{br(x)}</td>' for x in v)+f'<td class="n p">{br(v[2]/RL*100,1)}%</td></tr>'
css='''@page{size:A4;margin:11mm 11mm}*{box-sizing:border-box}body{font-family:"DejaVu Sans",Arial,sans-serif;color:#1c2630;margin:0;font-size:10.5px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{margin:0;font-size:22px;color:#14324a}.sub{color:#667;margin:2px 0 12px}h2{font-size:12.5px;color:#14324a;border-bottom:2px solid #14324a;padding-bottom:3px;margin:14px 0 8px}
.k{display:flex;gap:8px}.k div{flex:1;border:1px solid #d5dee6;border-radius:6px;padding:8px 10px}.k label{display:block;color:#667;font-size:9.5px}.k strong{font-size:17px;display:block;margin-top:2px}.k .bad{background:#fbe9e7;border-color:#e9b3ac}.k .bad strong{color:#b3362b}
.bar{display:flex;height:20px;border-radius:4px;overflow:hidden}.bar i{display:block}ul.leg{list-style:none;padding:0;margin:8px 0 0;columns:2;column-gap:28px}ul.leg li{display:flex;align-items:center;gap:6px;padding:2px 0}ul.leg b{width:9px;height:9px;border-radius:2px}ul.leg span{margin-left:auto}
.story p{margin:0 0 6px;padding-left:10px;border-left:3px solid #c5d5e2;line-height:1.45}
table{width:100%;border-collapse:collapse}th{background:#14324a;color:#fff;padding:5px;font-size:9.5px;text-align:right}th:first-child{text-align:left}td{padding:3px 5px;border-bottom:1px solid #e3e8ec;vertical-align:top}td.n{text-align:right;white-space:nowrap}td.p{color:#667}small{display:block;color:#6b7785;font-size:8.3px;margin-top:1px}
tr.l td:first-child{padding-left:14px}tr.g td{font-weight:bold}tr.t td{font-weight:bold;background:#e3eef6}tr.r td{font-weight:bold;background:#fbe3e0;font-size:11.5px}tr.s td{font-weight:bold;color:#14324a;background:#f3f4f5;padding-top:6px}td.neg{color:#b3362b}tr{page-break-inside:avoid}.nota{color:#667;font-size:8.5px;margin-top:8px}.br{page-break-before:always}'''
html=f'''<!doctype html><meta charset="utf-8"><style>{css}</style>
<h1>KORP · Resultado de novembro/2026</h1><div class="sub">Matriz e Filial consolidadas · valores em reais, conforme balancete</div>
<div class="k"><div><label>Receita bruta</label><strong>{br(bruta[2])}</strong></div><div><label>Receita líquida</label><strong>{br(RL)}</strong></div><div><label>Custos e despesas</label><strong>{br(-(custo[2]+com[2]+adm[2]))}</strong></div><div class="bad"><label>Resultado do mês</label><strong>{br(res[2])}</strong></div></div>
<h2>Do faturamento ao resultado (em R$ mil)</h2>{waterfall()}
<h2>De cada R$ 100 de receita líquida, quanto foi gasto</h2><div class="bar">{barra}</div><ul class="leg">{leg}</ul>
<p style="margin:6px 0 0">Total gasto: <b>R$ {br(tot/RL*100)}</b> para cada R$ 100. O banco devolveu R$ {br(fin[2]/RL*100)}; o prejuízo é de <b>R$ {br(-res[2]/RL*100)}</b> em cada R$ 100.</p>
<h2>Em poucas palavras</h2><div class="story">
<p><b>A receita recorrente não paga a equipe que entrega o serviço.</b> As mensalidades somam {br(mens[2])}; desenvolvimento, suporte, consultoria e qualidade custam {br(pessoas)}.</p>
<p><b>A operação quase empata antes da estrutura.</b> Sobram {br(bruto[2])} depois do custo ({pct(bruto[2])}% da receita líquida), para pagar {br(-(com[2]+adm[2]))} de comercial e administração.</p>
<p><b>A Filial fatura e a Matriz gasta.</b> Filial: lucro de {br(res[1])}. Matriz: prejuízo de {br(-res[0])}. Só o consolidado mostra o resultado real.</p>
<p><b>O custo do mês carrega provisões de férias e 13º</b> na qualidade e no CS interno (16.592,61).</p></div>
<div class="br"></div><h2 style="margin-top:0">DRE explicada – novembro/2026</h2>
<table><tr><th>Linha</th><th>Matriz</th><th>Filial</th><th>Consolidado</th><th>% rec. líq.</th></tr>{rows.replace('<td colspan="6">','<td colspan="5">')}</table>
<div class="nota">Fonte: balancetes de 01/11 a 30/11/2026 (Matriz, Filial e Consolidado). Percentual sobre a receita líquida consolidada. Documento gerencial.</div>'''
open(S+'v2/d.html','w').write(html)
print(br(res[2]),br(pessoas),br(bruto[2]))
