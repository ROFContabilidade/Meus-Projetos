# Planilha única Korp Matriz + Filial: A Lançar / Corrigir / Conciliação 08-11/2026
# Uso: python3 build_unico.py <pasta_pkl> saida.xlsx   (bank.pkl, raz_mtz.pkl, raz_fil.pkl, ago/ext_mtz.pkl, ago/ext_fil.pkl, ago/raz_mtz08.pkl, ago/raz_fil08.pkl)
import pickle,sys
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter
P=sys.argv[1]; OUT=sys.argv[2]
ld=lambda f:pickle.load(open(f'{P}/{f}','rb'))
BK=ld('bank.pkl')
BANK={'Matriz':ld('ago/ext_mtz.pkl')['recs']+sum((BK[f'MTZ_{m}']['recs'] for m in ('09','10','11')),[]),
      'Filial':ld('ago/ext_fil.pkl')['recs']+sum((BK[f'FIL_{m}']['recs'] for m in ('09','10','11')),[])}
INI={'Matriz':ld('ago/ext_mtz.pkl')['ini'],'Filial':ld('ago/ext_fil.pkl')['ini']}
RAZ={'Matriz':ld('ago/raz_mtz08.pkl')['recs']+ld('raz_mtz.pkl')['recs'],'Filial':ld('ago/raz_fil08.pkl')['recs']+ld('raz_fil.pkl')['recs']}
RINI={'Matriz':ld('ago/raz_mtz08.pkl')['ini'],'Filial':ld('ago/raz_fil08.pkl')['ini']}
br=lambda x:f'{x:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
# (empresa, tipo, data, movimento no extrato, como está, o que fazer, efeito na 2871, bank_key, lancs)
I=[
# ---------------- A LANÇAR
('Matriz','L','13/10/2026','TARIFA COM R LIQUIDACAO COB000005 – 8,25','Não lançada','D Despesas Bancárias / C 2871 – CC384',-8.25,('13/10/2026',-8.25),[]),
('Matriz','L','15/10/2026','RECEBIMENTO PIX da Filial CX561592 – 23.500,00','Não lançado em nenhuma das duas empresas','D 2871 / C 2872 Transferência de recursos – CC318 (par com a Filial, linha abaixo)',23500.00,('15/10/2026',23500.0),[]),
('Filial','L','15/10/2026','PAGAMENTO PIX para a Matriz CX561593 – 23.500,00','Não lançado em nenhuma das duas empresas','D 2872 Transferência de recursos / C 2871 – CC318 (par com a Matriz, linha acima)',-23500.00,('15/10/2026',-23500.0),[]),
('Filial','L','08/10/2026','TARIFA BAIXA DE TITULOS COB000009 – 17,55','Não lançada','D Despesas Bancárias / C 2871 – CC384',-17.55,('08/10/2026',-17.55),[]),
('Filial','L','08/10/2026','TARIFA COM R LIQUIDACAO COB000005 – 9,75','Não lançada','D Despesas Bancárias / C 2871 – CC384',-9.75,('08/10/2026',-9.75),[]),
('Filial','L','15/10/2026','TARIFA COM R LIQUIDACAO COB000001 – 1,95','Não lançada','D Despesas Bancárias / C 2871 – CC384',-1.95,('15/10/2026',-1.95),[]),
('Filial','L','15/10/2026','TARIFA COM R LIQUIDACAO COB000004 – 7,80','Não lançada','D Despesas Bancárias / C 2871 – CC384',-7.80,('15/10/2026',-7.8),[]),
('Filial','L','06/11/2026','RECEBIMENTO PIX DCK SERVICOS CX590981 – 50.000,00','Não lançado na Filial (foi lançado na Matriz, lanç. 153562 – ver Corrigir)','D 2871 / C 3085 Empréstimo de Mútuo DCK – CC318 (igual ao lanç. 151767 de 06/10)',50000.00,('06/11/2026',50000.0),[]),
('Filial','L','30/11/2026','RECEBIMENTO PIX DCK SERVICOS CX913792 – 85.000,00','Não lançado na Filial (foi lançado na Matriz, lanç. 154565 – ver Corrigir)','D 2871 / C 3085 Empréstimo de Mútuo DCK – CC318',85000.00,('30/11/2026',85000.0),[]),
# ---------------- CORRIGIR – MATRIZ
('Matriz','C','31/08/2026','Rendimento aplic. automática ITAÚ – 0,18','Lanç. 154568 com débito na 2871 (Sicredi)','Trocar a conta de débito 2871 → 3029 Banco Itaú',-0.18,None,[154568]),
('Matriz','C','31/08/2026','PIX ITAÚ para Gilvane Kaudinski – 423,36 (NF New Life Piracicaba)','Lanç. 148845 na 3029 com data 01/09','Trocar a data para 31/08 (só a data; conta 3029 – não afeta a 2871)',0.00,None,[]),
('Matriz','C','19/10/2026','RECEBIMENTO PIX da Filial CX725624 – 105.000,00','Lanç. 152253: crédito 2872 certo, débito em outra conta','Trocar a conta de débito → 2871',105000.00,('19/10/2026',105000.0),[]),
('Matriz','C','21/10/2026','RECEBIMENTO PIX da Filial CX266088 – 25.000,00','Lanç. 153118: crédito 2872 certo, débito em outra conta','Trocar a conta de débito → 2871',25000.00,('21/10/2026',25000.0),[]),
('Matriz','C','29/10/2026','Boleto recebido no ITAÚ (DCK 53/5) – 10,00','Lanç. 154569 com débito na 2871','Trocar a conta de débito 2871 → 3029 Banco Itaú',-10.00,None,[154569]),
('Matriz','C','29-30/10/2026','Tarifa de cobrança ITAÚ 6,88 e estorno 6,88','Lanç. 154570 (C 2871) e 154572 (D 2871)','Trocar a conta 2871 → 3029 Banco Itaú nos dois',0.00,None,[154570,154572]),
('Matriz','C','30/10/2026','PAGAMENTO PIX Vinicius Luiz Bart (férias) – 3.332,00','Lanç. 153236 com crédito na 2872','Trocar a conta de crédito 2872 → 2871',-3332.00,('30/10/2026',-3332.0),[]),
('Matriz','C','10/11/2026','Boleto recebido no ITAÚ (Radiadores Coroa 56/5) – 821,29','Lanç. 153999 com débito na 2871','Trocar a conta de débito 2871 → 3029 Banco Itaú',-821.29,None,[153999]),
('Matriz','C','10/11/2026','Tarifa de cobrança ITAÚ – 0,89','Lanç. 154573 com crédito na 2871','Trocar a conta de crédito 2871 → 3029 Banco Itaú',0.89,None,[154573]),
('Matriz','C','19/11/2026','PAGAMENTO PIX CEF (FGTS 10/2026) – 19.453,69','Lanç. 154018 com crédito na 2872','Trocar a conta de crédito 2872 → 2871',-19453.69,('19/11/2026',-19453.69),[]),
('Matriz','C','19/11/2026','RECEBIMENTO PIX DCK SERVICOS – 30.000,00','Lanç. 154041 com débito E crédito na 2871','Manter D 2871 e trocar o crédito → 3085 Empréstimo de Mútuo DCK – CC318',30000.00,('19/11/2026',30000.0),[154041]),
('Matriz','C','10/11/2026','RECEBIMENTO PIX DCK SERVICOS CX934790 – 36.000,00','Lanç. 153641: D 2871 certo, crédito na 3086, que é a conta a receber da DCK (empresa 2), não da Korp','Trocar a conta de crédito 3086 → 3085 Empréstimo de Mútuo DCK (como os outros empréstimos da DCK)',0.00,None,[]),
('Matriz','C','06/11/2026','TED DCK → Filial 50.000,00 (entrou no banco da Filial)','Lanç. 153562 na Matriz, com D e C na 2871','Excluir da Matriz (lançar na Filial – ver A Lançar)',0.00,None,[153562]),
('Matriz','C','30/11/2026','TED DCK → Filial 85.000,00 (entrou no banco da Filial)','Lanç. 154565 na Matriz, com D e C na 2871','Excluir da Matriz (lançar na Filial – ver A Lançar)',0.00,None,[154565]),
# ---------------- CORRIGIR – FILIAL
('Filial','C','28/09/2026','TED para a Matriz – 70.000,00 (saiu 1 vez no banco)','Lançada 2 vezes: 151418 (CC320) e 153603 (CC318)','Excluir o lanç. 151418',70000.00,None,[151418]),
('Filial','C','22/10/2026','PAGAMENTO PIX Felipe Dalbert Roggia (rescisão) – 7.807,85','Lanç. 153121 com crédito na 2872','Trocar a conta de crédito 2872 → 2871',-7807.85,('22/10/2026',-7807.85),[]),
('Filial','C','06/11/2026','PAGAMENTO PIX Fernanda Araujo de Melo (dif. salário) – 607,81','Lanç. 153555 com crédito na 2872','Trocar a conta de crédito 2872 → 2871',-607.81,('06/11/2026',-607.81),[]),
('Filial','C','11/11/2026','TARIFA COM R LIQUIDACAO – 1,95','Lanç. 153807 invertido (D 2871 / C 2872)','Inverter para D 2872 / C 2871',-3.90,('11/11/2026',-1.95),[153807]),
('Filial','C','19/11/2026','PAGAMENTO PIX Antonio Sergio de Siqueira (rescisão) – 8.270,23','Lanç. 154025 com crédito na 2872','Trocar a conta de crédito 2872 → 2871',-8270.23,('19/11/2026',-8270.23),[]),
('Filial','C','23/11/2026','Débito em conta VIVO – 1.002,47','Lanç. 154054 invertido (D 2871 / C 2872)','Inverter para D 2872 / C 2871',-2004.94,('23/11/2026',-1002.47),[154054]),
('Filial','C','25/11/2026','Débito em conta LIGGA – 1.350,00','Lanç. 154101 invertido (D 2871 / C 2872)','Inverter para D 2872 / C 2871',-2700.00,('25/11/2026',-1350.0),[154101]),
('Filial','C','30/11/2026','Débito em conta VIVO Monitora Dados – 22,54','Lanç. 154552 invertido (D 2871 / C 2872)','Inverter para D 2872 / C 2871',-45.08,('30/11/2026',-22.54),[154552]),
('Filial','C','30/11/2026','Débito em conta VIVO IP Dedicado – 493,55','Lanç. 154554 invertido (D 2871 / C 2872)','Inverter para D 2872 / C 2871',-987.10,('30/11/2026',-493.55),[154554]),
('Filial','C','30/11/2026','DEB. FOLHA PAGTO 000205 (13º salário) – 49.629,00','Lanç. 154564 invertido (D 2871 / C 2872)','Inverter para D 2872 / C 2871 (o lado da Matriz, 154563, está certo)',-99258.00,('30/11/2026',-49629.0),[154564]),
('Filial','C','30/11/2026','DEB. FOLHA PAGTO LMX---04 (13º) – 1.049,72','Lanç. 154584 com crédito na 2872','Trocar a conta de crédito 2872 → 2871',-1049.72,('30/11/2026',-1049.72),[]),
]
# numeração
IT=[];nL=nC=0
for x in I:
    if x[1]=='L': nL+=1; ref=f'L{nL}'
    else: nC+=1; ref=f'C{nC}'
    IT.append(dict(ref=ref,emp=x[0],tipo=x[1],data=x[2],mov=x[3],como=x[4],fazer=x[5],ef=x[6],bk=x[7],lancs=x[8]))
