#!/usr/bin/env python3
"""Passo 5 - DRE explicada (PDF + Excel) e balancetes do mês. Última visão do config = consolidado (ou a empresa única)."""
import sys,os,subprocess; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from comum import *
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
c=config(); CFG=c; N=visoes(c); K=list(N); NV=len(K); U=NV-1
MES=c['mes']; EMP=c['empresa']; TAG=MES.replace('/','-')
def acc(*ks): return [round(sum(N[v].get(k,{}).get('sal',0) for k in ks),2) for v in K]
def grp(cl): return [grupo(N[v],cl) for v in K]
def add(*v): return [round(sum(x),2) for x in zip(*v)]
def sub(a,*v): return [round(a[i]-sum(x[i] for x in v),2) for i in range(NV)]
def top(prefixo,n=4,extra=()):
    R=N[K[U]]; L=[(a['sal'],a['nm']) for k,a in R.items() if not a['sint'] and (a['cl'].startswith(prefixo+'.') or k in extra) and abs(a['sal'])>0.004]
    L.sort(key=lambda x:-abs(x[0])); return ', '.join(f"{nm} {br(abs(v))}" for v,nm in L[:n])+('.' if L else 'Sem movimento no mês.')
mens,dev,cons,ldu=acc(2283),acc(2284),acc(2281),acc(2280)
bruta=grp('3.1.1.1'); ded=grp('3.1.1.2'); liq=grp('3.1.1')
pj_d,pj_q,pj_c,soft=acc(3139),acc(3138),acc(3065),acc(2859)
a_dev=add(grp('3.1.2.2.1.1'),pj_d); a_sup=grp('3.1.2.2.1.2'); a_qua=add(grp('3.1.2.2.1.3'),pj_q); a_con=add(grp('3.1.2.2.1.5'),pj_c)
custo=grp('3.1.2'); assert abs(add(a_dev,a_sup,a_qua,a_con,soft)[U]-custo[U])<0.01
bruto=add(liq,custo)
com=grp('3.1.3.1'); com_p=grp('3.1.3.1.1'); com_o=sub(com,com_p)
adm=grp('3.1.3.2'); adm_p=grp('3.1.3.2.1'); adm_s=grp('3.1.3.2.2'); adm_g=grp('3.1.3.2.3')
oper=add(bruto,com,adm); rf,df=grp('3.1.3.3.2'),grp('3.1.3.3.1'); fin=grp('3.1.3.3'); res=grp('3')
assert abs(add(oper,fin)[U]-res[U])<0.01
RL=liq[U] or 1
outras_rec=sub(bruta,mens,dev,cons,ldu)
outros_custo=sub(custo,a_dev,a_sup,a_qua,a_con,soft)
outras=sub(res,oper,fin)
L=[('s','1. O que a empresa faturou',None,''),
('l','Mensalidades (receita recorrente)',mens,'Contratos que se repetem todo mês.'),
('l','Licença de uso (venda de LDU)',ldu,'Venda de licença; não se repete necessariamente.'),
('l','Consultoria e implantação',cons,'Serviço cobrado por projeto.'),
('l','Desenvolvimento sob encomenda',dev,'Serviço cobrado por projeto.'),
('l','Outras receitas',outras_rec,'Demais contas de receita.'),
('g','Receita bruta',bruta,'Total faturado no mês.'),
('l','(−) Impostos sobre a venda',ded,top('3.1.1.2')),
('t','Receita líquida',liq,'O que sobra da nota depois dos impostos. Base dos percentuais.'),
('s','2. Quanto custa entregar o serviço',None,''),
('l','Desenvolvimento',a_dev,'Equipe CLT e prestadores PJ.'),
('l','Suporte',a_sup,'Equipe de atendimento ao cliente.'),
('l','Consultoria / CS interno',a_con,'Equipe CLT e consultores PJ.'),
('l','Qualidade (análise e testes)',a_qua,'Equipe CLT e PJ.'),
('l','Softwares, licenças e assinaturas',soft,'Ferramentas e infraestrutura usadas na entrega.'),
('l','Outros custos',outros_custo,'Custos fora das áreas acima.'),
('g','Custo dos serviços',custo,'Tudo o que foi gasto para produzir e atender.'),
('t','Lucro bruto (sobra da operação)',bruto,'O que resta para pagar o comercial e a administração.'),
('s','3. Quanto custa vender e administrar',None,''),
('l','Equipe comercial',com_p,'Salários, comissões e encargos de quem vende.'),
('l','Outras despesas comerciais',com_o,top('3.1.3.1.2')),
('l','Equipe administrativa',adm_p,'Salários, encargos e benefícios.'),
('l','Serviços de terceiros da administração',adm_s,top('3.1.3.2.2')),
('l','Despesas gerais',adm_g,top('3.1.3.2.3')),
('t','Resultado operacional',oper,'Resultado só da atividade, sem banco.'),
('s','4. Banco e aplicação',None,''),
('l','Receitas financeiras',rf,top('3.1.3.3.2')),
('l','(−) Despesas financeiras',df,top('3.1.3.3.1')),
('l','Outras receitas, despesas e IRPJ/CSLL',outras,'Não operacionais e provisões, quando houver.'),
('r',f'RESULTADO DO MÊS',res,'Prejuízo.' if res[U]<0 else 'Lucro.')]
L=[x for x in L if x[0]!='l' or any(abs(v)>0.004 for v in x[2])]
# ---------- Excel ----------
wb=Workbook(); ws=wb.active; ws.title='DRE explicada'
NUM='#,##0.00;-#,##0.00;0.00'; H=PatternFill('solid',fgColor='14324A'); G=PatternFill('solid',fgColor='E3EEF6'); Sx=PatternFill('solid',fgColor='F2F2F2'); R_=PatternFill('solid',fgColor='FBE3E0'); line=Border(bottom=Side(style='hair',color='BBBBBB'))
ws.append([f'{EMP} – DRE explicada – {MES}']); ws['A1'].font=Font(bold=True,size=15,color='14324A')
ws.append([CFG.get('cnpj','')+' – valores do balancete']); ws['A2'].font=Font(italic=True,color='555555'); ws.append([])
ws.append(['Linha']+K+['% da receita líquida','O que é'])
for c in ws[4]: c.font=Font(bold=True,color='FFFFFF'); c.fill=H; c.alignment=Alignment(horizontal='center',vertical='center')
for t,n,v,e in L:
    if t=='s':
        ws.append([n]); r=ws[ws.max_row]; 
        for i in range(1,NV+4): ws.cell(ws.max_row,i).fill=Sx; ws.cell(ws.max_row,i).font=Font(bold=True,color='14324A')
        continue
    ws.append([n]+v+[v[U]/RL,e]); r=ws.max_row
    for i in range(1,NV+4):
        c=ws.cell(r,i); c.border=line; c.alignment=Alignment(vertical='center',wrap_text=i in(1,NV+3),indent=2 if i==1 and t=='l' else 0)
        if t in 'gtr': c.font=Font(bold=True)
        if t=='t': c.fill=G
        if t=='r': c.fill=R_
    for i in range(2,NV+2): ws.cell(r,i).number_format=NUM
    ws.cell(r,NV+2).number_format='0.0%'
    ws.row_dimensions[r].height=30 if len(e)>68 else 18
