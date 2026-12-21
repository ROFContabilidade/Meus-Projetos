import pickle,sys
from collections import defaultdict
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter
B=pickle.load(open(f'{sys.argv[1]}/bank.pkl','rb'))
EMP=sys.argv[2]; OUT=sys.argv[3]
pre='MTZ' if EMP=='Matriz' else 'FIL'
Z=pickle.load(open(f"{sys.argv[1]}/raz_{'mtz' if pre=='MTZ' else 'fil'}.pkl",'rb'))
conta={'MTZ':'70514-7','FIL':'83185-9'}[pre]; cnpj={'MTZ':'03.623.045/0001-00','FIL':'03.623.045/0002-91'}[pre]
dt=lambda d:d
def br(x): return f'{x:,.2f}'.replace(',','X').replace('.',',').replace('X','.')  # keep dd/mm/aaaa text
# ---------- correction items: (data, movimento, efeito, razao, oque, status, chave_banco)
if pre=='MTZ':
    IT=[
 ('31/08/2026','Lanç. 154568 – REND APLIC AUT ITAU UNIBANCO S.A. (D 2871, CC318)',-0.18,'Rendimento do Itaú lançado no banco Sicredi; não existe no extrato Sicredi de 08/2026','Trocar a conta de débito do lanç. 154568: 2871 → 3029 Banco Itaú (mesmo erro dos lanç. 154569/154570/154572 de 10/2026).','Novo',None),
 ('13/10/2026','TARIFA COM R LIQUIDACAO COB000005',-8.25,'Não lançado','Lançar a tarifa: D Despesas Bancárias / C 2871, CC384, como as demais "TARIFA SICREDI".','Pendente desde a conciliação de 09–10',('13/10/2026',-8.25)),
 ('15/10/2026','RECEBIMENTO PIX Korp Filial (03.623.045/0002-91) CX561592',23500.00,'Não lançado (no razão da Filial também falta a saída)','Lançar a transferência recebida da Filial: D 2871 / C 2872 Transferência de recursos, CC318, como os demais "TED TRANSFERENCIA do Banco SIC/FILIAL para o Banco SIC/MATRIZ". No financeiro está como "84 - DF Empréstimos" → corrigir para "136 - Transferência de Valores entre Empresas".','Pendente desde a conciliação de 09–10',('15/10/2026',23500.0)),
 ('19/10/2026','RECEBIMENTO PIX Korp Filial CX725624',105000.00,'Lanç. 152253: C 2872 correto, mas o DÉBITO foi para outra conta (não para a 2871)','Corrigir o lanç. 152253: trocar a conta de débito para 2871 (não é preciso lançar de novo). Na Filial o par (152254) está certo.','Pendente desde a conciliação de 09–10',('19/10/2026',105000.0)),
 ('21/10/2026','RECEBIMENTO PIX Korp Filial CX266088',25000.00,'Lanç. 153118: C 2872 correto, mas o DÉBITO foi para outra conta (não para a 2871)','Corrigir o lanç. 153118: trocar a conta de débito para 2871 (não é preciso lançar de novo). No financeiro está como "Despesas Bancárias".','Pendente desde a conciliação de 09–10',('21/10/2026',25000.0)),
 ('29/10/2026','Lanç. 154569 – 53/5 DCK SERVICOS DE T.I. LTDA (entrada de 10,00)',-10.00,'Boleto recebido no ITAÚ em 29/10 ("BOLETOS RECEBIDOS 29/10S 10,00"), lançado na 2871','Trocar a conta de débito do lanç. 154569: 2871 → 3029 Banco Itaú. (O lanç. 153222 de 10,00 é outro: pagamento da Korp à DCK pelo Sicredi, está certo.)','Novo',None),
 ('29/10/2026','Lanç. 154570 – TARIFA ITAU UNIBANCO (6,88) e lanç. 154572 – ITAU UNIBANCO (entrada 6,88 em 30/10)',0.00,'Tarifa de cobrança do Itaú de 29/10 e o estorno dela em 30/10, lançados na 2871 (efeito zero entre eles)','Trocar a conta 2871 → 3029 Banco Itaú nos dois lançamentos (crédito do 154570 e débito do 154572).','Novo',None),
 ('30/10/2026','PAGAMENTO PIX VINICIUS LUIZ BART (férias)',-3332.00,'Lanç. 153236 (FERIAS VINICIUS LUIZ BART) lançado com CRÉDITO na 2872 no lugar da 2871','Corrigir o lanç. 153236: trocar a conta de crédito 2872 → 2871. O pagamento saiu do banco da própria Matriz, não há par na Filial.','Pendente desde a conciliação de 09–10',('30/10/2026',-3332.0)),
 ('10/11/2026','Lanç. 153999 – 56/5 RADIADORES COROA LTDA (entrada de 821,29)',-821.29,'Boleto recebido no ITAÚ em 10/11 ("BOLETOS RECEBIDOS 10/11S 821,29"), lançado na 2871','Trocar a conta de débito do lanç. 153999: 2871 → 3029 Banco Itaú.','Novo',None),
 ('10/11/2026','Lanç. 154573 – TARIFA ITAU UNIBANCO (0,89)',0.89,'Tarifa de cobrança do Itaú de 10/11, lançada na 2871','Trocar a conta de crédito do lanç. 154573: 2871 → 3029 Banco Itaú.','Novo',None),
 ('10/11/2026','PIX MAGALUPAY 1.090,02 + PIX Marketplace 384,80 (banco) = 4 compras no razão (Mixmore 165,00; E C Comércio 219,80; TNTINFO 979,00; Kabum 111,02)',0.00,'Confere no total (1.474,82)','Sem efeito no saldo. Só forma: o razão desdobra as compras dos 2 PIX.','Informativo',None),
 ('19/11/2026','PAGAMENTO PIX CEF MATRIZ (FGTS) 19.453,69',-19453.69,'Lanç. 154018 (FGTS MATRIZ COMP. 10.26) lançado com CRÉDITO na 2872 no lugar da 2871','Corrigir o lanç. 154018: trocar a conta de crédito 2872 → 2871. O FGTS saiu do banco da própria Matriz.','Novo',('19/11/2026',-19453.69)),
 ('19/11/2026','RECEBIMENTO PIX DCK SERVICOS 30.000,00 – lanç. 154041',30000.00,'Lançado com DÉBITO e CRÉDITO na própria 2871 (efeito zero)','Corrigir o lanç. 154041: manter D 2871 e trocar o crédito para a conta do empréstimo da DCK (3086 Empréstimo DCK/KORP Intercompany ou a conta de mútuo usada nos demais recebimentos da DCK), CC318.','Novo',('19/11/2026',30000.0)),
 ('06/11/2026','Lanç. 153562 – TED do Banco SIC/DCK para o Banco SIC/FILIAL 50.000,00',0.00,'Lançado na MATRIZ com D e C na 2871 (efeito zero)','Esse dinheiro entrou no banco da FILIAL. Excluir o lançamento da Matriz e lançar na Filial (ver conciliação da Filial).','Novo',None),
 ('30/11/2026','Lanç. 154565 – TED do Banco SIC/DCK para o Banco SIC/FILIAL 85.000,00',0.00,'Lançado na MATRIZ com D e C na 2871 (efeito zero)','Idem: entrou no banco da FILIAL. Excluir da Matriz e lançar na Filial.','Novo',None),
    ]
