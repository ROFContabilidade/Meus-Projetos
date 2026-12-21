# Planilha de conciliação DCK (empresa 2) – Sicredi 92693-0 × razão 2871 – 02 a 11/2026
# uso: python3 build_dck.py <pasta DCK/dados> saida.xlsx
import pickle,sys
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
P=sys.argv[1]; OUT=sys.argv[2]
MES=['02','03','04','05','06','07','08','09','10','11']
NM={'01':'Jan','02':'Fev','03':'Mar','04':'Abr','05':'Mai','06':'Jun','07':'Jul','08':'Ago','09':'Set','10':'Out','11':'Nov'}
EXT={m:pickle.load(open(f'{P}/ext_{m}.pkl','rb')) for m in MES}
RZ=pickle.load(open(f'{P}/raz_2871.pkl','rb'))['recs']
for r in RZ: r['v']=round(r['deb']-r['cred'],2)
ITAU='Banco Itaú DCK (conta corrente)'; APL='Itaú Aplicação DCK'
# (tipo, data, movimento, problema, correção, efeito no saldo da 2871, lançamentos)
I=[
('L','21/10/2026','TARIFA COM R LIQUIDACAO – 3,96','Tarifa do Sicredi sem lançamento','D Tarifas bancárias / C 2871 – CC384',-3.96,[]),
('L','06/11/2026','PIX para KORP FILIAL (03.623.045/0002-91) CX590982 – 50.000,00','Empréstimo à Korp Filial sem lançamento. A Korp recebeu no Sicredi da Filial em 06/11','D 3086 Empréstimo DCK/KORP Intercompany / C 2871 – CC318',-50000.00,[]),
('L','19/11/2026','PIX para KORP MATRIZ (03.623.045/0001-00) CX781771 – 30.000,00','Empréstimo à Korp Matriz sem lançamento. A Korp recebeu no Sicredi da Matriz em 19/11','D 3086 Empréstimo DCK/KORP Intercompany / C 2871 – CC318',-30000.00,[]),
('L','30/11/2026','PIX para KORP FILIAL (03.623.045/0002-91) CX913794 – 85.000,00','Empréstimo à Korp Filial sem lançamento. A Korp recebeu no Sicredi da Filial em 30/11','D 3086 Empréstimo DCK/KORP Intercompany / C 2871 – CC318',-85000.00,[]),
('C','20/05/2026','LIQ.COBRANCA SIMPLES – boleto 159/1 VERTRAU 6.459,75','Lanç. 142444 com data 21/05; o banco liquidou em 20/05','Trocar a data para 20/05/2026 (sem efeito no saldo do mês)',0.00,[142444]),
('C','28/10/2026','LIQUIDACAO BOLETO KORP MATRIZ – 10,00 (NF teste)','Lanç. 153223 a débito da 2871 (entrada); o banco mostra saída (a DCK pagou o boleto da Korp)','Inverter: C 2871 / D despesa – CC320',-20.00,[153223]),
('C','22/06/2026','TED Sicredi → Itaú DCK – 500,00','Lanç. 151851 com D e C na 2871','Manter C 2871 e trocar o débito → '+ITAU,-500.00,[151851]),
('C','10/07/2026','TED Sicredi → Itaú DCK – 400.000,00','Lanç. 151852 com D e C na 2871','Manter C 2871 e trocar o débito → '+ITAU,-400000.00,[151852]),
('C','10/07/2026','TED Sicredi → Itaú DCK – 150.000,00','Lanç. 151853 com D e C na 2871','Manter C 2871 e trocar o débito → '+ITAU,-150000.00,[151853]),
('C','13/07/2026','TED Sicredi → Itaú DCK – 400.000,00','Lanç. 153263 com D e C na 2871','Manter C 2871 e trocar o débito → '+ITAU,-400000.00,[153263]),
('C','17/08/2026','PIX Sicredi → Itaú DCK (INCORE, mesmo CNPJ) – 400.000,00','Lanç. 151850 com D e C na 2871','Manter C 2871 e trocar o débito → '+ITAU,-400000.00,[151850]),
('C','10/07/2026','Itaú DCK → Itaú Aplicação – 550.000,00','Lanç. 153267 com D e C na 2871. Não passou pelo Sicredi','D '+APL+' / C '+ITAU+' (tirar da 2871; efeito zero no saldo)',0.00,[153267]),
('C','17/08/2026','Itaú DCK → Itaú Aplicação – 800.000,00','Lanç. 153969 com D e C na 2871. Não passou pelo Sicredi','D '+APL+' / C '+ITAU+' (tirar da 2871; efeito zero no saldo)',0.00,[153969]),
('C','31/07/2026','Rendimento 4.262,47, IRRF 671,33 e IOF 1.278,74 da aplicação Itaú','Lanç. 153543, 155189 e 155190 na 2871','Trocar a conta 2871 → '+APL,-2312.40,[153543,155189,155190]),
('C','17/08/2026','Rendimento da aplicação Itaú – 81,07','Lanç. 153970 na 2871, sem centro de custo','Trocar a conta 2871 → '+APL+' (e informar CC318)',-81.07,[153970]),
('C','31/08/2026','Rendimento 10.001,12, IRRF 2.725,22 e IOF 2.151,46 da aplicação Itaú','Lanç. 154534, 154996 e 154997 na 2871','Trocar a conta 2871 → '+APL,-5124.44,[154534,154996,154997]),
('C','30/09/2026','Rendimento 14.472,02 e IRRF 6.465,50 da aplicação Itaú','Lanç. 154535 e 155191 na 2871','Trocar a conta 2871 → '+APL,-8006.52,[154535,155191]),
('C','30/10/2026','Rendimento 14.482,74 e IRRF 9.724,12 da aplicação Itaú','Lanç. 154536 e 155192 na 2871','Trocar a conta 2871 → '+APL,-4758.62,[154536,155192]),
('C','30/11/2026','Rendimento 13.234,47 e IRRF 12.701,87 da aplicação Itaú','Lanç. 154674 e 155193 na 2871','Trocar a conta 2871 → '+APL,-532.60,[154674,155193]),
('C','29/10/2026','Boleto 971/1 KORP 10,00 e tarifa Itaú 6,88','Lanç. 154532 e 154533 na 2871; não estão no Sicredi','Trocar a conta 2871 → '+ITAU,-3.12,[154532,154533]),
('C','12/11/2026','Boleto 1048/1 DEDINI 20.720,00 e tarifa Itaú 6,88','Lanç. 153965 e 153966 na 2871; não estão no Sicredi','Trocar a conta 2871 → '+ITAU,-20713.12,[153965,153966]),
('C','13/11/2026','Boleto 1050/1 LAMIEX 3.844,71 e tarifa Itaú 6,88','Lanç. 153964 e 153968 na 2871; não estão no Sicredi','Trocar a conta 2871 → '+ITAU,-3837.83,[153964,153968]),
('C','17/11/2026','Boleto 1075/1 TRUCK CENTER 812,50 e tarifa Itaú 6,88','Lanç. 153963 e 153967 na 2871; não estão no Sicredi','Trocar a conta 2871 → '+ITAU,-805.62,[153963,153967]),
('C','18/11/2026','Boletos 1060/1 IMB 1.200,00, 1064/1 LAMIEX 240,00, 1070/1 TRUCK CENTER 1.434,52 e tarifa Itaú 20,64','Lanç. 153995, 153996, 153997 e 153998 na 2871; não estão no Sicredi','Trocar a conta 2871 → '+ITAU,-2853.88,[153995,153996,153997,153998]),
('C','23/11/2026','Boleto 1077/1 IMB 1.714,28 e tarifa Itaú 6,88','Lanç. 154064 e 154065 na 2871; não estão no Sicredi','Trocar a conta 2871 → '+ITAU,-1707.40,[154064,154065]),
('C','24/11/2026','Boleto 1081/1 IMB 672,00 e tarifa Itaú 6,88','Lanç. 154090 e 154091 na 2871; não estão no Sicredi','Trocar a conta 2871 → '+ITAU,-665.12,[154090,154091]),
('C','27/11/2026','Boleto 1082/1 BRASILPACK 2.288,82 e tarifa Itaú 6,88','Lanç. 154530 e 154531 na 2871; não estão no Sicredi','Trocar a conta 2871 → '+ITAU,-2281.94,[154530,154531]),
]
IT=[]
nL=nC=0
for t,d,mov,prob,cor,ef,l in I:
    if t=='L': nL+=1; ref=f'L{nL}'
    else: nC+=1; ref=f'C{nC}'
    IT.append(dict(ref=ref,t=t,data=d,mov=mov,prob=prob,cor=cor,ef=ef,lanc=l))
