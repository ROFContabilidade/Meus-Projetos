#!/usr/bin/env python3
"""Fator R do Simples Nacional - cálculo pela regra vigente em cada período de apuração (PA).

Uso:
  python3 fator_r.py --receitas receitas.csv --folhas folhas.csv --mes 2027-01 [--inicio 2026-10]
  python3 fator_r.py --simular --receita-mensal 8000 [--folha-mensal 2240] [--ano 2027]

CSV: "AAAA-MM;valor" por linha (vírgula decimal aceita). Folha = pago no mês (remunerações + pró-labore
+ CPP e FGTS recolhidos), sem lucros e aluguéis (LC 123, art. 18, §§ 24 a 26).

Regras:
  PA até 12/2026: FS12 e RBT12 = 12 meses anteriores ao PA (LC 123, art. 18, §5º-K; Res. CGSN 140, art. 26).
  PA a partir de 01/2027: 12 meses antecedentes ao MÊS ANTERIOR ao PA
      (Res. CGSN 140, arts. 21, II, "a", e 26, I e II, redação da Res. CGSN 190/2026).
  Início de atividade 2027+: 1º e 2º mês -> 1ª faixa e fator r = 0,28 (art. 22, §2º, I; art. 26, §6º);
      3º ao 13º mês -> média dos meses antecedentes ao mês anterior x 12 (art. 22, §2º, II; art. 26, §4º).
  Início de atividade até 2026: média dos meses anteriores x 12; no 1º mês, o próprio mês x 12 (LC 123, art. 18, §2º).
Tabelas: Anexos III e V da Res. CGSN 140 (Res. CGSN 196/2026, art. 3º para 2027 em diante).
"""
import argparse
import csv
import sys

BASE_III = [(180000, .06, 0), (360000, .112, 9360), (720000, .135, 17640),
            (1800000, .16, 35640), (3600000, .21, 125640), (4800000, .33, 648000)]
BASE_V = [(180000, .155, 0), (360000, .18, 4500), (720000, .195, 9900),
          (1800000, .205, 17100), (3600000, .23, 62100), (4800000, .305, 540000)]
LIMITE = 0.28


def tabelas(ano):
    """6ª faixa 2027-2028: III 32,90% e V 30,40% (Res. CGSN 196/2026)."""
    t3, t5 = list(BASE_III), list(BASE_V)
    if ano in (2027, 2028):
        t3[5] = (4800000, .329, 648000)
        t5[5] = (4800000, .304, 540000)
    return t3, t5


def num(s):
    s = str(s).strip().replace('R$', '').replace(' ', '')
    if ',' in s:
        s = s.replace('.', '').replace(',', '.')
    return float(s)


def ler(caminho):
    dados = {}
    with open(caminho, encoding='utf-8-sig') as f:
        for linha in csv.reader(f, delimiter=';'):
            if len(linha) < 2 or not linha[0].strip()[:4].isdigit():
                continue
            dados[linha[0].strip()[:7]] = num(linha[1])
    return dados


def desloca(m, n):
    a, mm = int(m[:4]), int(m[5:7]) - n
    while mm <= 0:
        a, mm = a - 1, mm + 12
    while mm > 12:
        a, mm = a + 1, mm - 12
    return f'{a:04d}-{mm:02d}'


def meses_entre(ini, fim):
    return (int(fim[:4]) - int(ini[:4])) * 12 + int(fim[5:7]) - int(ini[5:7])


def aliquota(tabela, rbt12):
    if rbt12 <= 0:
        return tabela[0][1]
    for lim, nom, pd in tabela:
        if rbt12 <= lim:
            return (rbt12 * nom - pd) / rbt12
    return None


def brl(v):
    return 'R$ ' + f'{v:,.2f}'.replace(',', 'X').replace('.', ',').replace('X', '.')


