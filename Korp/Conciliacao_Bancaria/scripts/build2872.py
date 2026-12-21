import pickle,sys
from openpyxl import Workbook
from openpyxl.styles import Font,PatternFill,Alignment,Border,Side
from openpyxl.utils import get_column_letter
S=sys.argv[1]; OUT=sys.argv[2]
Z=pickle.load(open(f'{S}/raz_2872c.pkl','rb')); pairs,sem=pickle.load(open(f'{S}/pares2872.pkl','rb'))
M={r['lanc'] for r in pickle.load(open(f'{S}/raz_mtz.pkl','rb'))['recs']}; F={r['lanc'] for r in pickle.load(open(f'{S}/raz_fil.pkl','rb'))['recs']}
br=lambda x:f'{x:,.2f}'.replace(',','X').replace('.',',').replace('X','.')
EMP={1:'Matriz',9:'Filial'}
H=Font(bold=True,color='FFFFFF'); HF=PatternFill('solid',fgColor='1F4E78'); T=Font(bold=True,size=13)
Y=PatternFill('solid',fgColor='FFF2CC'); R=PatternFill('solid',fgColor='F8CBAD'); G=PatternFill('solid',fgColor='E2EFDA'); A=PatternFill('solid',fgColor='FFE699')
thin=Side(style='thin',color='BFBFBF'); BD=Border(left=thin,right=thin,top=thin,bottom=thin); money='#,##0.00;[Red]-#,##0.00'
def header(ws,row,cols):
    for i,c in enumerate(cols,1):
        x=ws.cell(row,i,c); x.font=H; x.fill=HF; x.alignment=Alignment(wrap_text=True,vertical='center'); x.border=BD
def put(ws,row,vals,fill=None,money_cols=()):
    for i,v in enumerate(vals,1):
        c=ws.cell(row,i,v); c.border=BD; c.alignment=Alignment(wrap_text=True,vertical='top')
        if fill: c.fill=fill
        if i in money_cols: c.number_format=money
def widths(ws,w):
    for i,x in enumerate(w,1): ws.column_dimensions[get_column_letter(i)].width=x
val=lambda r:round(r['deb']-r['cred'],2)
# ---- correções (sem par)
INV={153807,154054,154101,154552,154554,154564}
TROCA={153121,153555,154025,154584,153236,154018}
C=[]
for r in sem:
    v=val(r); e=EMP[r['emp']]
    if r['lanc'] in INV:
        C.append((r['data'],e,r['lanc'],r['obs'],v,round(-2*v,2),'Lançado D 2871 / C 2872 (saída do banco registrada como entrada)',f"Inverter o lanç. {r['lanc']} para D 2872 / C 2871. O par da Matriz (lanç. {r['lanc']-1}) está certo.",'Corrige também a 2871 da Filial'))
    elif r['lanc'] in TROCA:
        C.append((r['data'],e,r['lanc'],r['obs'],v,round(-v,2),'Crédito na 2872 sem par na outra empresa: o pagamento saiu do banco da própria '+e,f"Trocar a conta de crédito do lanç. {r['lanc']}: 2872 → 2871 (não lançar de novo).",'Corrige também a 2871 da '+e))
    else:
        C.append((r['data'],e,r['lanc'],r['obs'],v,0.0,'Par do lanç. de inversão acima – está certo','Nenhuma (é o lado da Matriz do mesmo pagamento).','—'))