LREF={}
for x in IT:
    for l in x['lanc']: LREF.setdefault(l,x['ref'])
# saldos por mês
def fimext(m): return EXT[m]['recs'][-1]['saldo']
def fimraz(m):
    rr=[r for r in RZ if r['data'][3:5]<=m]; return rr[-1]['saldo']
efm=defaultdict(float)
for x in IT: efm[x['data'][3:5]]+=x['ef']
acum={};a=0
for m in ['01']+MES: a+=efm[m]; acum[m]=round(a,2)
for m in MES:
    dif=round(fimraz(m)-fimext(m),2); dep=round(dif+acum[m],2)
    assert abs(dep)<0.005,(m,dif,acum[m])
# estilos
wb=Workbook(); T=Font(bold=True,size=12); B=Font(bold=True); W=Font(bold=True,color='FFFFFF')
HF=PatternFill('solid',fgColor='305496'); RED=PatternFill('solid',fgColor='F8CBAD'); YEL=PatternFill('solid',fgColor='FFF2CC'); GRN=PatternFill('solid',fgColor='E2EFDA')
NF='#,##0.00;[Red]-#,##0.00'; th=Side(style='thin',color='BFBFBF'); BD=Border(top=th,bottom=th,left=th,right=th)
def hdr(w,r,cols):
    for i,c in enumerate(cols,1):
        x=w.cell(r,i,c); x.font=W; x.fill=HF; x.alignment=Alignment(wrap_text=True,vertical='center'); x.border=BD
