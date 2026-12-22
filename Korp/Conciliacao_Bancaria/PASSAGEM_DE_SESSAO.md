# KORP – Conciliação bancária 08 a 11/2026: passagem para a próxima sessão

Atualizado em 21/12/2026. Branch: `claude/magical-heisenberg-8j1dec`.

## 1. Empresas e contas

| | Matriz | Filial |
|---|---|---|
| CNPJ | 03.623.045/0001-00 | 03.623.045/0002-91 |
| Código no razão Korp | empresa 1 | empresa 9 |
| Sicredi (coop. 0737) | conta 70514-7 | conta 83185-9 |
| Itaú | ag. 3892 c/c 98804-3 (só Matriz) | — |

A DCK Serviços de T.I. (CNPJ 13.645.287/0001-59) é a empresa 2 no mesmo sistema Korp. Ela empresta dinheiro para a Korp.

Contas usadas:
- **2871** Banco Sicredi.
- **3029** Banco Itaú.
- **2872** Transferência de recursos: conta de ligação Matriz ↔ Filial. Cada operação gera um par de lançamentos (Matriz N−1, Filial N) com sinais opostos. O saldo consolidado deve ser zero.
- **3085** Empréstimo de Mútuo DCK: passivo da Korp, usado pelas duas empresas.
- **3086** Empréstimo DCK/KORP Intercompany: a receber, registrado **na DCK** (espelho da 3085).
- **CC318** transferências e empréstimos; **CC384** tarifas e cobrança; **CC320** administrativo.

No razão, débito é entrada e crédito é saída. No balancete, variação = C − D.

## 2. Entrega principal (usar esta)

**`Korp/Conciliacao_Bancaria/Conciliacao_Korp_Matriz_Filial_08-11_2026.xlsx`**

| Aba | O que tem |
|---|---|
| Resumo | Saldo do extrato × razão 2871 por mês, Matriz e Filial, antes e depois das correções (depois: zero em todos os meses) |
| A Lançar | 9 itens (L1–L9): só o que não existe no razão |
| Corrigir | 25 itens (C1–C25): já lançado, mas com conta, sinal, data ou empresa errada |
| Conciliação Matriz / Filial | Extrato × razão linha a linha de 08 a 11. Vermelho = item L/C. Amarelo = o razão desdobra o movimento, mas o total do dia confere |
| Empréstimo DCK | Recebimentos da DCK × 3085, e conferência Korp 3085 × DCK 3086 |
| Origem 14.286,42 | De onde vem a diferença Korp × DCK (2023–2024), item por item |

Ela é gerada por `scripts/build_unico.py dados saida.xlsx`. Os itens ficam na lista `I` do script, e o script confere que a diferença de 30/11 zera depois das correções.

As planilhas mais antigas (Sicredi Matriz/Filial 09–11, Itaú 3029, Análise 2872) continuam no repositório com o detalhe de cada assunto. A planilha única substitui todas.

## 3. Números

| Diferença razão − extrato | Ago | Set | Out | Nov |
|---|---|---|---|---|
| Matriz | 0,18 | 0,18 | −150.149,57 | −159.875,48 |
| Filial | 0,00 | −70.000,00 | −38.655,10 | −58.728,32 |

- Extrato em 30/11: Matriz 2.503,27; Filial 9.796,31.
- Razão 2871 em 30/11: Matriz −157.372,21; Filial −48.932,01 (iguais aos balancetes).
- Efeito das correções: Matriz L 23.491,75 + C 136.383,73 = 159.875,48. Filial L 111.462,95 + C −52.734,63 = 58.728,32.

## 4. Conclusões

**A lançar (lançamento novo):**
- PIX de 23.500,00 de 15/10, da Filial para a Matriz, não lançado em nenhuma das duas. Lançar o par na 2872 / 2871 com CC318.
- Tarifas não lançadas: Matriz 8,25 (13/10); Filial 17,55, 9,75 (08/10), 1,95 e 7,80 (15/10).
- Recebimentos da DCK que entraram no banco da Filial: 50.000,00 (06/11) e 85.000,00 (30/11). Lançar D 2871 / C 3085 na Filial.