C.sort(key=lambda c:(c[0][3:5],c[0][:2],c[2]))
EXTRA=[('15/10/2026','Matriz e Filial','—','PIX de 23.500,00 da Filial para a Matriz (CX561592/CX561593)',0.0,0.0,'Não lançado em nenhuma das duas empresas','Lançar o par, igual às demais transferências: Filial D 2872 / C 2871 e Matriz D 2871 / C 2872 (CC318).','Corrige a 2871 das duas'),
       ('19/10/2026','Matriz',152253,'PAGAMENTO PIX-CX725625 (105.000,00) – par do lanç. 152254 da Filial',0.0,0.0,'C 2872 certo, mas o DÉBITO não está na 2871 da Matriz','Trocar a conta de débito do lanç. 152253 para 2871.','Corrige a 2871 da Matriz'),
       ('21/10/2026','Matriz',153118,'PAGAMENTO PIX-CX266089 (25.000,00) – par do lanç. 153119 da Filial',0.0,0.0,'C 2872 certo, mas o DÉBITO não está na 2871 da Matriz','Trocar a conta de débito do lanç. 153118 para 2871.','Corrige a 2871 da Matriz')]
tot=round(sum(c[5] for c in C),2)
wb=Workbook(); ws=wb.active; ws.title='Resumo'
ws['A1']='KORP INFORMÁTICA – Conta 2872 Transferência de recursos (Matriz × Filial) – 09 a 11/2026'; ws['A1'].font=T
L=['COMO A CONTA FUNCIONA',
'• A 2872 é a conta de ligação entre Matriz e Filial. Cada operação que mexe no banco de uma empresa e no resultado/título da outra gera um PAR de lançamentos',
'  com números seguidos (Matriz = N−1, Filial = N), um a débito e outro a crédito da 2872. Somando as duas empresas, cada par dá zero.',
'• Tipos de par encontrados: (a) transferência entre os bancos Sicredi da Matriz e da Filial; (b) despesa da Matriz paga pelo banco da Filial (salários, Copel, Ligga, Vivo, tarifas);',
'  (c) recebimento de cliente da Filial que entrou no banco da Matriz (Arla 32 em 14/10).',
'• Por isso cada empresa sozinha tem saldo de ±34 milhões (acúmulo de anos), mas o CONSOLIDADO deve ser zero. Em 01/09/2026 o consolidado era 0,00.',
'',
'SALDOS',]
r=3
for l in L: ws.cell(r,1,l).font=Font(bold=l.isupper() and len(l)<30); r+=1
header(ws,r,['','Matriz (balancete)','Filial (balancete)','Consolidado (razão 1+9)']); r+=1
rows=[('Saldo em 31/08/2026','','',0.0),('Saldo em 30/09/2026','','',0.0),('Saldo em 31/10/2026',-34172884.96,34161745.11,-11139.85),('Saldo em 30/11/2026',-34681460.57,34535940.25,-145520.32)]
for x in rows: put(ws,r,list(x),money_cols=(2,3,4)); r+=1
r+=1
for l in [f'CONCLUSÃO',
 '• 44 pares se anulam (transferências e pagamentos de uma empresa pela outra) – estão corretos.',
 f'• 18 lançamentos ficaram sem par e somam R$ -145.520,32 = todo o saldo consolidado de 30/11. Corrigindo-os (aba "1-Corrigir"), o consolidado volta a zero (efeito R$ {br(tot)}).',
 '• São 3 tipos de erro, todos já vistos na conciliação do banco – aqui fica claro que NÃO é preciso lançar de novo, só corrigir o lançamento existente:',
 '  1) 6 pagamentos feitos pela Filial lançados invertidos na Filial (D 2871 / C 2872): 13º 49.629,00, Ligga 1.350,00, Vivo 1.002,47 / 493,55 / 22,54, tarifa 1,95 → efeito 2 × 52.499,51 = 104.999,02;',
 '  2) 4 pagamentos da Filial com a 2872 no lugar da 2871 (rescisões do Felipe e do Antonio Sergio, dif. salário da Fernanda, 13º de 1.049,72) → 17.735,61;',
 '  3) 2 pagamentos da Matriz com a 2872 no lugar da 2871 (férias do Vinicius 3.332,00 e FGTS de 10/2026 19.453,69) → 22.785,69.',
 '• Fora da 2872, mas ligados a ela: o PIX de 23.500,00 de 15/10 não foi lançado em nenhuma empresa, e os PIX de 105.000,00 (19/10) e 25.000,00 (21/10) têm o par certo na 2872,',
 '  mas o débito da Matriz não foi para a 2871 (lanç. 152253 e 153118).',
 '• As planilhas de conciliação do Sicredi (Matriz e Filial) já trazem essas mesmas correções.']:
    ws.cell(r,1,l).font=Font(bold=(l=='CONCLUSÃO')); r+=1
