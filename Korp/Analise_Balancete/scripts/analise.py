# uso (na pasta Korp/Analise_Balancete): python3 scripts/analise.py
from openpyxl import load_workbook, Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
def load(f):
    w=load_workbook(f,data_only=True).active; R={}; I=None
    for r in w.iter_rows(values_only=True):
        if I is None:
            if 'Classificação' in r: I={h:i for i,h in enumerate(r) if h}
            continue
        if r[I['Conta']] in (None,'') or r[I['Sintético']]=='Sim': continue
        g=lambda k: float(r[I[k]] or 0)
        R[int(float(r[I['Conta']]))]=(str(r[I['Classificação']]).strip(),str(r[I['Descrição Conta']]).strip(),g('Saldo Anterior'),g('Débito'),g('Crédito'),g('Saldo Atual'))
    return R
M=load('Balancete_Matriz_11-2026.xlsx'); F=load('Balancete_Filial_11-2026.xlsx')
s=lambda B,c,i=5: B.get(c,('','',0,0,0,0))[i]
T=lambda c,i=5: round(s(M,c,i)+s(F,c,i),2)
W=Font(bold=True,color='FFFFFF'); HD=PatternFill('solid',fgColor='1F4E78'); th=Side(style='thin',color='BFBFBF'); BD=Border(top=th,bottom=th,left=th,right=th); NF='#,##0.00;[Red]-#,##0.00'
def aba(wb,nome,titulo,cols,linhas,larg):
    w=wb.create_sheet(nome); w['A1']=titulo; w['A1'].font=Font(bold=True,size=13)
    for i,h in enumerate(cols,1):
        x=w.cell(3,i,h); x.font=W; x.fill=HD; x.border=BD; x.alignment=Alignment(wrap_text=True,vertical='center',horizontal='center')
    for n,l in enumerate(linhas,4):
        for i,v in enumerate(l,1):
            x=w.cell(n,i,v); x.border=BD; x.alignment=Alignment(wrap_text=True,vertical='top')
            if isinstance(v,float): x.number_format=NF
    for i,v in enumerate(larg): w.column_dimensions[chr(65+i)].width=v
    w.freeze_panes='A4'; w.page_setup.orientation='landscape'; w.sheet_properties.pageSetUpPr.fitToPage=True; w.page_setup.fitToHeight=0