**Corrigir. Os erros se repetem:**
- **Conta 2872 no lugar da 2871**, em pagamentos que saíram do banco da própria empresa:
  - Matriz: 153236 Vinicius 3.332,00; 154018 FGTS 19.453,69.
  - Filial: 153121 Felipe 7.807,85; 153555 Fernanda 607,81; 154025 Antonio 8.270,23; 154584 13º 1.049,72.
- **Saídas da Filial lançadas invertidas** (D 2871 / C 2872 em vez de D 2872 / C 2871): 153807 (1,95), 154054 Vivo (1.002,47), 154101 Ligga (1.350,00), 154552 (22,54), 154554 (493,55), 154564 13º (49.629,00). O lado da Matriz desses pares está certo.
- **Movimento do Itaú lançado na 2871 da Matriz**, que deve ir para a 3029: 154568 (0,18), 154569 (10,00), 154570/154572 (6,88 e estorno), 153999 Radiadores (821,29), 154573 (0,89). O 148845 (423,36) está na 3029, mas com data 01/09; o banco debitou em 31/08.
- **Lançamento sem contrapartida (Matriz):** 152253 (105.000,00, 19/10) e 153118 (25.000,00, 21/10) só têm o crédito na 2872. Falta o débito na 2871 (confirmado pela Rosangela em 22/12/2026).
- **Duplicidade na Filial:** a TED de 70.000,00 de 28/09 está lançada duas vezes (151418 CC320 e 153603). Excluir o 151418.
- **DCK:**
  - 154041 (30.000,00, 19/11) está com D e C na 2871. O crédito deve ir para a 3085.
  - 153641 (36.000,00, 10/11) tem o crédito na 3086, que é a conta da DCK. Deve ir para a 3085.
  - 153562 (50.000) e 154565 (85.000) foram lançados na Matriz com D e C na 2871. Excluir da Matriz; eles vão para a Filial (L8, L9).

**Conta 2872:** o consolidado era 0 em 01/09 e está em −145.520,32 em 30/11. A diferença é explicada por 18 lançamentos sem par, que são os mesmos erros acima. Com as correções, volta a zero. Detalhe em `Analise_2872_Transferencia_Recursos_09-11_2026.xlsx`.

**Itaú 3029:** o extrato está em 907,22 e a 3029 em 76,64. A diferença de 830,58 são os 6 lançamentos do Itaú que estão na 2871.

**Empréstimo DCK:**
- De 09 a 11/2026 a DCK mandou 691.000,00 e só 490.000,00 estão na 3085. Depois das correções, a 3085 vai para 1.358.271,90 (Matriz 308.390,72 e Filial 1.049.881,18).
- Na DCK (3086) faltam os lançamentos de 50.000 (06/11), 30.000 (19/11) e 85.000 (30/11).
- Depois disso fica **14.286,42** de diferença entre Korp e DCK. Ela já existia em 31/07/2026 (3085 = 667.271,90 × 3086 = 652.985,48).
- **Origem dos 14.286,42 (investigada em 21/12/2026, aba "Origem 14.286,42"):** vem de 2024 e de antes. Em 2025 e de 01 a 07/2026 as duas empresas lançaram os mesmos valores.
  - **Decisão da Rosangela em 21/12/2026: não ajustar.** Os anos anteriores estão fechados e certos. A diferença de 14.286,42 fica como está, e a conferência considera só o movimento de 2026, que bate (+716.000,00 nas duas empresas depois das correções). Os itens abaixo são só informativos. Os 18.709,90 não são juros de verdade: a DCK pagou o saldo que a Korp cobrava e lançou a sobra como despesa de juros.
  - +18.709,90 em 26/06/2024: a DCK pagou 101.467,05 à Korp e lançou 82.757,15 na 3085 e 18.709,90 em Juros e multas de mora (2704). A Korp lançou os 101.467,05 inteiros na 3086 (lanç. DCK 115989 × Korp 115990).
  - +3.014,52 em 31/01/2024: recebimento indevido da LAM Componentes creditado na 3086 só na DCK (lanç. 111562).
  - +1.377,28 de 09/02 a 08/03/2024: créditos na 3085 só na DCK (lanç. 111371, 117974, 117983 e 117984).
  - −8.815,28 já em 31/12/2023: Korp 3086 = 90.195,15 D × DCK 3085 = 81.379,87 C. Para abrir, precisa do razão de 2023 (a 3086 foi criada em 27/04/2023). Não há ECD de 2023 no Drive.
  - Dados: `dados/mutuo_dck/3085_3086_ECD_2024.txt`, extraído dos SPED ECD 2024 do Drive com `scripts/ecd_contas.py`.