for i,w in zip('ABCDEFGH',[46]+[16]*NV+[13,72]): ws.column_dimensions[i].width=w
def page(s): s.page_setup.orientation='landscape'; s.page_setup.paperSize=9; s.sheet_properties.pageSetUpPr.fitToPage=True; s.page_setup.fitToWidth=1; s.page_setup.fitToHeight=0
page(ws); ws.freeze_panes='B5'
for nome in K:
    s=wb.create_sheet('Balancete '+nome)
    s.append([f'{EMP} – Balancete {nome} – {MES}']); s['A1'].font=Font(bold=True,size=14,color='14324A')
    s.append([CFG.get('cnpj','')]); s.append([])
    s.append(['Classificação','Conta','Descrição','Saldo anterior','Débito','Crédito','Saldo atual'])
    for c in s[4]: c.font=Font(bold=True,color='FFFFFF'); c.fill=H; c.alignment=Alignment(horizontal='center')
    for cod,a in sorted(N[nome].items(),key=lambda x:[int(p) for p in x[1]['cl'].split('.')]):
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
out=CFG['saida']
wb.save(os.path.join(out,f'{EMP}_DRE_e_Balancetes_{TAG}.xlsx'))
# ---------- PDF ----------
C=lambda v:v[U]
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
        lab=br(v/1000,1)
        o.append(f'<text x="{x+bw/2}" y="{y(b)-4}" text-anchor="middle" font-size="10" fill="#222">{"+" if v>0 and t=="d" else ""}{lab}</text>')
        for j,p in enumerate(n.split('|')): o.append(f'<text x="{x+bw/2}" y="{Hh-20+j*11}" text-anchor="middle" font-size="10" fill="#445">{p}</text>')
    return ''.join(o)+'</svg>'
