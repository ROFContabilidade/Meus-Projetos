# Extrai da planilha única só o que lançar e corrigir, separado por empresa
# uso: python3 build_acoes_korp.py Conciliacao_Korp_Matriz_Filial_08-11_2026.xlsx saida.xlsx
import sys
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.worksheet.datavalidation import DataValidation
src=load_workbook(sys.argv[1])
def itens(aba):
    return [r for r in src[aba].iter_rows(min_row=4,values_only=True) if r[0] and str(r[0])[0] in 'LC' and r[1] in ('Matriz','Filial')]
L=itens('A Lançar'); C=itens('Corrigir')
wb=Workbook(); wb.remove(wb.active)
T=Font(bold=True,size=13); B=Font(bold=True); W=Font(bold=True,color='FFFFFF')
HL=PatternFill('solid',fgColor='375623'); HC=PatternFill('solid',fgColor='C65911'); TOT=PatternFill('solid',fgColor='D9D9D9')
th=Side(style='thin',color='BFBFBF'); BD=Border(top=th,bottom=th,left=th,right=th)
NF='#,##0.00;[Red]-#,##0.00'
INFO={'Matriz':('03.623.045/0001-00','Sicredi 0737 c/c 70514-7 (2871) e Itaú ag. 3892 c/c 98804-3 (3029)',-159875.48),
      'Filial':('03.623.045/0002-91','Sicredi 0737 c/c 83185-9 (2871)',-58728.32)}
for emp in ('Matriz','Filial'):
    w=wb.create_sheet(emp); cnpj,banco,dif=INFO[emp]
    w['A1']=f'KORP INFORMÁTICA – {emp.upper()} (CNPJ {cnpj}) – o que lançar e corrigir no razão – 08 a 11/2026'; w['A1'].font=T
    w['A2']=f'Bancos: {banco}. Diferença razão 2871 − extrato em 30/11/2026: {dif:,.2f}'.replace(',','X').replace('.',',').replace('X','.')+'. Depois de todos os itens abaixo: 0,00.'
    w['A3']='Débito = entrada no banco; crédito = saída. CC318 = transferências e empréstimos; CC384 = tarifas. Marque "Sim" na coluna Feito? quando lançar.'
    r=5; dv=DataValidation(type='list',formula1='"Sim,Não"',allow_blank=True); w.add_data_validation(dv)
    tot_geral=0
    for titulo,lst,fill,col in (('1. A LANÇAR – está no extrato e não existe no razão',L,HL,'Lançamento a fazer'),('2. CORRIGIR – já lançado, com conta, sinal, data ou empresa errada',C,HC,'O que corrigir')):
        w.cell(r,1,titulo).font=Font(bold=True,size=12,color=fill.fgColor.rgb[2:]); r+=1
        for i,h in enumerate(['Ref.','Data','Movimento no extrato','Como está hoje no razão',col,'Efeito no saldo da 2871','Feito?','Observação'],1):
            x=w.cell(r,i,h); x.font=W; x.fill=fill; x.border=BD; x.alignment=Alignment(wrap_text=True,vertical='center')
        r+=1; tot=0
        for it in [x for x in lst if x[1]==emp]:
            ref,_,d,mov,como,acao,ef=it[:7]
            for i,v in enumerate([ref,d,mov,como,acao,float(ef or 0),'',''],1):
                x=w.cell(r,i,v); x.border=BD; x.alignment=Alignment(wrap_text=True,vertical='top')
                if i==6: x.number_format=NF
            dv.add(w.cell(r,7)); tot+=ef or 0; r+=1
        for i in range(1,9): w.cell(r,i).fill=TOT; w.cell(r,i).border=BD
        w.cell(r,5,'Total').font=B; x=w.cell(r,6,round(tot,2)); x.number_format=NF; x.font=B
        tot_geral+=tot; r+=2
    w.cell(r,5,'Efeito total (deve zerar a diferença)').font=B; x=w.cell(r,6,round(tot_geral,2)); x.number_format=NF; x.font=B
    assert abs(tot_geral+dif)<0.01,(emp,tot_geral,dif)
    for c,v in zip('ABCDEFGH',[7,13,46,46,50,16,9,30]): w.column_dimensions[c].width=v
    w.freeze_panes='A5'
    w.page_setup.orientation='landscape'; w.page_setup.fitToWidth=1; w.sheet_properties.pageSetUpPr.fitToPage=True; w.page_setup.fitToHeight=0
wb.save(sys.argv[2]); print('ok',len(L),len(C))