def row(w,r,vals,fill=None):
    for i,v in enumerate(vals,1):
        x=w.cell(r,i,v); x.border=BD; x.alignment=Alignment(wrap_text=True,vertical='top')
        if isinstance(v,float): x.number_format=NF
        if fill: x.fill=fill
def widths(w,ws):
    for i,v in enumerate(ws): w.column_dimensions[chr(65+i)].width=v
# ---------- Resumo
w=wb.active; w.title='Resumo'
w['A1']='DCK SERVIÇOS DE T.I. (empresa 2, CNPJ 13.645.287/0001-59) – Sicredi 0737 c/c 92693-0 × razão 2871 – 02 a 11/2026'; w['A1'].font=T
w['A2']='Diferença = razão − extrato. Valor positivo: o razão mostra mais dinheiro do que o banco tem.'
hdr(w,4,['Mês','Saldo final extrato','Saldo final razão 2871','Diferença','Efeito acumulado das correções','Diferença depois das correções'])
r=5
for m in MES:
    dif=round(fimraz(m)-fimext(m),2)
    row(w,r,[NM[m]+'/2026',float(fimext(m)),float(fimraz(m)),dif,acum[m],round(dif+acum[m],2)],None if abs(dif)<0.005 else YEL); r+=1
r+=1
w.cell(r,1,'Janeiro/2026: o arquivo enviado como "EXTRATO_DCK_CC_01.26" é de janeiro de 2025. O razão fecha janeiro em 246.421,40, igual ao saldo inicial do extrato de fevereiro, mas os lançamentos de janeiro não foram conferidos um a um.').font=B; r+=2
for l in [f'• {nL} itens a lançar (aba A Lançar) e {nC} itens a corrigir (aba Corrigir). Depois deles, a diferença zera em todos os meses.',
'• De 02 a 05/2026 o razão bate com o banco. Em 05 só há um boleto (Vertrau 6.459,75) lançado com um dia de atraso.',
'• O erro principal: a DCK lançou na 2871 (Sicredi) o movimento da conta Itaú e da aplicação Itaú. As transferências do Sicredi para o Itaú (1.350.500,00) ficaram com D e C na 2871. Por isso o saldo da 2871 está R$ 1.350.500,00 maior do que o banco.',
'• Também estão na 2871 os rendimentos, o IRRF e o IOF da aplicação Itaú (líquido 20.815,65, de 07 a 11), e, em 10 e 11/2026, 10 boletos recebidos no Itaú com as tarifas de 6,88 (líquido 32.868,03).',
'• Falta lançar 3 empréstimos para a Korp: 50.000,00 (06/11, Filial), 30.000,00 (19/11, Matriz) e 85.000,00 (30/11, Filial). Eles são os mesmos 165.000,00 que, na conferência da Korp, faltavam na 3086 da DCK.',
'• Para fechar as contas do Itaú (corrente e aplicação), falta o extrato do Itaú da DCK de 06 a 11/2026, e os códigos dessas contas no plano da DCK.']:
    w.cell(r,1,l); r+=1