**Informativos:**
- A Kondustec pagou o boleto 762/1 (1.079,89) duas vezes na Filial, em 04/08 e 21/08. Banco e razão estão de acordo; pode ser pagamento em duplicidade do cliente.
- As devoluções de pagamento indevido da DCK em 08/2026 (289,99, 343,99 e 240,00) estão certas.

## 5. Próximos passos sugeridos

1. ~~Investigar os 14.286,42~~ (feito; ver 4). Decisão: sem ajuste, porque é de anos anteriores. Nada pendente nesse item.
2. Quando a Korp fizer as correções, conferir de novo o razão 2871 das duas empresas e as contas 2872, 3029 e 3085 (as abas têm a coluna "Feito?").
3. Outras contas do balancete de 11/2026 (arquivos `Analise_Matriz_11.26.xls` e `Analise_Filial_11.26.xls`; na verdade são xlsx).

## 6. Dados e scripts (para não refazer OCR)

- `dados/`: dados já lidos e conferidos pela cadeia de saldos.
  - `bank.pkl`: extratos Sicredi 09–11. As chaves vão de MTZ_09 a FIL_11, cada uma com `{ini, recs:[data, desc, doc, valor, saldo]}`.
  - `raz_mtz.pkl` e `raz_fil.pkl`: razão 2871 de 09–11.
  - `raz_2872c.pkl` e `pares2872.pkl`: conta 2872 consolidada e os pares.
  - `transf.pkl`: transferências.
  - `ago/`: extrato e razão de agosto das duas empresas.
- Os extratos Sicredi de 09–11 são PDF só com imagem e foram lidos com OCR (`scripts/ocr.py`, rapidocr). Os de 08 e os do Itaú têm texto (`pdftotext -layout` + `parse_ext_txt.py`). Os razões têm texto (`parse_raz.py arquivo.txt 2871 saida.pkl`).
- Para ver uma planilha: `python3 scripts/dump.py arquivo.xlsx`.
- Mais detalhes em `scripts/LEIAME.md`.

## 7. DCK (empresa 2) – Sicredi 92693-0 × razão 2871 – 02 a 11/2026 (feito em 21/12/2026)

**Entrega:** `DCK/Conciliacao_DCK_Sicredi_02-11_2026.xlsx`, com as abas Resumo, A Lançar (L1–L4), Corrigir (C1–C23), Conciliação DCK (linha a linha) e Envios à Korp. Ela é gerada por `scripts/build_dck.py DCK/dados saida.xlsx`, e o script confere que a diferença zera em todos os meses.

- **Dados:** os extratos 02–09 têm texto (`parse_ext_txt.py`); os de 10 e 11 são imagem e foram lidos por OCR (`parse_ext_dck.py`); o razão foi lido com `parse_raz_dck.py`. Todos fecham a cadeia de saldos, e os `.pkl` estão em `DCK/dados/`.
- **01/2026:** o arquivo enviado como 01.26 é de **janeiro de 2025**. O razão fecha janeiro igual ao saldo inicial de fevereiro (246.421,40), mas falta o extrato certo para conferir linha a linha.
- **De 02 a 05/2026 bate.** A diferença em 30/11 é de 1.569.207,64 (razão maior que o banco), explicada assim:
  - transferências Sicredi → Itaú da DCK lançadas com D e C na 2871: 1.350.500,00 (o débito tem de ir para a conta do Itaú);
  - rendimento, IRRF e IOF da aplicação Itaú lançados na 2871: 20.815,65;
  - 10 boletos recebidos no Itaú em 10–11/2026 e as tarifas de 6,88, lançados na 2871: 32.868,03;
  - 3 empréstimos à Korp sem lançamento (165.000,00) e 1 tarifa de 3,96;
  - o boleto teste de 10,00 com sinal invertido (20,00);
  - a Vertrau com a data um dia depois (sem efeito no saldo).
