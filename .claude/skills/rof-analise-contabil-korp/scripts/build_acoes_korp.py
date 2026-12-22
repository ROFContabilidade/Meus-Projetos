# Planilha "o que lançar e corrigir" da Korp, uma aba por empresa, com colunas separadas
# uso: python3 build_acoes_korp.py Conciliacao_Korp_Matriz_Filial_08-11_2026.xlsx saida.xlsx
# (a planilha única é lida só para conferir os efeitos de cada item)
import sys
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
src=load_workbook(sys.argv[1])
EF={}
for aba in ('A Lançar','Corrigir'):
    for r in src[aba].iter_rows(min_row=4,values_only=True):
        if r[0] and str(r[0])[0] in 'LC' and r[1] in ('Matriz','Filial'): EF[r[0]]=round(float(r[6] or 0),2)
DB='Despesas Bancárias'; MUT='3085 Empréstimo Mútuo DCK'
# ref, empresa, data, nº lanç., movimento, valor, hoje D, hoje C, deve D, deve C, CC, ação, obs
L=[
('L1','Matriz','13/10/2026','—','TARIFA COM R LIQUIDACAO COB000005',8.25,'—','—',DB,'2871','CC384','Lançar',''),
('L2','Matriz','15/10/2026','—','RECEBIMENTO PIX da Filial CX561592',23500.00,'—','—','2871','2872','CC318','Lançar','Par com o L3 da Filial'),
('L3','Filial','15/10/2026','—','PAGAMENTO PIX para a Matriz CX561593',23500.00,'—','—','2872','2871','CC318','Lançar','Par com o L2 da Matriz'),
('L4','Filial','08/10/2026','—','TARIFA BAIXA DE TITULOS COB000009',17.55,'—','—',DB,'2871','CC384','Lançar',''),
('L5','Filial','08/10/2026','—','TARIFA COM R LIQUIDACAO COB000005',9.75,'—','—',DB,'2871','CC384','Lançar',''),
('L6','Filial','15/10/2026','—','TARIFA COM R LIQUIDACAO COB000001',1.95,'—','—',DB,'2871','CC384','Lançar',''),
('L7','Filial','15/10/2026','—','TARIFA COM R LIQUIDACAO COB000004',7.80,'—','—',DB,'2871','CC384','Lançar',''),
('L8','Filial','06/11/2026','—','RECEBIMENTO PIX DCK SERVICOS CX590981',50000.00,'—','—','2871',MUT,'CC318','Lançar','Estava lançado na Matriz (lanç. 153562, item C13)'),
('L9','Filial','30/11/2026','—','RECEBIMENTO PIX DCK SERVICOS CX913792',85000.00,'—','—','2871',MUT,'CC318','Lançar','Estava lançado na Matriz (lanç. 154565, item C14)'),
]
C=[
('C1','Matriz','31/08/2026','154568','Rendimento aplicação automática ITAÚ',0.18,'2871','(receita)','3029 Banco Itaú','(receita)','','Trocar conta do débito',''),
('C2','Matriz','31/08/2026','148845','PIX ITAÚ para Gilvane Kaudinski (NF New Life Piracicaba)',423.36,'(despesa)','3029','(despesa)','3029','','Trocar a data','Está com data 01/09; o banco debitou em 31/08. Não afeta a 2871'),
('C3','Matriz','19/10/2026','152253','RECEBIMENTO PIX da Filial CX725624',105000.00,'— (sem contrapartida)','2872','2871','2872','CC318','Completar o débito','Se o sistema não deixar, excluir e lançar de novo. O par da Filial (152254) está certo'),
('C4','Matriz','21/10/2026','153118','RECEBIMENTO PIX da Filial CX266088',25000.00,'— (sem contrapartida)','2872','2871','2872','CC318','Completar o débito','Se o sistema não deixar, excluir e lançar de novo. O par da Filial (153119) está certo'),
('C5','Matriz','29/10/2026','154569','Boleto recebido no ITAÚ (DCK 53/5)',10.00,'2871','(receita)','3029 Banco Itaú','(receita)','','Trocar conta do débito',''),
('C6','Matriz','29/10/2026','154570','Tarifa de cobrança ITAÚ',6.88,DB,'2871',DB,'3029 Banco Itaú','CC384','Trocar conta do crédito','O estorno é o lanç. 154572 (linha abaixo)'),
('C6','Matriz','30/10/2026','154572','Estorno da tarifa de cobrança ITAÚ',6.88,'2871',DB,'3029 Banco Itaú',DB,'CC384','Trocar conta do débito','Estorno do lanç. 154570'),
('C7','Matriz','30/10/2026','153236','PAGAMENTO PIX Vinicius Luiz Bart (férias)',3332.00,'(férias)','2872','(férias)','2871','','Trocar conta do crédito',''),
('C8','Matriz','10/11/2026','153999','Boleto recebido no ITAÚ (Radiadores Coroa 56/5)',821.29,'2871','(cliente)','3029 Banco Itaú','(cliente)','','Trocar conta do débito',''),
('C9','Matriz','10/11/2026','154573','Tarifa de cobrança ITAÚ',0.89,DB,'2871',DB,'3029 Banco Itaú','CC384','Trocar conta do crédito',''),
('C10','Matriz','19/11/2026','154018','PAGAMENTO PIX CEF (FGTS 10/2026)',19453.69,'(FGTS)','2872','(FGTS)','2871','','Trocar conta do crédito',''),
('C11','Matriz','19/11/2026','154041','RECEBIMENTO PIX DCK SERVICOS',30000.00,'2871','2871','2871',MUT,'CC318','Trocar conta do crédito',''),
('C12','Matriz','10/11/2026','153641','RECEBIMENTO PIX DCK SERVICOS CX934790',36000.00,'2871','3086 (conta da DCK)','2871',MUT,'CC318','Trocar conta do crédito','A 3086 é a conta a receber da DCK, não da Korp. Não afeta a 2871'),
('C13','Matriz','06/11/2026','153562','TED DCK → Filial (entrou no banco da Filial)',50000.00,'2871','2871','—','—','','Excluir','Vai para a Filial (item L8). Não afeta o saldo da 2871'),
('C14','Matriz','30/11/2026','154565','TED DCK → Filial (entrou no banco da Filial)',85000.00,'2871','2871','—','—','','Excluir','Vai para a Filial (item L9). Não afeta o saldo da 2871'),
('C15','Filial','28/09/2026','151418','TED para a Matriz (saiu 1 vez no banco)',70000.00,'(CC320)','2871','—','—','CC320','Excluir','Duplicado: o lanç. 153603 (CC318) do mesmo dia é o certo'),
('C16','Filial','22/10/2026','153121','PAGAMENTO PIX Felipe Dalbert Roggia (rescisão)',7807.85,'(rescisão)','2872','(rescisão)','2871','','Trocar conta do crédito',''),
('C17','Filial','06/11/2026','153555','PAGAMENTO PIX Fernanda Araujo de Melo (dif. salário)',607.81,'(salário)','2872','(salário)','2871','','Trocar conta do crédito',''),
('C18','Filial','11/11/2026','153807','TARIFA COM R LIQUIDACAO',1.95,'2871','2872','2872','2871','','Inverter D e C',''),
('C19','Filial','19/11/2026','154025','PAGAMENTO PIX Antonio Sergio de Siqueira (rescisão)',8270.23,'(rescisão)','2872','(rescisão)','2871','','Trocar conta do crédito',''),
('C20','Filial','23/11/2026','154054','Débito em conta VIVO',1002.47,'2871','2872','2872','2871','','Inverter D e C',''),
('C21','Filial','25/11/2026','154101','Débito em conta LIGGA',1350.00,'2871','2872','2872','2871','','Inverter D e C',''),
('C22','Filial','30/11/2026','154552','Débito em conta VIVO Monitora Dados',22.54,'2871','2872','2872','2871','','Inverter D e C',''),
('C23','Filial','30/11/2026','154554','Débito em conta VIVO IP Dedicado',493.55,'2871','2872','2872','2871','','Inverter D e C',''),
('C24','Filial','30/11/2026','154564','DEB. FOLHA PAGTO 000205 (13º salário)',49629.00,'2871','2872','2872','2871','','Inverter D e C','O lado da Matriz (154563) está certo'),
('C25','Filial','30/11/2026','154584','DEB. FOLHA PAGTO LMX---04 (13º)',1049.72,'(13º)','2872','(13º)','2871','','Trocar conta do crédito',''),
]
assert sorted({x[0] for x in L+C})==sorted(EF),'itens diferentes da planilha única'
wb=Workbook(); wb.remove(wb.active)
T=Font(bold=True,size=13); B=Font(bold=True); W=Font(bold=True,color='FFFFFF')
HL=PatternFill('solid',fgColor='375623'); HC=PatternFill('solid',fgColor='C65911'); TOT=PatternFill('solid',fgColor='D9D9D9')
RED=PatternFill('solid',fgColor='FCE4D6'); GRN=PatternFill('solid',fgColor='E2EFDA')
th=Side(style='thin',color='BFBFBF'); BD=Border(top=th,bottom=th,left=th,right=th)
NF='#,##0.00;[Red]-#,##0.00'
INFO={'Matriz':('03.623.045/0001-00','Sicredi 0737 c/c 70514-7 (conta 2871) e Itaú ag. 3892 c/c 98804-3 (conta 3029)',-159875.48),
      'Filial':('03.623.045/0002-91','Sicredi 0737 c/c 83185-9 (conta 2871)',-58728.32)}