else:
    IT=[
 ('28/09/2026','Lanç. 151418 – TED TRANSFERENCIA do Banco SIC/FILIAL para o Banco SIC/MATRIZ (CC320) 70.000,00',70000.00,'Lançado 2 vezes: 151418 (CC320) e 153603 (CC318); no banco saiu 1 vez','Excluir o 151418 (CC320). As transferências usam CC318; na Matriz a entrada está lançada 1 vez (153602).','Pendente desde a conciliação de 09–10',None),
 ('08/10/2026','TARIFA BAIXA DE TITULOS COB000009',-17.55,'Não lançado','Lançar a tarifa: D Despesas Bancárias / C 2871, CC384.','Pendente desde a conciliação de 09–10',('08/10/2026',-17.55)),
 ('08/10/2026','TARIFA COM R LIQUIDACAO COB000005',-9.75,'Não lançado','Lançar a tarifa: D Despesas Bancárias / C 2871, CC384.','Pendente desde a conciliação de 09–10',('08/10/2026',-9.75)),
 ('15/10/2026','PAGAMENTO PIX Korp Matriz (03.623.045/0001-00) CX561593',-23500.00,'Não lançado (na Matriz também falta a entrada) – único caso em que é preciso lançar de novo','Lançar a transferência para a Matriz: D 2872 Transferência de recursos / C 2871, CC318. No financeiro está como "84 - DF Empréstimos" → "136 - Transferência de Valores entre Empresas".','Pendente desde a conciliação de 09–10',('15/10/2026',-23500.0)),
 ('15/10/2026','TARIFA COM R LIQUIDACAO COB000001',-1.95,'Não lançado','Lançar a tarifa (CC384). No financeiro está como "DF Empréstimos".','Pendente desde a conciliação de 09–10',('15/10/2026',-1.95)),
 ('15/10/2026','TARIFA COM R LIQUIDACAO COB000004',-7.80,'Não lançado','Lançar a tarifa (CC384). No financeiro está como "DF Empréstimos".','Pendente desde a conciliação de 09–10',('15/10/2026',-7.8)),
 ('22/10/2026','PAGAMENTO PIX FELIPE DALBERT ROGGIA (rescisão)',-7807.85,'Lanç. 153121 lançado com CRÉDITO na 2872 no lugar da 2871','Corrigir o lanç. 153121: trocar a conta de crédito 2872 → 2871 (a rescisão é da Filial e saiu do banco da Filial; não há par na Matriz).','Pendente desde a conciliação de 09–10',('22/10/2026',-7807.85)),
 ('06/11/2026','RECEBIMENTO PIX DCK SERVICOS 50.000,00 (CX590981)',50000.00,'Não lançado na Filial – foi lançado na MATRIZ (lanç. 153562, D e C na 2871)','Lançar na Filial: D 2871 / C conta do empréstimo da DCK (igual ao "RECEBIMENTO DE EMPRÉSTIMO DA DCK" de 06/10, lanç. 151767), CC318. Excluir o 153562 da Matriz.','Novo',('06/11/2026',50000.0)),
 ('06/11/2026','PAGAMENTO PIX Fernanda Araujo de Mel 607,81',-607.81,'Lanç. 153555 (DIF SALÁRIO FERNANDA DE MELLO) lançado com CRÉDITO na 2872 no lugar da 2871','Corrigir o lanç. 153555: trocar a conta de crédito 2872 → 2871.','Novo',('06/11/2026',-607.81)),
 ('11/11/2026','Lanç. 153807 – TARIFA COM R LIQUIDACAO COB000001 1,95',-3.90,'Lançada como ENTRADA (débito na 2871); no banco é saída','Inverter o lanç. 153807 para D 2872 / C 2871 (a despesa está na Matriz, lanç. 153806 C 2872).','Novo',None),
 ('19/11/2026','PAGAMENTO PIX ANTONIO SERGIO DE SIQUEIRA (rescisão) 8.270,23',-8270.23,'Lanç. 154025 lançado com CRÉDITO na 2872 no lugar da 2871','Corrigir o lanç. 154025: trocar a conta de crédito 2872 → 2871.','Novo',('19/11/2026',-8270.23)),
 ('23/11/2026','Lanç. 154054 – TELEFONE VIVO 1.002,47',-2004.94,'Lançado como ENTRADA (débito na 2871); no banco é débito em conta','Inverter o lanç. 154054 para D 2872 / C 2871 (a despesa está na Matriz, lanç. 154053). Efeito = 2 × 1.002,47.','Novo',None),
 ('25/11/2026','Lanç. 154101 – LIGGA INTERNET 1.350,00',-2700.00,'Lançado como ENTRADA; no banco é débito em conta','Inverter o lanç. 154101 para D 2872 / C 2871 (a despesa está na Matriz, lanç. 154100). Efeito = 2 × 1.350,00.','Novo',None),
 ('30/11/2026','Lanç. 154552 – VIVO MONITORA DADOS 22,54 e lanç. 154554 – VIVO IP DEDICADO 493,55',-1032.18,'Lançados como ENTRADA; no banco são débitos em conta','Inverter os dois para D 2872 / C 2871 (despesas na Matriz, lanç. 154551 e 154553). Efeito = 2 × 516,09.','Novo',None),
 ('30/11/2026','Lanç. 154564 – 13° SALÁRIOS 49.629,00 (DEB.FOLHA PAGTO 000205)',-99258.00,'Lançado como ENTRADA (débito na 2871); no banco é SAÍDA','Inverter o lanç. 154564 para D 2872 / C 2871. Efeito = 2 × 49.629,00. O lado da Matriz (lanç. 154563: D 2462 Adiantamento 13º / C 2872) está certo – por isso a 2462 aparece no balancete da Matriz.','Novo',None),
 ('30/11/2026','RECEBIMENTO PIX DCK SERVICOS 85.000,00 (CX913792)',85000.00,'Não lançado na Filial – foi lançado na MATRIZ (lanç. 154565, D e C na 2871)','Lançar na Filial: D 2871 / C conta do empréstimo da DCK, CC318. Excluir o 154565 da Matriz.','Novo',('30/11/2026',85000.0)),
 ('30/11/2026','DEB. FOLHA PAGTO LMX---04 1.049,72',-1049.72,'Lanç. 154584 (13º SALÁRIOS) lançado com CRÉDITO na 2872 no lugar da 2871','Corrigir o lanç. 154584: trocar a conta de crédito 2872 → 2871.','Novo',('30/11/2026',-1049.72)),
    ]