- **Envios à Korp em 2026:** 716.000,00 líquidos, iguais aos da Korp. Estão no razão da DCK 551.000,00. Faltam 50.000 (06/11, Filial), 30.000 (19/11, Matriz) e 85.000 (30/11, Filial).
- **A confirmar com a Rosangela** (aba Envios à Korp, em amarelo):
  - 14/05: 100,00 lançados como limpeza, mas o PIX foi para a Korp Filial;
  - 20/05: PIS 2.886,03 e COFINS 13.320,14 lançados como DARF, mas o PIX foi para a Korp Filial;
  - 17/06 (400,00) e 20/07 (1.250,00): lançados como boletos de clientes, mas o dinheiro veio da Korp Matriz.
- **Falta:** extrato do Itaú da DCK (corrente e aplicação) de 06 a 11/2026, os códigos dessas contas e o extrato Sicredi de 01/2026.

## Reconferência com os razões 2871 de 22/12/2026 (Drive, 2871_Matriz.pdf e 2871_Filial.pdf)

Dados em `dados/raz_mtz_2212.pkl` e `raz_fil_2212.pkl` (08 a 11/2026, cadeia de saldos sem quebras).

- **Matriz:** razão = extrato no fim de 08, 09, 10 e 11 (30/11: 2.503,27).
- **Filial:** 08 bate; 09 −0,01; 10 +46.999,99; 11 +55.270,22. Três acertos zeram:
  1. 151418 (28/09): sobrou 0,01 no crédito → excluir.
  2. 155644 (15/10, 23.500,00, PIX para a Matriz): lançado como débito na 2871 → D 2872 / C 2871.
  3. 154025 (19/11, 8.270,23, rescisão Antonio Sergio, item C19): ainda não está na 2871 → crédito na 2871.
- Matriz: 153562 e 154565 ficaram com D e C de 0,01 (efeito zero) → excluir.
- Não verificável só com a 2871: 2872, 3029, 3085, C2 (data do 148845) e C12 (153641, 3086 → 3085).
- A Rosangela não tem permissão para excluir no sistema Korp: deixa o lançamento com 0,01. Para zerar o efeito, débito e crédito têm de ser a 2871. No 151418 (Filial), trocar o débito para 2871.

**22/12/2026, razão corrigido da Filial:** Matriz e Filial com razão 2871 = extrato no fim de 08, 09, 10 e 11/2026 e em todos os dias. Conciliação da 2871 concluída. Falta conferir 2872, 3029 e 3085 (pedir os razões).

## Razões 2872, 3029, 3085 e 3086 de 22/12/2026 (08 a 11/2026)

- **2872:** zero em todos os dias, pares Matriz × Filial batendo. OK.
- **3029:** 76,82 (31/08), 86,82 (31/10), 907,22 (30/11) = extrato Itaú. OK (C1, C2, C5, C6, C8, C9 feitos).
- **3085:** 1.322.271,90; falta 36.000,00 (lanç. 153641 de 10/11, Matriz: crédito trocar de 3086 para 3085). Com ele, 1.358.271,90.
- **3086 (DCK):** 1.178.985,48; faltam 50.000,00 (06/11), 30.000,00 (19/11) e 85.000,00 (30/11): D 3086 / C 2871 da DCK. Depois disso, 3085 − 3086 = 14.286,42 (saldo antigo, não ajustar).