def relatorio(ano, rbt12, fs12, receita_mes, r=None, primeira_faixa=False):
    t3, t5 = tabelas(ano)
    if r is None:
        r = fs12 / rbt12 if rbt12 else 0
    a3 = t3[0][1] if primeira_faixa else aliquota(t3, rbt12)
    a5 = t5[0][1] if primeira_faixa else aliquota(t5, rbt12)
    if a3 is None:
        print('RBT12 acima de R$ 4.800.000,00 - excesso de limite (LC 123, art. 3º, II).')
        return
    anexo = 'III' if r >= LIMITE - 1e-9 else 'V'
    print(f'RBT12 (alíquota):      {brl(rbt12)}' + ('  [1ª faixa por início de atividade]' if primeira_faixa else ''))
    print(f'FS12 (folha):          {brl(fs12)}')
    print(f'Fator r:               {r:.4f} ({r:.2%})  -> Anexo {anexo} (se a atividade for do §5º-I, §5º-B XVI/XVIII-XXI ou §5º-D)')
    print(f'Alíq. efetiva Anexo III: {a3:.4%}  DAS: {brl(receita_mes * a3)}')
    print(f'Alíq. efetiva Anexo V:   {a5:.4%}  DAS: {brl(receita_mes * a5)}')
    print(f'Diferença mensal V - III: {brl(receita_mes * (a5 - a3))}')
    falta = LIMITE * rbt12 - fs12
    if falta > 0.005 and not primeira_faixa:
        print(f'ALERTA: faltam {brl(falta)} de folha na janela para r = 0,28.')
    elif r < 0.30 and not primeira_faixa:
        print('ALERTA: r entre 0,28 e 0,30 - margem pequena.')
    if not primeira_faixa:
        print(f'Pró-labore mínimo (sem outra folha, sem encargos): {brl(LIMITE * rbt12 / 12)} por mês')
    if ano >= 2027:
        print('Janela 2027+: o pró-labore precisa estar PAGO até o mês PA-2 para contar no PA.')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--receitas')
    p.add_argument('--folhas')
    p.add_argument('--mes', help='período de apuração AAAA-MM')
    p.add_argument('--inicio', help='mês de início de atividade (inscrição no CNPJ) AAAA-MM')
    p.add_argument('--simular', action='store_true')
    p.add_argument('--receita-mensal', type=float)
    p.add_argument('--folha-mensal', type=float, default=0.0)
    p.add_argument('--ano', type=int, default=2027)
    a = p.parse_args()

    if a.simular:
        if not a.receita_mensal:
            sys.exit('Informe --receita-mensal')
        print(f'Simulação em regime estável (ano {a.ano}).')
        relatorio(a.ano, a.receita_mensal * 12, a.folha_mensal * 12, a.receita_mensal)
        return

    if not (a.receitas and a.folhas and a.mes):
        sys.exit('Informe --receitas, --folhas e --mes (ou use --simular)')
    rec, fol = ler(a.receitas), ler(a.folhas)
    pa, ano = a.mes, int(a.mes[:4])
    nova = ano >= 2027
    salto = 2 if nova else 1  # 2027+: começa no mês anterior ao mês anterior
    janela = [desloca(pa, salto + i) for i in range(12)]
    regra = ('Res. CGSN 140, arts. 21 e 26 (red. Res. CGSN 190/2026): 12 meses antecedentes ao mês anterior ao PA'
             if nova else 'LC 123, art. 18, §5º-K: 12 meses anteriores ao PA')
    print(f'PA {pa} - regra: {regra}')
    print(f'Janela: {janela[-1]} a {janela[0]}')
    receita_mes = rec.get(pa, 0)

    if a.inicio:
        n_ativ = meses_entre(a.inicio, pa) + 1  # 1 = mês de início
        if nova and n_ativ <= 2:
            print(f'{n_ativ}º mês de atividade: 1ª faixa (art. 22, §2º, I) e fator r = 0,28 (art. 26, §6º).')
            relatorio(ano, 0, 0, receita_mes, r=0.28, primeira_faixa=True)
            return
        if n_ativ < 14:
            validos = [m for m in janela if meses_entre(a.inicio, m) >= 0]
            if not validos:
                # regra até 2026: 1º mês usa o próprio mês x 12
                print('1º mês de atividade (regra até 2026): receita e folha do próprio mês x 12.')
                relatorio(ano, receita_mes * 12, fol.get(pa, 0) * 12, receita_mes)
                return
            n = len(validos)
            rbt = sum(rec.get(m, 0) for m in validos) / n * 12
            fs = sum(fol.get(m, 0) for m in validos) / n * 12
            print(f'{n_ativ}º mês de atividade: média de {n} mês(es) x 12 '
                  f'({"art. 22, §2º, II e art. 26, §4º" if nova else "LC 123, art. 18, §2º"}).')
            relatorio(ano, rbt, fs, receita_mes)
            return

    faltando = [m for m in janela if m not in rec]
    if faltando:
        print(f'ATENÇÃO: sem receita informada para {", ".join(sorted(faltando))} (considerado zero). '
              'Se a empresa é nova, informe --inicio.')
    rbt = sum(rec.get(m, 0) for m in janela)
    fs = sum(fol.get(m, 0) for m in janela)
    relatorio(ano, rbt, fs, receita_mes)


if __name__ == '__main__':
    main()