# ---------- estilos
H=Font(bold=True,color='FFFFFF'); HF=PatternFill('solid',fgColor='1F4E78'); T=Font(bold=True,size=13); B=Font(bold=True)
Y=PatternFill('solid',fgColor='FFF2CC'); R=PatternFill('solid',fgColor='F8CBAD'); G=PatternFill('solid',fgColor='E2EFDA'); GR=PatternFill('solid',fgColor='EDEDED')
th=Side(style='thin',color='BFBFBF'); BD=Border(left=th,right=th,top=th,bottom=th); M='#,##0.00;[Red]-#,##0.00'
def hdr(ws,row,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(row,i,c); x.font=H; x.fill=HF; x.border=BD; x.alignment=Alignment(wrap_text=True,vertical='center')
def put(ws,row,vals,fill=None,mc=(),bold=False):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v); c.border=BD; c.alignment=Alignment(wrap_text=True,vertical='top')
        if fill: c.fill=fill
        if i in mc: c.number_format=M
        if bold: c.font=B
def wid(ws,w):
    for i,x in enumerate(w,1): ws.column_dimensions[get_column_letter(i)].width=x
mes=lambda d:d[3:5]
# ---------- saldos por mês
SAL={}
for e in ('Matriz','Filial'):
    bi=INI[e]; zi=RINI[e]; acc=0
    for m in ('08','09','10','11'):
        bm=round(sum(r['valor'] for r in BANK[e] if mes(r['data'])==m),2); zm=round(sum(r['deb']-r['cred'] for r in RAZ[e] if mes(r['data'])==m),2)
        bf=round(bi+bm,2); zf=round(zi+zm,2)
        acc=round(acc+sum(x['ef'] for x in IT if x['emp']==e and x['data'][-7:-5]==m),2)
        SAL[(e,m)]=(bf,zf,round(zf-bf,2),round(zf+acc-bf,2)); bi,zi=bf,zf
    assert abs(SAL[(e,'11')][3])<0.005, (e,SAL[(e,'11')])