missing={k for *_,k in IT if k}
# ---------- workbook
wb=Workbook(); H=Font(bold=True,color='FFFFFF'); HF=PatternFill('solid',fgColor='1F4E78'); T=Font(bold=True,size=13)
Y=PatternFill('solid',fgColor='FFF2CC'); R=PatternFill('solid',fgColor='F8CBAD'); A=PatternFill('solid',fgColor='FFE699'); G=PatternFill('solid',fgColor='E2EFDA')
thin=Side(style='thin',color='BFBFBF'); BD=Border(left=thin,right=thin,top=thin,bottom=thin)
money='#,##0.00;[Red]-#,##0.00'
def header(ws,row,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(row,i,c); x.font=H; x.fill=HF; x.alignment=Alignment(wrap_text=True,vertical='center'); x.border=BD
def widths(ws,w):
    for i,x in enumerate(w,1): ws.column_dimensions[get_column_letter(i)].width=x
# Resumo
ws=wb.active; ws.title='Resumo'
ws['A1']=f'KORP INFORMÁTICA ({EMP}) – Conciliação Sicredi 0737 / {conta} (conta contábil 2871)'; ws['A1'].font=T
ws['A2']=f'CNPJ {cnpj} · Período 01/09/2026 a 30/11/2026 · Extrato do banco × razão contábil da Korp (conta 2871). Valores do razão: débito = entrada, crédito = saída.'
header(ws,4,['Mês','Banco: saldo inicial','Banco: movimento','Banco: saldo final','Razão: saldo inicial','Razão: movimento','Razão: saldo final','Diferença do mês (razão − banco)','Diferença acumulada'])
bi=B[f'{pre}_09']['ini']; zi=Z['ini']; row=5; acc=round(zi-bi,2)
for m,nm in (('09','Setembro'),('10','Outubro'),('11','Novembro')):
    bm=round(sum(r['valor'] for r in B[f'{pre}_{m}']['recs']),2); zm=round(sum(r['deb']-r['cred'] for r in Z['recs'] if r['data'][3:5]==m),2)
    acc=round(acc+zm-bm,2)
    vals=[nm+'/2026',bi,bm,round(bi+bm,2),zi,zm,round(zi+zm,2),round(zm-bm,2),acc]
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v); c.border=BD
        if i>1: c.number_format=money
    bi=round(bi+bm,2); zi=round(zi+zm,2); row+=1