widths(w,[16,20,22,16,26,26])
# ---------- A Lançar / Corrigir
for tipo,nome in (('L','A Lançar'),('C','Corrigir')):
    w=wb.create_sheet(nome); w['A1']=nome+' – DCK 2871 (Sicredi)'; w['A1'].font=T
    hdr(w,3,['Ref.','Data','Movimento','Problema','Como fazer','Efeito no saldo da 2871','Feito?'])
    r=4; tot=0
    for x in IT:
        if x['t']!=tipo: continue
        row(w,r,[x['ref'],x['data'],x['mov'],x['prob'],x['cor'],float(x['ef']),'']); tot+=x['ef']; r+=1
    row(w,r,['','','Total','','',round(tot,2),'']); w.cell(r,3).font=B
    widths(w,[7,12,48,48,52,18,9])
# ---------- Conciliação linha a linha
w=wb.create_sheet('Conciliação DCK')
w['A1']='Extrato Sicredi 92693-0 × razão 2871, dia a dia. Vermelho = item da aba A Lançar/Corrigir. Amarelo = o razão desdobra o movimento (ex.: LIQ.COBRANCA em vários boletos), mas o total do dia confere.'; w['A1'].font=B
hdr(w,3,['Data','Extrato – descrição','Doc.','Extrato – valor','Razão – lanç.','Razão – histórico','CC','Razão – valor','Situação','Ref.'])
r=4
LD={x['data']:x['ref'] for x in IT if x['t']=='L'}
for m in MES:
    w.cell(r,1,f'{NM[m]}/2026 – saldo inicial extrato {EXT[m]["ini"]:,.2f}'.replace(',','X').replace('.',',').replace('X','.')).font=B; r+=1
    bd=defaultdict(list); zd=defaultdict(list)
    for x in EXT[m]['recs']: bd[x['data']].append(x)
    for x in RZ:
        if x['data'][3:5]==m: zd[x['data']].append(x)
    for d in sorted(set(bd)|set(zd),key=lambda s:s[:2]):
        bb=bd[d]; zz=zd[d]
        # total do dia sem os itens já listados (L/C); o boleto Vertrau (C1) conta no dia em que o banco liquidou
        efd=sum(it['ef'] for it in IT if it['data']==d)
        zs=sum(y['v'] for y in zz)+efd+(6459.75 if d=='20/05/2026' else -6459.75 if d=='21/05/2026' else 0)
        ok=abs(sum(x['valor'] for x in bb)-zs)<0.005
        ub={};uz=set()
        for i,x in enumerate(bb):
            k=next((j for j,y in enumerate(zz) if j not in uz and abs(y['v']-x['valor'])<.005),None)
            if k is not None: ub[i]=k; uz.add(k)
        for i,x in enumerate(bb):
            if i in ub:
                y=zz[ub[i]]; ref=LREF.get(y['lanc'],'')
                row(w,r,[d,x['desc'],x['doc'],float(x['valor']),y['lanc'],y['obs'][:90],y['cc'],float(y['v']),'Confere' if not ref else 'Corrigir',ref],RED if ref else None)
            else:
                ref=next((it['ref'] for it in IT if it['data']==d and it['t']=='L' and abs(it['ef']-x['valor'])<0.005),'')
                fill=RED if ref else (YEL if ok else RED)
                row(w,r,[d,x['desc'],x['doc'],float(x['valor']),'','','','', 'Falta lançar' if ref else ('Total do dia confere' if ok else 'Sem par'),ref],fill)
            r+=1
        for j,y in enumerate(zz):
            if j in uz: continue
            ref=LREF.get(y['lanc'],'')
            fill=RED if ref else (YEL if ok else RED)
            row(w,r,[d,'','','',y['lanc'],y['obs'][:90],y['cc'],float(y['v']),'Corrigir' if ref else ('Total do dia confere' if ok else 'Sem par'),ref],fill); r+=1