wb=Workbook()
# ---------- Resumo
ws=wb.active; ws.title='Resumo'
ws['A1']='KORP INFORMÁTICA – Conciliação Sicredi × razão 2871 – Matriz e Filial – 08 a 11/2026'; ws['A1'].font=T
ws['A2']='Matriz CNPJ 03.623.045/0001-00 (Sicredi 0737 / 70514-7) · Filial CNPJ 03.623.045/0002-91 (Sicredi 0737 / 83185-9)'
hdr(ws,4,['Empresa','Mês','Saldo do extrato','Saldo do razão 2871','Diferença (razão − extrato)','Diferença depois de lançar e corrigir'])
r=5;NM={'08':'Agosto','09':'Setembro','10':'Outubro','11':'Novembro'}
for e in ('Matriz','Filial'):
    for m in ('08','09','10','11'):
        bf,zf,d,dd=SAL[(e,m)]; put(ws,r,[e,NM[m]+'/2026',bf,zf,d,dd],G if abs(d)<0.005 else None,mc=(3,4,5,6)); r+=1
r+=1
for e in ('Matriz','Filial'):
    nl=sum(1 for x in IT if x['emp']==e and x['tipo']=='L'); nc=sum(1 for x in IT if x['emp']==e and x['tipo']=='C')
    el=round(sum(x['ef'] for x in IT if x['emp']==e and x['tipo']=='L'),2); ec=round(sum(x['ef'] for x in IT if x['emp']==e and x['tipo']=='C'),2)
    ws.cell(r,1,f'{e}: {nl} itens a lançar (efeito R$ {br(el)}) + {nc} itens a corrigir (efeito R$ {br(ec)}) = R$ {br(round(el+ec,2))}, exatamente a diferença de 30/11.'); r+=1
