# Pérola By Look (49): reprocessamento dos bancos, 01 a 10/2026

## Arquivos
- `PEROLA_49_01_JANEIRO_2026.txt` … `PEROLA_49_11_NOVEMBRO_2026.txt`: um TXT por mês, PagBank (8) e Itaú (9) juntos, em ordem de data. Layout Domínio, ANSI, CRLF.
- `PEROLA_49_Reprocessamento_01-11_2026.xlsx`: resumo por conta e mês · todos os movimentos com a classificação · **controle da 506 por NF** · 470 e 362 por favorecido.

## Antes de importar 01 a 06
1. No Domínio, **excluir os lançamentos de 01/01 a 30/06/2026 que movimentam as contas 8 e 9** (os lotes importados dos extratos). São 1.211 movimentos; os totais estão no razão de 23/10.
2. **Manter** o lançamento **D 576 / C 551 de 9.867,19 (30/06, "RETIRADA DE SÓCIO")**. Ele já foi informado na EFD-Reinf (R-4010) e não será alterado (decisão Rosangela, 24/11/2026). O TXT de junho reproduz a mesma composição na 551: 9.188,33 (09/06, PagBank) + 678,86 (29/06, Itaú, no lote com 821,14 na 188). O PIX de 10.000,00 de 08/06 fica na 188, como já estava.
3. **Não excluir** os lançamentos que vêm da integração fiscal (NF de entrada D 55/366/359 C 506), nem os da folha e do Simples. Eles continuam valendo.
4. Outubro: a aplicação automática do Itaú (13 linhas) está na **conta 11** (1.1.1.03.001), que fica zerada depois do reprocessamento. Renomear a conta 11 no Domínio para "APLICAÇÃO AUTOMÁTICA ITAÚ". Saldo em 31/10: 882,33.

## Conferência (script `ferramentas/valida.py`)
- Os extratos de 01 a 06 foram lidos dos PDFs originais. Os 12 meses-banco batem com o razão em quantidade, débitos e créditos.
- Saldos de fim de mês gerados pelos TXT = saldos dos extratos, todos os meses. 31/10: PagBank 5.869,96 · Itaú 1,00 (+ 882,33 na aplicação automática).
- CDB PagBank (48): 22.666,55 → 6.756,55 em 31/10, igual ao saldo líquido informado pela cliente. Rendimentos lançados: 3.278,33.
- Nenhum lote desbalanceado.

## Regras aplicadas (decisões em `../decisoes.md`)
- Pagamento a fornecedor com NF: D 506 até o saldo em aberto da nota (casamento pelo CNPJ ou nome, valor exato primeiro, depois a nota mais antiga). O excedente vai para a **470**.
- PJ sem NF: CNAE consultado na Receita. Vestuário, cosméticos ou bijuteria → 470. Confeitaria → 521. Agência de viagens (excursão) → 312. Intermediador de pagamento → 493. Etiquetas → 58. Apoio administrativo → 359.
- PF sem NF, fora da folha, que não é a sócia → 362, **inclusive a família da sócia**. Depósito de PF que recebeu pela 362 (Arlete, família) → estorno a crédito da 362 até o total já pago; o excesso → 504.
- Retirada da sócia: **somente PIX para o CPF 028.077.919-48**.
- Notas sem pagamento em banco: ficam abertas na 506. Pagamento em duplicidade (Pareschi): segundo pagamento na 506.
- Sócia: 188 até zerar o pró-labore líquido acumulado; o excesso → 551. **Exceção, junho:** mantida a divisão original, que compõe os lucros de 9.867,19 informados na EFD-Reinf.
- DARF → 191 · SEFAZ → 512 · DAS → 479 (o de 08/2025 em lote: 185,12 + multa 37,02 na 352 + juros 8,42 na 372).
- Senff: a comissão é descontada do repasse → D 506 / C 504.
- Transferências entre PagBank e Itaú: um único lançamento (D banco que recebe / C banco que paga).

## Novembro/2026
- Saldos em 30/11: PagBank 621,58 · Itaú 1,00 + aplicação automática (conta 11) 67,07 · CDB PagBank (48) 6.811,28 (rendimento 54,73, conforme print). Todos conferem.
- DAS 10/2026 (48,58) pago em 18/11. DARF do INSS comp. 10 pago em 16/11. **DAS 09/2026 (56,73) continua em aberto.**
- Aluguel: 04/11 (vencimento 05/11) e 30/11 (vencimento 05/12, antecipado com desconto, igual a 30/09).
- Notas de 11 em aberto na 506: Dalant 27331 (1.405,80), Victtoria 22422 (1.385,00), Telefônica 947995 (15,00), Sul América 121585 (1.273,47) e 123323 (90,39). Michael Fashion 336 (1.500,00, vencimento 08/11) **continua sem escrituração e sem pagamento**.
- ICMS antecipado de 11 (110,80, Victtoria): guia emitida em 15/12; o pagamento entra em dezembro (D 512).