pct=lambda v: br(abs(v)/RL*100,1)
cem=[x for x in [('Desenvolvimento',-C(a_dev),'#14324a'),('Suporte',-C(a_sup),'#2b5876'),('Consultoria',-C(a_con),'#4a7fa3'),('Administração',-C(adm),'#8d6a9f'),('Qualidade',-C(a_qua),'#76a6c4'),('Comercial',-C(com),'#c08a3e'),('Softwares',-C(soft),'#9aa9b5'),('Outros custos',-C(outros_custo),'#c5ccd3')] if x[1]>0.004]
tot=sum(v for _,v,_ in cem) or 1
barra=''.join(f'<i style="width:{v/tot*100}%;background:{c}"></i>' for _,v,c in cem)
leg=''.join(f'<li><b style="background:{c}"></b>{n}<span>R$ {br(v/RL*100)}</span></li>' for n,v,c in cem)
pessoas=-(a_dev[U]+a_sup[U]+a_con[U]+a_qua[U])
rows=''
for t,n,v,e in L:
    if t=='s': rows+=f'<tr class="s"><td colspan="6">{n}</td></tr>'; continue
    rows+=f'<tr class="{t}"><td>{n}<small>{e}</small></td>'+''.join(f'<td class="n{" neg" if x<-0.004 and t in "tr" else ""}">{br(x)}</td>' for x in v)+f'<td class="n p">{br(v[U]/RL*100,1)}%</td></tr>'