r+=1; ws.cell(r,1,'RESUMO').font=B; r+=1
for l in ['• Agosto fecha nas duas empresas. A única diferença é de R$ 0,18 na Matriz (rendimento do Itaú lançado no Sicredi). Setembro fecha na Matriz; na Filial a TED de 70.000,00 de 28/09 está lançada 2 vezes.',
'• Só 9 itens pedem lançamento novo (aba A Lançar): a transferência de 23.500,00 de 15/10 (nas duas empresas), 5 tarifas e os 2 recebimentos da DCK que entraram no banco da Filial.',
'• Todo o resto (aba Corrigir) já está lançado e só precisa de ajuste: trocar a conta (2872 → 2871, 2871 → 3029 Itaú, débito → 2871), inverter D/C, excluir duplicidade ou o lançamento da empresa errada.',
'• As correções também zeram a conta 2872 consolidada (-145.520,32) e a 3029 do Itaú passa a fechar com o extrato (907,22).',
'• Abas "Conciliação Matriz" e "Conciliação Filial": extrato e razão linha a linha. Vermelho = item das abas A Lançar/Corrigir (coluna Ref.). Amarelo = o razão desdobra ou agrupa o movimento do dia (cobrança por cliente, folha, fatura do cartão), mas o total do dia confere.']:
    ws.cell(r,1,l); r+=1