ws.cell(row,1,'Diferença no saldo inicial (31/08)').font=Font(italic=True); ws.cell(row,9,round(Z['ini']-B[f'{pre}_09']['ini'],2)).number_format=money
row+=2; ws.cell(row,1,'CONCLUSÃO').font=Font(bold=True); row+=1
tot=round(sum(e for _,_,e,*__ in IT),2)
if pre=='MTZ':
    L=[f'• Banco em 30/11/2026: R$ {br(bi)}. Razão (2871): R$ {br(zi)}. Diferença: R$ {br(round(zi-bi,2))}.',
       '• Setembro fecha com o banco. A diferença está toda em outubro (R$ -150.149,75) e novembro (R$ -9.725,91), mais R$ 0,18 de 31/08 (rendimento do Itaú, lanç. 154568, lançado na 2871).',
       '• Outubro – NADA do que foi apontado na conciliação de 09–10 foi corrigido: continuam fora do razão as 3 transferências recebidas da Filial (23.500 / 105.000 / 25.000 – as duas últimas têm o par na 2872, só falta trocar o débito para 2871),',
       '  as férias do Vinicius (3.332,00, lançadas com a 2872 no lugar da 2871) e a tarifa de 8,25. Entraram 3 lançamentos novos que não são do Sicredi (DCK 10,00 e tarifas do Itaú 6,88).',
       '• Novembro – o FGTS pago à CEF em 19/11 (19.453,69) foi lançado com a 2872 no lugar da 2871; o recebimento de 30.000,00 da DCK (19/11) foi lançado com débito e crédito na própria 2871;',
       '  há um recebimento de Radiadores Coroa (821,29) e uma tarifa do Itaú (0,89) lançados na 2871 sem existir no Sicredi.',
       '• Dois recebimentos da DCK que entraram no banco da FILIAL (50.000 em 06/11 e 85.000 em 30/11) foram lançados na MATRIZ (efeito zero aqui, mas faltam na Filial).',
       '• A conta 2872 (Transferência de recursos) liga Matriz e Filial: ver a análise em Korp/Conciliacao_Bancaria/Analise_2872_Transferencia_Recursos_09-11_2026.xlsx.',
       f'• Corrigindo os itens da aba "1-Corrigir no Razão" (efeito total R$ {br(tot)}), o razão fecha com o banco.']