wb=Workbook(); wb.remove(wb.active)
A=[
('Corrigir','Balancete da Matriz não fecha','—',1.95,'Em novembro, créditos maiores que débitos em 1,95. No saldo, ativo × passivo + resultado difere 232,56 (230,61 já vinham de antes). A Filial fecha.','Rodar o botão "Diferenças" do sistema na empresa 1.'),
('Corrigir','Empréstimo DCK lançado na 3086 (lanç. 153641)','3086 / 3085',36000.0,'O balancete ainda mostra o crédito na 3086 da Matriz.','Trocar o crédito para 3085 (ou gerar o balancete de novo, se já trocou).'),
('Verificar','IRRF da aplicação Sicredi muito alto','3114 / 2858',2687.07,f'Rendimento do mês 2.720,05 e IRRF 2.687,07 (99%). A 2858 acumula {s(F,2858):,.2f}.'.replace(',','X').replace('.',',').replace('X','.'),'Extrato da aplicação Sicredi (Filial).'),
('Verificar','Receita acumulada parece pequena (novembro confere)','3.1.1',524369.19,'Novembro confere com o relatório de serviços (524.369,19). O acumulado anterior é de cerca de 1,1 milhão, enquanto as despesas acumuladas são bem maiores.','Balancete de 01/01 a 30/11 e faturamento de janeiro a outubro.'),
('Verificar','Fornecedores com saldo devedor','2230',T(2230),'Pagamentos sem a nota lançada, ou adiantamentos na conta errada.','Razão 2230 das duas empresas.'),
('Verificar','Clientes a receber da Filial','2436',s(F,2436),'Confirmar com o contas a receber em 30/11.','Relatório de títulos em aberto.'),
('Verificar','13º e férias a pagar com saldo devedor (Filial)','2525 / 2524',round(s(F,2525)+s(F,2524),2),'Pagamento sem a provisão, ou adiantamento lançado na conta a pagar.','Razão 2525 e 2524; provisão da folha.'),
('Verificar','Adiantamento de férias invertido (Matriz)','2463',s(M,2463),'Conta de ativo com saldo credor.','Razão 2463.'),
('Verificar','INSS invertido na Matriz e acumulado na Filial','2531',T(2531),'Matriz -584.785,71 e Filial 668.031,68. O pagamento é feito na Matriz e a provisão da Filial não é baixada.','DCTFWeb e guia de 11/2026.'),
('Verificar','IRRF s/ folha maior que o provisionado no mês','2533',T(2533),f'Provisão de novembro: {T(2533,4):,.2f}.'.replace(',','X').replace('.',',').replace('X','.'),'Razão 2533 e guias.'),
('Verificar','FGTS a recolher','2530',T(2530),f'Provisão de novembro: {T(2530,4):,.2f}.'.replace(',','X').replace('.',',').replace('X','.'),'Guia FGTS de 11/2026.'),
('Arrumar','PIS, COFINS, INSS e FGTS não são transferidos entre Matriz e Filial','2512 / 2513',s(F,2513),'No consolidado sobra só novembro; separado, a Matriz fica devedora e a Filial credora e o valor cresce todo mês.','Definir o lançamento de transferência pela 2872.'),
('Verificar','Sem provisão de IRPJ e CSLL','2752 / 2753',0.0,'Nada provisionado em novembro; IRPJ a recolher da Matriz e da Filial se anulam (17.905,70).','Informar o regime (Lucro Real ou Presumido) e a apuração.'),
('Verificar','Contas paradas','3132 / 2131',s(M,3132),'Mercado Pago 5.013,43 e Caixa 138,80 sem movimento no mês.','Extrato Mercado Pago de 11/2026.'),
('Plano de contas','Aviso prévio (comercial) fora do grupo de resultado','2579',s(F,2579),'Aparece na classificação 5.1.1.1.1.6 e não consta no plano de contas enviado.','Conferir o cadastro da conta.'),
('Verificar','Impostos retidos por clientes','1.1.2.3',0.0,'Os balancetes não têm saldo de PIS, COFINS, CSLL ou IRRF retidos a recuperar sobre faturamento.','Faturamento com as retenções destacadas nas notas.'),
('Plano de contas','Encargos INSS ADM Geral com saldo credor (Matriz)','2996',s(M,2996),'Despesa com saldo de receita.','Razão 2996.'),
]
aba(wb,'Achados','Korp – análise do balancete de 11/2026 (Matriz e Filial)',['Tipo','Ponto','Conta','Valor','O que vi','O que fazer / o que preciso'],[list(x) for x in A],[16,48,14,16,70,50])
imp=[]
for nome,B in (('Matriz',M),('Filial',F)):
    rec=sum(v[4]-v[3] for v in B.values() if v[0].startswith('3.1.1.1.'))
    for imposto,conta in (('PIS',2567),('COFINS',2568),('ISS',2569)):
        v=round(s(B,conta,3)-s(B,conta,4),2); imp.append([nome,imposto,round(rec,2),v,f'{v/rec*100:.2f}%'.replace('.',',')])
aba(wb,'Impostos s receita','Novembro/2026 – receita e ISS conferidos com o relatório de serviços (Matriz 5 notas, Filial 91 notas)',['Empresa','Imposto','Receita do mês','Imposto contabilizado','% sobre a receita'],imp,[12,10,18,22,18])
rows=[]
for c in sorted(set(M)|set(F),key=lambda c:(M.get(c) or F.get(c))[0]):
    b=M.get(c) or F.get(c)
    rows.append([b[0],c,b[1],float(s(M,c)),float(s(F,c)),float(T(c,2)),float(T(c,3)),float(T(c,4)),float(T(c))])
aba(wb,'Consolidado','Balancete 11/2026 – Matriz + Filial (ativo: positivo = devedor; passivo e resultado: positivo = credor)',['Classificação','Conta','Descrição','Saldo Matriz','Saldo Filial','Anterior consolidado','Débito','Crédito','Saldo consolidado'],rows,[18,8,48,17,17,18,15,15,18])
wb.save('Analise_Balancete_Korp_11-2026.xlsx')
for l in imp: print(l)