wid(ws,[12,16,18,18,22,24])
# ---------- A Lançar / Corrigir
def lista(nome,tipo,titulo,cols_fazer):
    w=wb.create_sheet(nome); w['A1']=titulo; w['A1'].font=T
    hdr(w,3,['Ref.','Empresa','Data','Movimento no extrato','Como está no razão',cols_fazer,'Efeito no saldo da 2871','Feito? (Sim/Não)','Observação'])
    r=4
    for e in ('Matriz','Filial'):
        xs=[x for x in IT if x['tipo']==tipo and x['emp']==e]
        for x in xs:
            put(w,r,[x['ref'],e,x['data'],x['mov'],x['como'],x['fazer'],x['ef'],'',''],mc=(7,)); w.cell(r,8).fill=Y; w.cell(r,9).fill=Y; r+=1
        put(w,r,['',f'Total {e}','','','','',round(sum(x['ef'] for x in xs),2),'',''],GR,mc=(7,),bold=True); r+=1
    n=sum(1 for x in IT if x['tipo']==tipo)
    w.cell(r+1,6,'Feitos:').font=B; w.cell(r+1,7,f'=COUNTIF(H4:H{r-1},"Sim")&" de {n}"')
    wid(w,[6,9,12,44,40,52,14,10,26]); w.freeze_panes='A4'
lista('A Lançar','L','A LANÇAR – movimentos do extrato que não existem no razão','Lançamento a fazer')
lista('Corrigir','C','CORRIGIR – já lançado, mas com conta, sinal, data ou empresa errada','O que corrigir')
# ---------- Conciliação por empresa
BKREF=defaultdict(list); LREF={}
for x in IT:
    if x['bk']: BKREF[(x['emp'],)+x['bk']].append(x['ref'])
    for l in x['lancs']: LREF[l]=x['ref']
for e in ('Matriz','Filial'):
    w=wb.create_sheet(f'Conciliação {e}')
    w['A1']=f'Conciliação {e} – extrato Sicredi × razão 2871 – 08 a 11/2026 (linha a linha)'; w['A1'].font=T
    hdr(w,3,['Data','Extrato: descrição','Extrato: valor','Extrato: saldo','Razão: lanç.','Razão: histórico','Razão: valor','Razão: saldo','Situação','Ref.'])
    r=4; days=defaultdict(lambda:([],[]))
    for b in BANK[e]: days[b['data']][0].append(b)
    for z in RAZ[e]: days[z['data']][1].append(z)
    zsal={id(z):z['saldo'] for z in RAZ[e]}
    resid=[]
    for m in ('08','09','10','11'):
        put(w,r,[NM[m]+'/2026']+['']*9,GR,bold=True); r+=1
        for d in sorted([d for d in days if mes(d)==m],key=lambda x:x[:2]):
            bs,zs=days[d]; used=set(); rows=[]
            for b in bs:
                key=(e,d,round(b['valor'],2)); ref=BKREF.get(key)
                c=next((z for z in zs if id(z) not in used and abs((z['deb']-z['cred'])-b['valor'])<0.005 and z['lanc'] not in LREF),None) if not ref else None
                if c: used.add(id(c)); rows.append((b,c,'OK',None,''))
                elif ref: rows.append((b,None,'Falta ou está errado no razão',R,ref[0]))
                else: rows.append((b,None,'Desdobrado/agrupado no razão – total do dia confere',Y,''))
            for z in zs:
                if id(z) in used: continue
                if z['lanc'] in LREF: rows.append((None,z,'No razão, mas errado – ver Corrigir',R,LREF[z['lanc']]))
                else: rows.append((None,z,'Parte do movimento desdobrado/agrupado do dia',Y,''))
            # conferência do resíduo não marcado
            rb=sum(b['valor'] for b,_,s,f,ref in rows if b and f is Y); rz=sum(z['deb']-z['cred'] for b,z,s,f,ref in rows if z and b is None and f is Y)
            if abs(rb-rz)>0.005: resid.append((d,round(rb,2),round(rz,2)))
            for b,z,s,f,ref in rows:
                put(w,r,[d,b['desc'] if b else '',b['valor'] if b else None,b['saldo'] if b else None,z['lanc'] if z else '',z['obs'][:90] if z else '',round(z['deb']-z['cred'],2) if z else None,z['saldo'] if z else None,s,ref],f,mc=(3,4,7,8)); r+=1
        bf,zf,dd,_=SAL[(e,m)]
        put(w,r,['','Saldo do extrato em fim de '+NM[m],None,bf,'','Saldo do razão',None,zf,f'Diferença: {br(dd)}',''],GR,mc=(4,8),bold=True); r+=1
    if resid: print('RESIDUO',e,resid)
    wid(w,[11,46,13,14,9,50,13,14,34,6]); w.freeze_panes='A4'