COLS=['Ref.','Data','Nº lanç.','Movimento no extrato','Valor','Hoje\nDébito','Hoje\nCrédito','Deve ficar\nDébito','Deve ficar\nCrédito','CC','O que fazer','Efeito no saldo da 2871','Feito?','Observação']
for emp in ('Matriz','Filial'):
    w=wb.create_sheet(emp); cnpj,banco,dif=INFO[emp]
    w['A1']=f'KORP INFORMÁTICA – {emp.upper()} (CNPJ {cnpj}) – o que lançar e corrigir no razão – 08 a 11/2026'; w['A1'].font=T
    w['A2']=f'Bancos: {banco}. Diferença razão 2871 − extrato em 30/11/2026: {dif:,.2f}'.replace(',','X').replace('.',',').replace('X','.')+'. Depois de todos os itens: 0,00.'
    w['A3']='"Hoje" = como está no razão. "Deve ficar" = como tem que ficar. Contas entre parênteses ficam como estão. Marque "Sim" na coluna Feito? quando terminar.'
    r=5; dv=DataValidation(type='list',formula1='"Sim,Não"',allow_blank=True); w.add_data_validation(dv)
    tot_geral=0
    for titulo,lst,fill in (('1. A LANÇAR – está no extrato e não existe no razão',L,HL),('2. CORRIGIR – já lançado, com conta, sinal, data ou empresa errada',C,HC)):
        w.cell(r,1,titulo).font=Font(bold=True,size=12,color=fill.fgColor.rgb[2:]); r+=1
        for i,h in enumerate(COLS,1):
            x=w.cell(r,i,h); x.font=W; x.fill=fill; x.border=BD; x.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center')
        w.row_dimensions[r].height=30; r+=1; tot=0; vistos=set()
        for it in [x for x in lst if x[1]==emp]:
            ref,_,d,lanc,mov,val,hd,hc,dd,dc,cc,acao,obs=it
            ef=EF[ref] if ref not in vistos else 0.0; vistos.add(ref)
            vals=[ref,d,int(lanc) if lanc.isdigit() else lanc,mov,float(val),hd,hc,dd,dc,cc,acao,ef,'',obs]
            for i,v in enumerate(vals,1):
                x=w.cell(r,i,v); x.border=BD; x.alignment=Alignment(wrap_text=True,vertical='top',horizontal='center' if i in (1,2,3,10,13) else None)
                if i in (5,12): x.number_format=NF
                if i in (6,7): x.fill=RED
                if i in (8,9): x.fill=GRN
            w.cell(r,3).font=B; dv.add(w.cell(r,13)); tot+=ef; r+=1
        for i in range(1,len(COLS)+1): w.cell(r,i).fill=TOT; w.cell(r,i).border=BD
        w.cell(r,11,'Total').font=B; x=w.cell(r,12,round(tot,2)); x.number_format=NF; x.font=B
        tot_geral+=tot; r+=2
    w.cell(r,11,'Efeito total (zera a diferença)').font=B; x=w.cell(r,12,round(tot_geral,2)); x.number_format=NF; x.font=B
    assert abs(tot_geral+dif)<0.01,(emp,tot_geral,dif)
    for c,v in zip('ABCDEFGHIJKLMN',[6,11,10,40,13,16,16,18,18,8,20,14,8,40]): w.column_dimensions[c].width=v
    w.freeze_panes='A5'
    w.page_setup.orientation='landscape'; w.sheet_properties.pageSetUpPr.fitToPage=True; w.page_setup.fitToWidth=1; w.page_setup.fitToHeight=0
wb.save(sys.argv[2]); print('ok',len(L),len(C))
