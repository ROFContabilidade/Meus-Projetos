"""Planilha de retiradas do sócio em linguagem simples (para leigo).

Uso: python planilha_retiradas_lz.py empresa.json saida.xlsx "08/2026=TXT_08" "09/2026=TXT_09" ...
Lê os TXTs Domínio do mês (contas 188 pró-labore a pagar e 526 sócio contra banco 8) e o pró-labore
de cada mês em empresa.json (socios[0].pro_labore). Abas: "Resumo" (um mês por linha, com explicação)
e "Cada PIX" (cada transferência explicada em palavras).
"""
import json, sys
from decimal import Decimal as D
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

emp = json.load(open(sys.argv[1], encoding='utf-8')); soc = emp['socios'][0]
PL = soc.get('pro_labore', {}); nome = soc['nome'].title()
meses = [a.split('=', 1) for a in sys.argv[3:]]

def ler(txt):
    for l in open(txt, encoding='utf-8'):
        p = l.strip().split('|')
        if len(p) > 6 and p[1] == '6100':
            yield p[2], p[3], p[4], D(p[5].replace('.', '').replace(',', '.')), p[7]

def ant(m):
    mm, aa = map(int, m.split('/')); mm -= 1
    if mm == 0: mm, aa = 12, aa - 1
    return f'{mm:02d}/{aa}'

res, det, acum, pagos = [], [], D(0), D(0)
chave = lambda m: m[3:] + m[:2]
for mes, txt in meses:
    saiu = dev = pago = alem = D(0)
    for d, deb, cre, v, h in ler(txt):
        if deb == '188' and cre == '8':
            saiu += v; pago += v
            det.append((d, 'Empresa → ' + nome, float(v), 'Pagamento de pró-labore (salário de sócio) que estava em aberto'))
        elif deb == '526' and cre == '8':
            saiu += v; alem += v
            det.append((d, 'Empresa → ' + nome, float(v), 'Retirada além do pró-labore: fica como adiantamento, a acertar com lucros'))
        elif deb == '8' and cre == '526':
            dev += v; alem -= v
            det.append((d, nome + ' → Empresa', float(v), 'Devolução: o sócio colocou dinheiro de volta na empresa'))
    acum += alem; pagos += pago
    prov = sum(D(str(v['liquido'])) for k, v in PL.items() if chave(k) <= chave(mes))
    p = PL.get(mes)
    res.append([mes,
                float(p['bruto']) if p else 'aguardando folha', float(p['inss']) if p else '-',
                float(p['liquido']) if p else '-', float(saiu), float(dev), float(pago), float(alem), float(acum), float(prov - pagos)])

wb = Workbook(); ws = wb.active; ws.title = 'Resumo'
az = PatternFill('solid', fgColor='1F4E78'); cz = PatternFill('solid', fgColor='F2F2F2')
b = Side(style='thin', color='BFBFBF'); bd = Border(left=b, right=b, top=b, bottom=b)
moeda = '"R$" #,##0.00;[Red]-"R$" #,##0.00'
ws['A1'] = f'Retiradas do sócio {nome} - {emp["razao_social"]}'; ws['A1'].font = Font(bold=True, size=14)
ws['A2'] = 'Valores conforme extrato bancário da empresa. Pró-labore = "salário" do sócio; é pago no mês seguinte.'
cab = ['Mês', 'Pró-labore do mês (bruto)', 'INSS descontado (11%)', 'Pró-labore líquido (o que ele tem direito)',
       'Total que saiu da empresa para o sócio', 'Devolvido pelo sócio', 'Desse total, pagamento de pró-labore em aberto',
       'Retirado além do pró-labore no mês', 'Saldo acumulado retirado além do pró-labore', 'Pró-labore ainda a pagar ao sócio (fim do mês)']
ws.append([]); ws.append(cab)
for c in ws[4]:
    c.font = Font(bold=True, color='FFFFFF'); c.fill = az; c.alignment = Alignment(wrap_text=True, vertical='center'); c.border = bd
for r in res: ws.append(r)
tot = ['TOTAL', '', '', '', sum(r[4] for r in res), sum(r[5] for r in res), sum(r[6] for r in res), sum(r[7] for r in res), res[-1][8] if res else 0, res[-1][9] if res else 0]
ws.append(tot)
for row in ws.iter_rows(min_row=5, max_row=ws.max_row):
    for c in row:
        c.border = bd
        if isinstance(c.value, float): c.number_format = moeda
for c in ws[ws.max_row]: c.font = Font(bold=True); c.fill = cz
ws.row_dimensions[4].height = 62
for col, w in zip('ABCDEFGHIJ', [11, 15, 14, 18, 18, 14, 22, 18, 20, 20]): ws.column_dimensions[col].width = w
n = ws.max_row + 2
txt = ['COMO LER:',
       f'• O pró-labore de um mês é pago no mês seguinte (ex.: o de {meses[0][0]} sai no começo do mês seguinte).',
       '• Primeiro se paga todo o pró-labore que está em aberto; só o que passar disso é retirada.',
       '• "Retirado além do pró-labore" é dinheiro que o sócio tirou a mais. Não é despesa da empresa:',
       '  fica registrado como adiantamento ao sócio e, no fechamento do ano, é acertado com a distribuição de lucros.',
       '• Devoluções do sócio diminuem esse saldo.',
       '• "Pró-labore ainda a pagar" é o que a empresa deve ao sócio de salário; no mês seguinte é pago antes de qualquer retirada.',
       f'• Saldo a acertar até agora: R$ {res[-1][8]:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.') if res else '']
for i, t in enumerate(txt): ws.cell(n + i, 1, t).font = Font(bold=(i in (0, len(txt) - 1)))

w2 = wb.create_sheet('Cada PIX'); w2.append(['Data', 'De → Para', 'Valor', 'O que significa'])
for c in w2[1]: c.font = Font(bold=True, color='FFFFFF'); c.fill = az; c.border = bd
for r in det: w2.append(list(r))
for row in w2.iter_rows(min_row=2):
    for c in row: c.border = bd
    row[2].number_format = moeda
for col, w in zip('ABCD', [12, 30, 14, 75]): w2.column_dimensions[col].width = w
wb.save(sys.argv[2]); print('OK', sys.argv[2]); [print(r) for r in res]