# ---------- Empréstimo DCK (3085)
w=wb.create_sheet('Empréstimo DCK')
w['A1']='Empréstimo de Mútuo DCK (conta 3085, passivo) – recebimentos da DCK nos bancos × razão – 08 a 11/2026'; w['A1'].font=T
hdr(w,3,['Data','Empresa / banco','Valor recebido da DCK (extrato)','Como está no razão','Está na 3085?','Ref.'])
D=[('04/09/2026','Matriz – Sicredi',100000.00,'Lanç. 148377: D 2871 / C 3085','Sim',''),
('21/09/2026','Matriz – Sicredi',90000.00,'Lanç. 148943: D 2871 / C 3085','Sim',''),
('06/10/2026','Filial – Sicredi',150000.00,'Lanç. 151767: D 2871 / C 3085','Sim',''),
('13/10/2026','Matriz – Sicredi',150000.00,'Lanç. 151972: D 2871 / C 3085','Sim',''),
('06/11/2026','Filial – Sicredi',50000.00,'Lançado na MATRIZ (153562) com D e C na 2871','Não',"L8 / "+[x['ref'] for x in IT if 153562 in x['lancs']][0]),
('10/11/2026','Matriz – Sicredi',36000.00,'Lanç. 153641: D 2871 / C 3086 (conta errada)','Não',[x['ref'] for x in IT if x['mov'].startswith('RECEBIMENTO PIX DCK SERVICOS CX934790')][0]),
('19/11/2026','Matriz – Sicredi',30000.00,'Lanç. 154041: D 2871 / C 2871','Não',[x['ref'] for x in IT if 154041 in x['lancs']][0]),
('30/11/2026','Filial – Sicredi',85000.00,'Lançado na MATRIZ (154565) com D e C na 2871','Não',"L9 / "+[x['ref'] for x in IT if 154565 in x['lancs']][0])]
r=4
for d in D: put(w,r,list(d),None if d[4]=='Sim' else R,mc=(3,)); r+=1
put(w,r,['','Total recebido 09–11/2026',round(sum(d[2] for d in D),2),'','',''],GR,mc=(3,),bold=True); r+=2
hdr(w,r,['Saldo da 3085 em 30/11/2026','Matriz','Filial','Consolidado','','']); r+=1
for lab,a,b in (('Saldo atual (balancete / razão)',242390.72,914881.18),('(+) Recebimentos fora da 3085',66000.00,135000.00),('Saldo depois das correções',308390.72,1049881.18)):
    put(w,r,[lab,a,b,round(a+b,2),'',''],GR if lab.startswith('Saldo depois') else None,mc=(2,3,4),bold=lab.startswith('Saldo depois')); r+=1
r+=1
hdr(w,r,['Conferência Korp × DCK (empresa 2)','Korp – 3085 (a pagar)','DCK – 3086 (a receber)','Diferença','','']); r+=1
for lab,a,b in (('Saldo em 31/07/2026',667271.90,652985.48),('(+) Empréstimos 09–11 lançados',490000.00,526000.00),('(−) Lanç. 153641 da Korp Matriz caído na 3086 da DCK',0.0,-36000.00),('Saldo atual em 30/11/2026',1157271.90,1142985.48),('(+) Correções do lado da Korp (C11, C12, L8, L9)',201000.00,36000.00),('(+) Falta lançar na DCK: 50.000 (06/11), 30.000 (19/11), 85.000 (30/11)',0.0,165000.00),('(−) Juros de 26/06/2024 que faltam na Korp (aba Origem 14.286,42)',-18709.90,0.0),('Saldo depois das correções',1339561.99,1343985.48)):
    put(w,r,[lab,a,b,round(a-b,2),'',''],GR if lab.startswith(('Saldo depois','Saldo atual')) else None,mc=(2,3,4),bold=lab.startswith('Saldo depois')); r+=1