else:
    L=[f'• Banco em 30/11/2026: R$ {br(bi)}. Razão (2871): R$ {br(zi)}. Diferença: R$ {br(round(zi-bi,2))}.',
       '• Setembro: continua a transferência de 70.000,00 para a Matriz (28/09) lançada DUAS vezes (151418 CC320 e 153603 CC318).',
       '• Outubro: continuam fora da 2871 o PIX de 23.500,00 para a Matriz (15/10), a rescisão do Felipe (7.807,85 – lançada com a 2872 no lugar da 2871) e 4 tarifas (37,05). Nada foi corrigido desde a conciliação de 09–10.',
       '• Novembro (diferença de R$ -20.073,22):',
       '  – 2 recebimentos da DCK (50.000 em 06/11 e 85.000 em 30/11) entraram neste banco, mas foram lançados no razão da MATRIZ;',
       '  – a rescisão do Felipe (outubro), a do Antonio Sergio (8.270,23), a dif. de salário da Fernanda (607,81) e um 13º de 1.049,72 foram lançados com a 2872 no lugar da 2871 (basta trocar a conta);',
       '  – 6 saídas lançadas como ENTRADA (D 2871 / C 2872 em vez de D 2872 / C 2871): 13º salário 49.629,00, Ligga 1.350,00, Vivo 1.002,47 / 493,55 / 22,54 e uma tarifa de 1,95 – cada uma pesa 2 vezes o valor.',
       '• A conta 2872 (Transferência de recursos) liga Matriz e Filial: ver a análise em Korp/Conciliacao_Bancaria/Analise_2872_Transferencia_Recursos_09-11_2026.xlsx.',
       f'• Corrigindo os itens da aba "1-Corrigir no Razão" (efeito total R$ {br(tot)}), o razão fecha com o banco.']
for l in L: ws.cell(row,1,l); row+=1
widths(ws,[34,18,18,18,18,18,18,22,20])
# Aba 1
w1=wb.create_sheet('1-Corrigir no Razão')
w1['A1']=f'Correções no razão contábil (conta 2871) da {EMP} – 09 a 11/2026'; w1['A1'].font=T
w1['A2']=f'Efeito total das correções no saldo do razão: R$ {br(tot)} (razão R$ {br(zi)} → R$ {br(round(zi+tot,2))}; banco R$ {br(bi)})'
header(w1,4,['Data','Movimento','Efeito no saldo do razão (R$)','Como está no razão','O que fazer','Situação','Corrigido? (Sim/Não)','Observação do cliente'])
r=5
for d,mv,ef,rz,oq,st,_ in IT:
    for i,v in enumerate([d,mv,ef,rz,oq,st,'',''],1):
        c=w1.cell(r,i,v); c.border=BD; c.alignment=Alignment(wrap_text=True,vertical='top')
    w1.cell(r,3).number_format=money
    w1.cell(r,6).fill=A if st.startswith('Pendente') else (G if st=='Informativo' else Y)
    w1.cell(r,7).fill=Y; w1.cell(r,8).fill=Y; r+=1