widths(w,[11,40,12,15,10,48,8,15,18,7])
w.freeze_panes='A4'
# ---------- Envios DCK → Korp
w=wb.create_sheet('Envios à Korp')
w['A1']='Movimento DCK ↔ Korp em 2026: extrato da DCK × razão 2871 da DCK × extrato e razão da Korp (Matriz 03.623.045/0001-00, Filial 03.623.045/0002-91)'; w['A1'].font=T
w['A2']='Valor negativo = saiu da DCK para a Korp. Extratos da Korp só de 08 a 11/2026 (conciliação da Korp); de 01 a 07 a coluna da Korp fica sem conferência.'
hdr(w,4,['Data','Para / de','Extrato DCK','Razão DCK 2871','Extrato Korp','Razão Korp','Situação'])
EN=[
('12/01/2026','Korp Filial',None,'136702 −105.000,00 "Empréstimo para Korp Filial"',None,'—','Sem extrato de 01/2026 da DCK (veio 01/2025)'),
('13/01/2026','Korp (devolução)',None,'136749 +110.000,00 "Recebimento de devolução de fornecedor Korp"',None,'—','Sem extrato de 01/2026. É devolução de empréstimo: o histórico diz "fornecedor"'),
('20/01/2026','Korp Matriz',None,'137270 −30.000,00 "Empréstimo para Korp Matriz"',None,'—','Sem extrato de 01/2026'),
('10/02/2026','Korp Filial',-50000.00,'137573 −50.000,00 empréstimo',None,'—','Confere com o extrato da DCK'),
('11/02/2026','Korp Filial (devolução)',50000.00,'137660 +50.000,00 devolução de empréstimo',None,'—','Confere com o extrato da DCK'),
('03/03/2026','Korp Filial',-2600.21,'138512 −2.600,21 devolução de recebimento indevido',None,'—','Confere (não é empréstimo)'),
('03/03/2026','Korp Filial',127609.28,'138517 +127.609,28 devolução de pagamento indevido',None,'—','Confere (não é empréstimo)'),
('26/03/2026','Korp Filial',621.00,'139603 +621,00 devolução de pagamento indevido',None,'—','Confere (não é empréstimo)'),
('05/05/2026','Korp Filial',-1456.44,'141310 −1.456,44 devolução de recebimento indevido',None,'—','Confere (não é empréstimo)'),
('14/05/2026','Korp Filial',-100.00,'141731 −100,00 "Limpeza Lisiane Rocha" CC320',None,'—','CONFIRMAR: o banco mostra PIX para a Korp Filial, não para a Lisiane'),
('20/05/2026','Korp Filial',-2886.03,'142416 −2.886,03 "PIS 8109 comp. 04.26 Ministério da Fazenda"',None,'—','CONFIRMAR: o banco mostra PIX para a Korp Filial, não DARF. A Korp pagou o PIS da DCK?'),
('20/05/2026','Korp Filial',-13320.14,'142417 −13.320,14 "COFINS 2172 comp. 04.26 Ministério da Fazenda"',None,'—','CONFIRMAR: o banco mostra PIX para a Korp Filial, não DARF. A Korp pagou a COFINS da DCK?'),
('27/05/2026','Korp Filial',-3473.04,'142627 −3.473,04 devolução de pagamento indevido',None,'—','Confere (não é empréstimo)'),
('02/06/2026','Korp Matriz',130.93,'142748 +130,93 devolução (a DCK pagou 130,93 por conta da Korp em 15/05, lanç. 142747)',None,'—','Confere'),
('17/06/2026','Korp Matriz',400.00,'143504 +400,00 "boleto 492/1 Três Irmãos" CC644',None,'—','CONFIRMAR: o dinheiro veio da Korp Matriz, não da Três Irmãos (cliente pagou na Korp?)'),
('20/07/2026','Korp Matriz',1250.00,'145443 +1.250,00 "boleto 619/1 COMP" CC384',None,'—','CONFIRMAR: o dinheiro veio da Korp Matriz, não da COMP (cliente pagou na Korp?)'),
('21/08/2026','Korp Matriz',-289.99,'146905 −289,99 devolução de pagamento indevido',289.99,'Matriz 21/08','Confere nas duas empresas'),
('21/08/2026','Korp Matriz',-343.99,'146906 −343,99 devolução de pagamento indevido',343.99,'Matriz 21/08','Confere nas duas empresas'),
('27/08/2026','Korp Matriz',240.00,'(confere no dia)',-240.00,'Matriz 27/08','Confere nas duas empresas'),
('04/09/2026','Korp Matriz',-100000.00,'148355 −100.000,00 empréstimo',100000.00,'Matriz: na 3085','Confere'),
('21/09/2026','Korp Matriz',-90000.00,'148947 −90.000,00 empréstimo',90000.00,'Matriz: na 3085','Confere'),
('06/10/2026','Korp Filial',-150000.00,'151766 −150.000,00 empréstimo para Korp Filial',150000.00,'Filial: lanç. 151767 na 3085','Confere'),
('13/10/2026','Korp Matriz',-150000.00,'151976 −150.000,00 empréstimo para a Korp',150000.00,'Matriz: na 3085','Confere. O histórico da DCK não diz Matriz/Filial: foi para a Matriz'),
('28/10/2026','Korp Matriz',-10.00,'153223 +10,00 (sinal invertido)',-10.00,'Boleto teste: a Korp também pagou 10,00 à DCK','Corrigir na DCK (item do Corrigir)'),
('10/11/2026','Korp Matriz',-36000.00,'153642 −36.000,00 empréstimo para Korp Matriz',36000.00,'Matriz: lanç. 153641 com C na 3086 (errado)','DCK confere; a Korp corrige (C12 da Korp)'),
('06/11/2026','Korp Filial',-50000.00,'NÃO LANÇADO',50000.00,'Lançado na Matriz (153562), não na Filial','Lançar na DCK (A Lançar); a Korp corrige (C/L da Korp)'),
('19/11/2026','Korp Matriz',-30000.00,'NÃO LANÇADO',30000.00,'Matriz: lanç. 154041 com D e C na 2871','Lançar na DCK (A Lançar); a Korp corrige'),
('30/11/2026','Korp Filial',-85000.00,'NÃO LANÇADO',85000.00,'Lançado na Matriz (154565), não na Filial','Lançar na DCK (A Lançar); a Korp corrige'),
]
r=5
for d,dest,ed,rd,ek,rk,sit in EN:
    f=RED if ('NÃO' in rd or 'Corrigir' in sit or 'corrige' in sit) else (YEL if 'CONFIRMAR' in sit or 'Sem extrato' in sit else GRN)
    row(w,r,[d,dest,ed,rd,ek,rk,sit],f); r+=1