r+=1
for l in ['• A DCK lançou na 3086 (D 3086) os empréstimos de 04/09, 21/09, 06/10, 13/10 e 10/11 (lanç. 148355, 148947, 151766, 151976 e 153642). Batem com a Korp.',
'• O lanç. 153641 da Korp Matriz (36.000,00) foi feito na conta 3086 da DCK: na Korp ele deve ir para a 3085 (item C12), e a 3086 da DCK volta a 1.178.985,48.',
'• Faltam na DCK os empréstimos de 50.000,00 (06/11), 30.000,00 (19/11) e 85.000,00 (30/11). Na Korp eles foram lançados com D e C na 2871 da Matriz ("TED do Banco SIC/DCK..."), sem chegar à 3085 nem à 3086.',
'• Depois das correções fica uma diferença de R$ 14.286,42 entre Korp e DCK. Ela já existia em 31/07/2026 (667.271,90 × 652.985,48), não é do período 08–11. A origem está na aba "Origem 14.286,42" (vem de 2024 e de antes). Depois dos juros de 18.709,90, sobram −4.423,48.',
'• As duas empresas usam a mesma conta 3085 (passivo) para o dinheiro emprestado pela DCK. Saldo anterior em 01/08: 667.271,90 (consolidado). Em agosto não houve empréstimo.',
'• De 09 a 11/2026 a DCK mandou R$ 691.000,00 para os bancos da Korp, mas só R$ 490.000,00 estão na 3085. Faltam R$ 201.000,00: 135.000,00 que entraram na Filial e foram lançados na Matriz, 30.000,00 lançados com D e C na 2871 e 36.000,00 lançados na 3086.',
'• Hoje o passivo com a DCK aparece MENOR do que é. Depois das correções do banco, a 3085 vai a R$ 1.358.271,90, e a R$ 1.339.561,99 depois dos juros de 2024.',
'• Agosto: as devoluções de pagamento indevido da DCK (289,99 e 343,99 recebidos em 21/08; 240,00 devolvidos em 27/08) batem com o extrato. Não são empréstimo.',]:
    w.cell(r,1,l); r+=1
wid(w,[30,18,20,46,12,12])
# ---------- Origem da diferença de 14.286,42 (Korp 3085/3086 × DCK 3085/3086)
w=wb.create_sheet('Origem 14.286,42')
w['A1']='Origem da diferença de R$ 14.286,42 entre a Korp (3085/3086) e a DCK (3086/3085)'; w['A1'].font=T
w['A2']='Fontes: balanços 2023/2024 (Korp consolidado e DCK), SPED ECD 2024 das duas empresas (registros I155/I250), balancetes 12/2025, 01/2026 e 07/2026. Valor positivo = a Korp deve à DCK.'
r=4
hdr(w,r,['Data','Posição Korp → DCK','Visão da Korp','Visão da DCK','Diferença (Korp − DCK)','Fonte']); r+=1
for d,lab,a,b,f in (('31/12/2023','Saldo inicial (antes, era a DCK que devia à Korp)',-90195.15,-81379.87,'Korp 3086 = 90.195,15 D (Matriz 1.467,05 + Filial 88.728,10); DCK 3085 = 81.379,87 C'),
    ('31/12/2024','Fim de 2024',361271.90,346985.48,'Korp 3085 = 361.271,90 C; DCK 3086 = 346.985,48 D, 3085 zerada'),
    ('31/12/2025','Fim de 2025',642271.90,627985.48,'Balancete Korp 12/2025 e balancete DCK 2025 (2025: +281.000,00 nas duas)'),
    ('31/07/2026','Fim de julho de 2026',667271.90,652985.48,'Planilha de conciliação 08–11/2026')):
    put(w,r,[d,lab,a,b,round(a-b,2),f],None,mc=(3,4,5)); r+=1