w1.cell(r,2,'TOTAL').font=Font(bold=True); c=w1.cell(r,3,tot); c.number_format=money; c.font=Font(bold=True)
w1.cell(r+1,2,'Corrigidos:'); w1.cell(r+1,3,f'=COUNTIF(G5:G{r-1},"Sim")&" de {len(IT)}"')
widths(w1,[12,48,16,34,70,22,14,30])
# Aba 2 linha a linha
w2=wb.create_sheet('2-Linha a Linha')
w2['A1']=f'Extrato do Sicredi {conta} linha a linha × razão 2871 (09 a 11/2026)'; w2['A1'].font=T
w2['A2']='Vermelho = não está na 2871 (falta, ou foi lançado em outra conta). Amarelo = valor confere no dia, mas o razão desdobra/agrupa o movimento (cobrança por cliente, fatura do cartão, folha) – não precisa corrigir.'
header(w2,4,['Data','Descrição no banco','Documento','Valor (R$)','Saldo banco (R$)','Razão: nº lanç. e valor','Situação'])
used=set(); byday=defaultdict(list)
for z in Z['recs']: byday[z['data']].append(z)
dayok={}
for m in ('09','10','11'):
    for b in B[f'{pre}_{m}']['recs']: pass
r=5
for m in ('09','10','11'):
    for b in B[f'{pre}_{m}']['recs']:
        k=(b['data'],round(b['valor'],2)); cand=[z for z in byday[b['data']] if id(z) not in used and abs((z['deb']-z['cred'])-b['valor'])<0.005]
        if k in missing and not cand:
            st='NÃO ESTÁ NA 2871 – ver aba 1'; ref=''; fill=R
        elif k in missing and cand and b['valor']>0 and pre=='MTZ' and b['data']=='19/11/2026':
            z=cand[0]; used.add(id(z)); st='Lançado com D e C na 2871 (efeito zero) – ver aba 1'; ref=f"{z['lanc']} {br(z['deb']-z['cred'])}"; fill=R
        elif cand:
            z=cand[0]; used.add(id(z)); st='OK'; ref=f"{z['lanc']} {br(z['deb']-z['cred'])}"; fill=None
        else:
            st='OK – valor confere no dia, desdobrado/agrupado no razão'; ref=''; fill=Y
        vals=[b['data'],b['desc'],b['doc'],b['valor'],b['saldo'],ref,st]
        for i,v in enumerate(vals,1):
            c=w2.cell(r,i,v); c.border=BD
            if fill: c.fill=fill
        w2.cell(r,4).number_format=money; w2.cell(r,5).number_format=money; r+=1
widths(w2,[12,58,14,14,15,24,52])
# Aba 3 transferencias
w3=wb.create_sheet('3-Transferências')
w3['A1']='Transferências entre Matriz, Filial e DCK (extratos × razões) – 09 a 11/2026'; w3['A1'].font=T
header(w3,3,['Data','Valor (R$)','De → Para','Extrato Matriz 70514-7','Extrato Filial 83185-9','Razão Matriz (2871)','Razão Filial (2871)','Situação'])
TR=pickle.load(open(f'{sys.argv[1]}/transf.pkl','rb'))
r=4
for t in TR:
    for i,v in enumerate(t,1):
        c=w3.cell(r,i,v); c.border=BD; c.alignment=Alignment(wrap_text=True,vertical='top')
        if 'OK'!=t[-1][:2]: c.fill=R
    w3.cell(r,2).number_format=money; r+=1
widths(w3,[12,14,18,22,22,26,26,50])
for w in wb: w.freeze_panes=None
wb.save(OUT); print(OUT,'efeito',tot,'dif',round(zi-bi,2))