r+=1
w.cell(r,1,'Empréstimos DCK → Korp em 2026 (líquido)').font=B; r+=1
hdr(w,r,['Mês','Líquido (saída da DCK)','Matriz','Filial','No razão DCK hoje','Falta lançar na DCK','']); r+=1
for lab,tot,mt,fl,raz,falta in (('Jan (empréstimos 105.000 + 30.000, devolução 110.000)',-25000.0,-30000.0,5000.0,-25000.0,0.0),('Fev (50.000 e devolução no dia seguinte)',0.0,0.0,0.0,0.0,0.0),('Set',-190000.0,-190000.0,0.0,-190000.0,0.0),('Out',-300000.0,-150000.0,-150000.0,-300000.0,0.0),('Nov',-201000.0,-66000.0,-135000.0,-36000.0,-165000.0)):
    row(w,r,[lab,tot,mt,fl,raz,falta,'']); r+=1
row(w,r,['Total 2026',-716000.0,-436000.0,-280000.0,-551000.0,-165000.0,'']); [setattr(w.cell(r,c),'font',B) for c in range(1,7)]; r+=2
for l in ['• Em 2026 a DCK emprestou à Korp R$ 716.000,00 líquidos (Matriz 436.000,00; Filial 280.000,00, considerando a devolução de 110.000,00 de 13/01 como da Filial). É o mesmo valor que a Korp recebeu (+716.000,00 na conferência da Korp).',
'• No razão da DCK estão 551.000,00. Faltam os 3 PIX de novembro (165.000,00), já na aba A Lançar.',
'• Na Korp, o lado de cada envio já está nas abas Corrigir / A Lançar da planilha da Korp (Conciliacao_Korp_Matriz_Filial_08-11_2026.xlsx).',
'• Janeiro: a separação Matriz/Filial vem do histórico do razão da DCK ("para Korp Filial", "para Korp Matriz"); a devolução de 110.000,00 de 13/01 foi atribuída à Filial, que recebeu 105.000,00 na véspera. Confirmar com o extrato de 01/2026.',
'• Amarelo: itens a confirmar com a Rosangela/DCK. Não mudam o saldo do banco, mas podem mudar a conta de contrapartida.']:
    w.cell(r,1,l); r+=1
widths(w,[12,22,16,52,16,40,52])
wb.save(OUT); print('ok',OUT,'L',nL,'C',nC)