widths(ws,[30,22,22,24])
w1=wb.create_sheet('1-Corrigir')
w1['A1']='Lançamentos da 2872 sem par (formam o saldo consolidado de R$ -145.520,32) e o que fazer'; w1['A1'].font=T
header(w1,3,['Data','Empresa','Lanç.','Histórico','Valor na 2872 (D − C)','Efeito da correção na 2872 consolidada','Como está','O que fazer','Efeito no banco','Corrigido? (Sim/Não)','Observação do cliente'])
r=4
for c in C+EXTRA:
    fill=G if c[6].startswith('Par do') else None
    put(w1,r,list(c)+['',''],fill,money_cols=(5,6)); w1.cell(r,10).fill=Y; w1.cell(r,11).fill=Y; r+=1
w1.cell(r,4,'TOTAL').font=Font(bold=True)
for col,v in ((5,round(sum(c[4] for c in C),2)),(6,tot)):
    x=w1.cell(r,col,v); x.number_format=money; x.font=Font(bold=True)
w1.cell(r+1,4,'Corrigidos:'); w1.cell(r+1,5,f'=COUNTIF(J4:J{r-1},"Sim")&" de {len(C)+len(EXTRA)}"')
widths(w1,[11,14,9,48,14,16,40,52,24,12,28])
w2=wb.create_sheet('2-Pares')
w2['A1']='Pares Matriz × Filial na 2872 que se anulam (corretos)'; w2['A1'].font=T
header(w2,3,['Data','Valor (Filial, D − C)','Lanç. Filial','Filial na 2871?','Lanç. Matriz','Matriz na 2871?','Tipo','Histórico'])
r=4
for f,m,_ in sorted(pairs,key=lambda p:(p[0]['data'][3:5],p[0]['data'][:2],p[0]['lanc'])):
    fb='Sim' if f['lanc'] in F else 'Não'; mb='Sim' if m['lanc'] in M else 'Não'
    if fb=='Sim' and mb=='Sim': tp='Transferência entre os bancos'
    elif fb=='Sim': tp='Pago/recebido pela Filial, registrado na Matriz'
    else: tp='Recebido pela Matriz, cliente da Filial'
    fill=None
    if m['lanc'] in (152253,153118): tp='Transferência – FALTA o débito na 2871 da Matriz'; fill=R
    put(w2,r,[f['data'],val(f),f['lanc'],fb,m['lanc'],mb,tp,f['obs']],fill,money_cols=(2,)); r+=1
widths(w2,[11,16,11,10,11,10,40,70])
w3=wb.create_sheet('3-Razão consolidado')
w3['A1']='Razão 2872 consolidado (empresa 1 = Matriz, 9 = Filial) – 09 a 11/2026'; w3['A1'].font=T
header(w3,3,['Data','Empresa','Lanç.','CC','Débito','Crédito','Saldo acumulado','Histórico','Situação'])
semL={x['lanc'] for x in sem}; r=4
for x in Z['recs']:
    st='Sem par – ver aba 1' if x['lanc'] in semL else 'OK (par)'
    put(w3,r,[x['data'],EMP[x['emp']],x['lanc'],x['cc'],x['deb'],x['cred'],x['saldo'],x['obs'],st],R if x['lanc'] in semL else None,money_cols=(5,6,7)); r+=1
widths(w3,[11,9,9,8,14,14,16,70,20])
wb.save(OUT); print(OUT,'efeito',tot,'linhas sem par',len(C))