css='''@page{size:A4;margin:11mm 11mm}*{box-sizing:border-box}body{font-family:"DejaVu Sans",Arial,sans-serif;color:#1c2630;margin:0;font-size:10.5px;-webkit-print-color-adjust:exact;print-color-adjust:exact}
h1{margin:0;font-size:22px;color:#14324a}.sub{color:#667;margin:2px 0 12px}h2{font-size:12.5px;color:#14324a;border-bottom:2px solid #14324a;padding-bottom:3px;margin:14px 0 8px}
.k{display:flex;gap:8px}.k div{flex:1;border:1px solid #d5dee6;border-radius:6px;padding:8px 10px}.k label{display:block;color:#667;font-size:9.5px}.k strong{font-size:17px;display:block;margin-top:2px}.k .bad{background:#fbe9e7;border-color:#e9b3ac}.k .bad strong{color:#b3362b}
.bar{display:flex;height:20px;border-radius:4px;overflow:hidden}.bar i{display:block}ul.leg{list-style:none;padding:0;margin:8px 0 0;columns:2;column-gap:28px}ul.leg li{display:flex;align-items:center;gap:6px;padding:2px 0}ul.leg b{width:9px;height:9px;border-radius:2px}ul.leg span{margin-left:auto}
.story p{margin:0 0 6px;padding-left:10px;border-left:3px solid #c5d5e2;line-height:1.45}
table{width:100%;border-collapse:collapse}th{background:#14324a;color:#fff;padding:5px;font-size:9.5px;text-align:right}th:first-child{text-align:left}td{padding:3px 5px;border-bottom:1px solid #e3e8ec;vertical-align:top}td.n{text-align:right;white-space:nowrap}td.p{color:#667}small{display:block;color:#6b7785;font-size:8.3px;margin-top:1px}
tr.l td:first-child{padding-left:14px}tr.g td{font-weight:bold}tr.t td{font-weight:bold;background:#e3eef6}tr.r td{font-weight:bold;background:#fbe3e0;font-size:11.5px}tr.s td{font-weight:bold;color:#14324a;background:#f3f4f5;padding-top:6px}td.neg{color:#b3362b}tr{page-break-inside:avoid}.nota{color:#667;font-size:8.5px;margin-top:8px}.br{page-break-before:always}'''
pal=[f'<p><b>Resultado do mês: {"prejuízo" if res[U]<0 else "lucro"} de {br(abs(res[U]))}</b>, ou R$ {br(abs(res[U])/RL*100)} em cada R$ 100 de receita líquida.</p>']
if mens[U]: pal.append(f'<p><b>Receita recorrente x equipe de entrega:</b> mensalidades de {br(mens[U])}; desenvolvimento, suporte, consultoria e qualidade custam {br(pessoas)}.</p>')
pal.append(f'<p><b>Depois do custo</b> sobram {br(bruto[U])}, para pagar {br(-(com[U]+adm[U]))} de comercial e administração.</p>')
if NV>2: pal.append('<p><b>Por estabelecimento:</b> '+'; '.join(f'{K[i]}: {"lucro" if res[i]>=0 else "prejuízo"} de {br(abs(res[i]))}' for i in range(U))+'.</p>')
pal+=[f'<p>{t}</p>' for t in CFG.get('comentarios',[])]
th=''.join(f'<th>{n}</th>' for n in K)
html=f'''<!doctype html><meta charset="utf-8"><style>{css}</style>
<h1>{EMP} · Resultado de {MES}</h1><div class="sub">{CFG.get('cnpj','')} · valores em reais, conforme balancete</div>
<div class="k"><div><label>Receita bruta</label><strong>{br(bruta[U])}</strong></div><div><label>Receita líquida</label><strong>{br(liq[U])}</strong></div><div><label>Custos e despesas</label><strong>{br(-(custo[U]+com[U]+adm[U]))}</strong></div><div class="{"bad" if res[U]<0 else ""}"><label>Resultado do mês</label><strong>{br(res[U])}</strong></div></div>
<h2>Do faturamento ao resultado (em R$ mil)</h2>{waterfall()}
<h2>De cada R$ 100 de receita líquida, quanto foi gasto</h2><div class="bar">{barra}</div><ul class="leg">{leg}</ul>
<p style="margin:6px 0 0">Total de custos e despesas: <b>R$ {br(tot/RL*100)}</b> para cada R$ 100.</p>
<h2>Em poucas palavras</h2><div class="story">{"".join(pal)}</div>
<div class="br"></div><h2 style="margin-top:0">DRE explicada – {MES}</h2>
<table><tr><th>Linha</th>{th}<th>% rec. líq.</th></tr>{rows.replace('<td colspan="6">',f'<td colspan="{NV+2}">')}</table>
<div class="nota">Fonte: balancetes de {MES}. Percentual sobre a receita líquida{" consolidada" if NV>1 else ""}. Documento gerencial.</div>'''
htm=os.path.join(out,'_dre.html'); pdf=os.path.join(out,f'{EMP}_DRE_explicada_{TAG}.pdf'); open(htm,'w').write(html)
js="const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://'+process.argv[1]);await p.pdf({path:process.argv[2],preferCSSPageSize:true,printBackground:true});await b.close()})()"
subprocess.run(['node','-e',js,htm,pdf],check=True); os.remove(htm)
print(pdf,'| resultado',br(res[U]))
