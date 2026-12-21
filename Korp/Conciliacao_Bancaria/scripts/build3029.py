# Conciliação Itaú (3029) x extratos Itaú 06-11/2026 – Korp Matriz. Uso: python3 build3029.py saida.xlsx
import sys
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter
H=Font(bold=True,color='FFFFFF'); HF=PatternFill('solid',fgColor='1F4E78'); T=Font(bold=True,size=13)
Y=PatternFill('solid',fgColor='FFF2CC'); R=PatternFill('solid',fgColor='F8CBAD'); G=PatternFill('solid',fgColor='E2EFDA')
th=Side(style='thin',color='BFBFBF'); BD=Border(left=th,right=th,top=th,bottom=th); M='#,##0.00;[Red]-#,##0.00'
EXT=[('22/06/2026','PIX RECEBIDO KORP IN21/06',500.00,500.00,'Na 3029 – lanç. 144624 (22/06, TED do Sicredi Matriz) – OK',''),
('31/08/2026','RENDIMENTOS REND PAGO APLIC AUT MAIS',0.18,500.18,'NA 2871 – lanç. 154568','Trocar a conta de débito do lanç. 154568: 2871 → 3029'),
('31/08/2026','PIX ENVIADO GILVANE KAUDINSKI',-423.36,76.82,'Na 3029 – lanç. 148845 em 01/09 (NF AD00118/26 New Life Piracicaba Apart Hotel)','Valor certo, DATA diferente: o banco debitou em 31/08 e o razão está em 01/09. Ajustar a data para 31/08 (só muda o saldo de agosto: 3029 fica 76,82 em 31/08).'),
('29/10/2026','BOLETOS RECEBIDOS 29/10S (DCK 53/5)',10.00,86.82,'NA 2871 – lanç. 154569','Trocar a conta de débito do lanç. 154569: 2871 → 3029'),
('29/10/2026','TAR/CUSTAS COBRANCA',-6.88,79.94,'NA 2871 – lanç. 154570','Trocar a conta de crédito do lanç. 154570: 2871 → 3029'),
('30/10/2026','TAR/CUSTAS COBRANCA 29/10 (estorno)',6.88,86.82,'NA 2871 – lanç. 154572','Trocar a conta de débito do lanç. 154572: 2871 → 3029'),
('10/11/2026','BOLETOS RECEBIDOS 10/11S (Radiadores Coroa 56/5)',821.29,908.11,'NA 2871 – lanç. 153999','Trocar a conta de débito do lanç. 153999: 2871 → 3029'),
('10/11/2026','TAR/CUSTAS COBRANCA',-0.89,907.22,'NA 2871 – lanç. 154573','Trocar a conta de crédito do lanç. 154573: 2871 → 3029')]
wb=Workbook(); ws=wb.active; ws.title='Resumo'
ws['A1']='KORP INFORMÁTICA (Matriz) – Banco Itaú ag. 3892 c/c 98804-3 – conta 3029 – 06 a 11/2026'; ws['A1'].font=T
rows=[('Saldo do extrato Itaú em 30/11/2026',907.22),('Saldo da conta 3029 no balancete de 30/11/2026',76.64),('Diferença (razão − banco)',-830.58),('',None),
('Lançamentos do Itaú que estão na 2871 (Sicredi) e não na 3029',830.58),('Diferença depois das correções',0.0)]
r=3
for a,b in rows:
    ws.cell(r,1,a); c=ws.cell(r,2,b)
    if b is not None: c.number_format=M
    if a.startswith(('Diferença','Lançamentos')): ws.cell(r,1).font=Font(bold=True)
    r+=1
r+=1
for l in ['CONCLUSÃO',
'• O razão da 3029 (06 a 11/2026) tem só 2 lançamentos: 144624 TED de 500,00 do Sicredi (22/06) e 148845 de 423,36 (New Life Piracicaba Apart Hotel, pago por PIX a Gilvane Kaudinski). Saldo 76,64.',
'• O 148845 está em 01/09, mas o Itaú debitou em 31/08: ajustar a data para 31/08 (não muda o saldo de novembro).',
'• Todo o resto do movimento do Itaú de agosto a novembro (6 lançamentos, líquido de R$ 830,58) foi lançado na conta 2871 do Sicredi.',
'• Não é preciso lançar nada novo: basta trocar a conta 2871 → 3029 nos lanç. 154568, 154569, 154570, 154572, 153999 e 154573.',
'• Com isso a 3029 fecha com o extrato (907,22) e a 2871 do Sicredi melhora em 830,58 (os mesmos itens já estão na conciliação do Sicredi da Matriz).',
'• Obs.: o saldo do Itaú inclui 7.718,86 em "Aplic Aut Mais" (posição de 05/12/2026, fora do período). Em 30/11 o extrato mostra saldo de 907,22.',]:
    ws.cell(r,1,l).font=Font(bold=(l=='CONCLUSÃO')); r+=1
ws.column_dimensions['A'].width=62; ws.column_dimensions['B'].width=16
w=wb.create_sheet('1-Extrato x Razão')
w['A1']='Extrato Itaú linha a linha e onde está no razão'; w['A1'].font=T
hd=['Data','Histórico do extrato','Valor','Saldo do extrato','Onde está no razão','O que fazer','Corrigido? (Sim/Não)','Observação do cliente']
for i,h in enumerate(hd,1):
    c=w.cell(3,i,h); c.font=H; c.fill=HF; c.border=BD; c.alignment=Alignment(wrap_text=True)
r=4
for e in EXT:
    f=R if e[4].startswith('NA 2871') else G
    for i,v in enumerate(list(e)+['',''],1):
        c=w.cell(r,i,v); c.border=BD; c.alignment=Alignment(wrap_text=True,vertical='top')
        if i in (3,4): c.number_format=M
        if i==5: c.fill=f
        if i in (7,8): c.fill=Y
    r+=1
w.cell(r,2,'Total a trocar da 2871 para a 3029').font=Font(bold=True)
c=w.cell(r,3,round(sum(e[2] for e in EXT if e[4].startswith('NA')),2)); c.number_format=M; c.font=Font(bold=True)
for i,x in enumerate([11,46,12,14,30,52,12,28],1): w.column_dimensions[get_column_letter(i)].width=x
wb.save(sys.argv[1]); print('ok',sum(e[2] for e in EXT if e[4].startswith('NA')))