r+=1
hdr(w,r,['Data','Item','Lançamento','Efeito na diferença','O que aconteceu','O que fazer']); r+=1
OR=[('31/12/2023','Diferença que já vinha de 2023','—',-8815.28,'A Korp tinha 90.195,15 a receber da DCK (3086) e a DCK tinha 81.379,87 a pagar à Korp (3085). A DCK reconhecia 8.815,28 a menos de dívida.','Não dá para abrir com o que está no Drive: precisa do razão da 3086 da Korp desde 27/04/2023 (criação da conta) e da 3085 da DCK em 2023.'),
('31/01/2024','Recebimento indevido da LAM Componentes, só na DCK','DCK 111562: D 2871 / C 3086',3014.52,'A DCK recebeu 3.014,52 da LAM e baixou da conta a receber da Korp (3086), como se a Korp tivesse pago. Na Korp não há lançamento correspondente.','Confirmar com a Korp se a LAM é cliente da Korp e se esse dinheiro era dela. Se era, falta na Korp baixar o cliente contra a conta da DCK. Se não era, a DCK deve devolver à LAM e estornar o crédito na 3086.'),
('09/02 a 08/03/2024','Pagamentos indevidos entre as empresas, só na DCK','DCK 111371 (421,29 Pontomais pago pela Matriz), 117974 (421,29), 117983 (349,00), 117984 (185,70), todos a crédito da 3085',1377.28,'A DCK aumentou a dívida dela com a Korp (3085) em 1.377,28. Na Korp nenhum desses valores passou pela 3085 ou 3086: a Pontomais AD0002424 foi paga como fornecedor da própria Korp (lanç. 111577).','Conferir com a DCK. Os três recebimentos (421,29, 349,00 e 185,70) entraram no banco da DCK e também foram creditados na 3085. Se eram devolução da Korp, deviam baixar a 3085 (débito), não aumentar.'),
('26/06/2024','Pagamento de 101.467,05 da DCK para a Korp com 18.709,90 lançados como juros','DCK 115989: C 2871 101.467,05 / D 3085 82.757,15 / D 2704 Juros e multas de mora 18.709,90. Korp 115990: D 2871 / C 3086 101.467,05',18709.90,'A DCK quitou o saldo de 82.757,15 da 3085 e mandou 18.709,90 a mais, lançados como despesa de juros. A Korp lançou os 101.467,05 inteiros como empréstimo da DCK, sem receita de juros.','DECIDIDO em 21/12/2026: foram juros, e a DCK está certa. Lançar na Korp D 3085 Empréstimo de Mútuo DCK / C 2710 Juros Recebidos ou Auferidos 18.709,90, CC318. Histórico: juros sobre a devolução do mútuo pela DCK em 26/06/2024 (lanç. DCK 115989). A data depende de retificar ou não 2024. A receita é de 2024 (IRPJ/CSLL do Lucro Real, e PIS/COFINS sobre receita financeira se houver).'),]
for o in OR: put(w,r,list(o),None,mc=(4,)); r+=1
put(w,r,['','Total','',round(sum(o[3] for o in OR),2),'Confere com a diferença de 14.286,42',''],GR,mc=(4,),bold=True); r+=2
for l in ['• Em 2025 e em 2026 até 07 as duas empresas lançaram os mesmos valores (2025: +281.000,00 nas duas; 01 a 07/2026: +25.000,00 nas duas). A diferença não é desse período.',
'• Os empréstimos e devoluções de 01 a 06/2024 (792.000,00 emprestados e 642.000,00 devolvidos) estão iguais nas duas empresas, lançamento por lançamento.',
'• Em 27/06/2024 a Korp passou o saldo de 161.271,90 da 3086 para a 3085 (lanç. 116040). Isso não muda a diferença.',
'• O item de 26/06/2024 explica 18.709,90. Os outros três (−8.815,28, +3.014,52 e +1.377,28) somam −4.423,48 e explicam o resto.',
'• Depois do lançamento dos juros na Korp, a diferença passa a ser de −4.423,48: a DCK passa a registrar 4.423,48 a mais do que a Korp. Ainda faltam a LAM, os créditos na 3085 da DCK e o saldo de 2023.',]:
    w.cell(r,1,l); r+=1
wid(w,[18,40,44,16,60,60])

wb.save(OUT)
for e in ('Matriz','Filial'): print(e,[SAL[(e,m)] for m in ('08','09','10','11')])
