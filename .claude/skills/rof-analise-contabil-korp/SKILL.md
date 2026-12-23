---
name: "rof-analise-contabil-korp"
description: "Análise contábil Korp. KORP INFORMÁTICA (Matriz CNPJ 03.623.045/0001-00 e Filial 03.623.045/0002-91) e DCK SERVIÇOS DE T.I. (CNPJ 13.645.287/0001-59), que estão no mesmo sistema Korp (empresas 1, 9 e 2): conciliação bancária Sicredi/Itaú × razão 2871/3029, conta de ligação 2872 Matriz↔Filial, mútuo DCK (3085 na Korp × 3086 na DCK) e a planilha do que lançar e corrigir, com nº do lançamento e débito/crédito separados. Usar quando mencionarem análise contábil Korp, conciliação da Korp, DCK, conta 2871, 2872, 3085, 3086, empréstimo da DCK ou 'o que lançar e corrigir' da Korp. A folha da Korp fica na skill rof-contabilidade-folha-korp."
---

# ROF Contabilidade: análise contábil Korp (Matriz, Filial e DCK)

Atenção: esta **DCK** é a DCK SERVIÇOS DE T.I. LTDA (empresa 2 no sistema Korp). Não confundir com a D C GRUP DUNK'S (empresa 7 no Domínio, skill rof-contabilidade-dck).

## COMO FAZER O MÊS (Korp e DCK)

1. **Pedir:** balancete do mês e de 01/01 até o fim do mês (marcar "Desconsiderar Zeramento", período fechado no sistema), Diário do mês, extratos (bancos e aplicação) relatório de serviços e o **razão de cada conta de banco e aplicação**. Korp: Matriz, Filial e Consolidado. DCK: só a DCK.
2. **Rodar** os passos 1 a 7 de `scripts/roteiro/` (ver `ROTEIRO.md`). O passo 7 compara **todos** os extratos (corrente e aplicação, Sicredi e Itaú) com o razão de cada conta; é obrigatório.
3. **Analisar** o que o script não decide: conciliação bancária, conta de despesa de cada nota, pagamentos sem nota (adiantamento, não mandar lançar), adições e exclusões (Korp).
4. **Corrigir** sem excluir: valor 0,01 com D e C na mesma conta, e anotar na lista de 1 centavo.
5. **Entregar:** DRE explicada (PDF) e Excel com DRE e balancetes, só do mês, para `KORP\Balancetes`. A DRE no formato do cliente é uso interno, para vincular contas (aba "Vincular contas").

**Aplicação financeira:** o saldo contábil tem de bater com o "Saldo Bruto" do extrato. IRRF só se lança quando aparecer no "Resumo da Movimentação" (come-cotas); a "Provisão IRRF" da "Posição para Saque" não se lança. Caso real: 148144, IR de 15% sobre o rendimento (452,90) lançado em 08/2026 contra a 2230.

**DCK, o que muda:** empresa única (`config_dck_modelo.json`), Lucro Presumido (sem suspensão). Começar pelas pendências da seção 7 e pelo lançamento 154530 (27/11), com 44,80 a mais no crédito.

## 1. Empresas, bancos e contas

| | Korp Matriz | Korp Filial | DCK |
|---|---|---|---|
| CNPJ | 03.623.045/0001-00 | 03.623.045/0002-91 | 13.645.287/0001-59 |
| Empresa no razão Korp | 1 | 9 | 2 |
| Sicredi (coop. 0737) | c/c 70514-7 | c/c 83185-9 | c/c 92693-0 |
| Itaú | ag. 3892 c/c 98804-3 (conta 3029) | — | conta corrente + aplicação (o extrato ainda não foi enviado; códigos das contas a confirmar) |

Contas do plano Korp:
- **2871** Banco Sicredi (cada empresa tem a sua).
- **3029** Banco Itaú (Korp Matriz).
- **2872** Transferência de recursos: conta de ligação Matriz ↔ Filial. Cada operação gera um par (Matriz e Filial) com sinais opostos. O consolidado tem de ser zero.
- **3085** Empréstimo de Mútuo DCK: passivo da Korp (Matriz e Filial usam a mesma conta).
- **3086** Empréstimo DCK/KORP Intercompany: a receber, registrado **na DCK** (espelho da 3085).
- Centros de custo: **CC318** transferências, empréstimos e aplicações; **CC384** tarifas e cobrança; **CC320** administrativo.

Convenções:
- No razão, débito é entrada no banco e crédito é saída. No balancete, variação = C − D.
- A diferença é sempre **razão − extrato**. Positivo: o razão mostra mais dinheiro do que o banco tem.
- O DCK do extrato aparece às vezes como "INCORE INFORMATICA" (mesmo CNPJ 13.645.287/0001-59).

## 2. Como fazer a conciliação

1. **Extratos Sicredi:**
   - Se tiverem texto: `pdftotext -layout` e depois `scripts/parse_ext_txt.py extrato.txt saida.pkl`.
   - Se forem só imagem (aconteceu com Korp 09–11 e DCK 10–11): `pdftoppm -r 200 -png`, depois `scripts/ocr.py "img/*.png" ocr.json` (precisa de `pip install rapidocr-onnxruntime`) e depois `scripts/parse_ext.py` (ou `parse_ext_dck.py`).
   - **A cadeia de saldos tem de fechar (0 quebras)**. Se não fechar, a leitura está errada.
   - **Conferir o período no cabeçalho do extrato.** Em 12/2026 o arquivo "EXTRATO_DCK_CC_01.26" era de 01/2025.
2. **Razão:** `pdftotext -layout` e depois `scripts/parse_raz.py razao.txt '2871 - Banco' saida.pkl`. Para a DCK use `parse_raz_dck.py`, que aceita o cabeçalho da DCK e mostra os meses de 01 a 11. A cadeia de saldo do razão também tem de fechar.
3. **Comparar:**
   - Primeiro o saldo final de cada mês: extrato × razão.
   - Depois os dias com diferença: `match.py` / `porDia.py`.
   - Depois o detalhe do dia: `dia.py` / `dia_dck.py`. LIQ.COBRANCA SIMPLES no banco vira vários boletos no razão; se o total do dia bate, está certo.
4. **Classificar cada diferença** em **A Lançar** (não existe no razão) ou **Corrigir** (existe, mas com conta, sinal, data ou empresa errada). Anotar o **efeito no saldo da 2871** e conferir que a soma dos efeitos zera a diferença de cada mês. Os scripts `build_*.py` fazem essa conferência com `assert`.
5. **Mútuo DCK:** cruzar cada PIX/TED da DCK para a Korp (extrato da DCK) com a entrada no extrato da Korp. O CNPJ mostra se foi para a Matriz ou para a Filial. Depois conferir a 3085 da Korp com a 3086 da DCK.
6. Antes de pedir DARF, guia ou comprovante à Rosangela, **procurar no Drive**.

## 3. Entregas (formato que a Rosangela aprovou)

- **Planilha completa Korp:** `Korp/Conciliacao_Bancaria/Conciliacao_Korp_Matriz_Filial_08-11_2026.xlsx`, gerada por `build_unico.py dados saida.xlsx`. Abas: Resumo, A Lançar, Corrigir, Conciliação Matriz, Conciliação Filial, Empréstimo DCK, Origem 14.286,42.
- **Planilha do que fazer (a que a Rosangela usa):** `Korp/Conciliacao_Bancaria/Korp_Lancar_e_Corrigir_Matriz_Filial_08-11_2026.xlsx`, gerada por `build_acoes_korp.py <planilha completa> saida.xlsx`.
  - **Uma aba por empresa** (Matriz, Filial), cada uma com "1. A Lançar" e "2. Corrigir".
  - **Colunas separadas** (pedido de 22/12/2026, "tava muito misturado"): Ref. | Data | **Nº lanç.** (sozinho, em negrito) | Movimento no extrato | **Valor** | **Hoje Débito** | **Hoje Crédito** (fundo vermelho) | **Deve ficar Débito** | **Deve ficar Crédito** (fundo verde) | CC | **O que fazer** (curto) | Efeito no saldo da 2871 | Feito? (Sim/Não) | Observação.
  - "O que fazer" usa só estas ações: Lançar, Trocar conta do débito, Trocar conta do crédito, Inverter D e C, Completar o débito, Excluir, Trocar a data.
  - Um lançamento por linha: se o item tem dois números (ex.: tarifa e estorno), são duas linhas com a mesma Ref.
  - A conta que não muda vai entre parênteses, como "(férias)" ou "(FGTS)".
- **Planilha DCK:** `Korp/Conciliacao_Bancaria/DCK/Conciliacao_DCK_Sicredi_02-11_2026.xlsx`, gerada por `build_dck.py DCK/dados saida.xlsx`. Abas: Resumo, A Lançar, Corrigir, Conciliação DCK, Envios à Korp.
- Valores já calculados (o visualizador não calcula fórmula). Fazer commit e push, e enviar o arquivo com SendUserFile.
- Dados já lidos ficam em `Korp/Conciliacao_Bancaria/dados/*.pkl` e `DCK/dados/*.pkl`, para não refazer o OCR.

## 4. Erros que se repetem na Korp (procurar primeiro)

- **2872 no lugar da 2871** em pagamentos que saíram do banco da própria empresa (salário, férias, rescisão, FGTS, 13º).
- **Saídas da Filial lançadas invertidas:** D 2871 / C 2872 em vez de D 2872 / C 2871 (tarifas, Vivo, Ligga, folha de 13º). O lado da Matriz desses pares costuma estar certo.
- **Movimento do Itaú lançado na 2871 da Matriz:** tem de ir para a 3029 (rendimento automático, boletos recebidos no Itaú, tarifa de cobrança de 6,88 e estorno).
- **Lançamento sem contrapartida:** só o crédito na 2872, sem débito em nenhuma conta. Em 10/2026 foram o 152253 (105.000,00) e o 153118 (25.000,00). A Rosangela confirmou em 22/12/2026 que não têm contrapartida. A correção é **completar o débito na 2871**; se o sistema não deixar, excluir e lançar de novo D 2871 / C 2872. O efeito na conciliação é o mesmo (+130.000,00 na 2871). Também deixa o balancete com débitos ≠ créditos, então vale conferir o total do balancete.
- **Duplicidade:** a mesma TED lançada duas vezes com CC diferente (151418 CC320 e 153603 CC318, de 70.000,00). Excluir uma.
- **Empréstimo da DCK:**
  - lançado na Matriz quando entrou no banco da Filial (olhar o CNPJ no extrato);
  - lançado com D e C na 2871;
  - crédito na 3086 (que é conta da DCK) em vez da 3085.
- Tarifas pequenas do Sicredi não lançadas.

## 5. Erros que se repetem na DCK (procurar primeiro)

- **Movimento do Itaú lançado na 2871 (Sicredi):**
  - transferências Sicredi → Itaú com D e C na 2871 (o débito tem de ir para o Itaú). Foram 1.350.500,00 de 06 a 08/2026;
  - Itaú → aplicação Itaú com D e C na 2871 (550.000,00 e 800.000,00). Efeito zero, mas tem de sair da 2871;
  - rendimento, IRRF e IOF da aplicação Itaú na 2871 (07 a 11/2026);
  - boletos recebidos no Itaú (nº 1048/1 em diante) e a tarifa Itaú de 6,88 do mesmo dia, na 2871 (10 e 11/2026).
- **Empréstimos à Korp sem lançamento** (11/2026: 50.000 Filial, 30.000 Matriz e 85.000 Filial). O lançamento a fazer é D 3086 / C 2871, CC318.
- PIX para a Korp lançado com outro histórico (limpeza, PIS/COFINS) e entrada da Korp lançada como boleto de cliente. Nesses casos, perguntar.

## 6. Decisões da Rosangela

- **21/12/2026:** a diferença de **14.286,42** entre Korp 3085 e DCK 3086 vem de 2023 e 2024 e **não será ajustada**, porque os anos anteriores estão fechados e certos. A conferência Korp × DCK considera só o movimento do ano corrente. A origem está na aba "Origem 14.286,42" (dados em `dados/mutuo_dck/3085_3086_ECD_2024.txt`):
  - +18.709,90 de juros lançados só na DCK em 26/06/2024;
  - +3.014,52 da LAM, só na DCK;
  - +1.377,28 de créditos na 3085 da DCK;
  - −8.815,28 que vêm de 2023.
- **22/12/2026:** os lançamentos 152253 e 153118 da Matriz não têm contrapartida (ver seção 4).
- **22/12/2026:** na planilha do que fazer, o nº do lançamento e o débito/crédito ficam em colunas separadas (ver seção 3).

## 7. Situação em 22/12/2026

**Korp Matriz e Filial, 08 a 11/2026: ENCERRADA** (razões reconferidos em 22/12/2026).
- 2871 = extrato Sicredi em todos os dias (30/11: Matriz 2.503,27; Filial 9.796,31).
- 2872 zero em todos os dias. 3029 = extrato Itaú (907,22 em 30/11).
- 3085: a Rosangela informou que corrigiu o 153641 (36.000,00); saldo esperado 1.358.271,90, ainda sem razão novo.
- A Rosangela não tem permissão para excluir: o lançamento fica com 0,01, com D e C na mesma conta.
- Informativo: a Kondustec pagou o boleto 762/1 (1.079,89) duas vezes na Filial, em 04/08 e 21/08.
- Não analisadas: as demais contas do balancete de 11/2026.

**PRÓXIMO TRABALHO: DCK, com o mesmo método** (pedir razões atuais da 2871, 3086 e das contas do Itaú).
- Faltava lançar na DCK, D 3086 / C 2871, CC318: 50.000,00 (06/11, PIX CX590982), 30.000,00 (19/11, CX781771) e 85.000,00 (30/11, CX913794).
- Conferida de 02 a 11/2026 (falta janeiro). Em 30/11 a diferença era 1.569.207,64, com 4 itens a lançar e 23 a corrigir (planilha DCK). Reconferir com razão novo.

**Pendências da DCK:**
1. **PIS 2.886,03 e COFINS 13.320,14 de 04/2026 da DCK:** em 20/05 saíram em PIX para a Korp Filial, não para a Receita. Pode ser que a Korp tenha pago o DARF da DCK, ou o imposto está em aberto. O DARF e o extrato da Filial de 05/2026 não foram achados no Drive.
2. DCK 14/05: 100,00 lançados como limpeza, mas o PIX foi para a Korp Filial.
3. DCK 17/06 (400,00) e 20/07 (1.250,00): lançados como boletos de clientes, mas o dinheiro veio da Korp Matriz. Pode ser repasse de cliente que pagou na Korp.
4. Documentos que faltam:
   - extrato do Itaú da DCK (corrente e aplicação) de 06 a 11/2026 e os códigos dessas contas.

**23/12/2026, Sicredi DCK 01/2026:** não há extrato (o arquivo veio de 2025); não pedir de novo. Decisão da Rosangela: validar pelo saldo. Saldo inicial do razão 333.723,41 = Banco Sicredi no Balanço de 31/12/2025; saldo do razão em 31/01/2026 246.421,40 = saldo anterior do extrato de 02/2026. Os lançamentos de janeiro não foram conferidos um a um.

**23/12/2026, aplicações DCK em 30/11:**
- Itaú CDB: saldo 1.406.452,82 = 1.350.000,00 aplicados + 56.452,82 de rendimentos lançados (jul–nov). Os extratos são telas "Posição detalhada" (arquivos `DCK APLIC MM.2026.jpg`).
- **Valor IR / Valor IOF da tela do Itaú é provisão acumulada: não lançar.** Foram lançados de 07 a 11 (155189, 155190, 154996, 154997, 155191, 155192, 155193; 35.718,24). Deixar 0,01 (D e C 2871), não transferir para a conta da aplicação.
- Sicredi (conta 2876): aplicado 3.980.509,12; saldo bruto 4.447.948,25 (467.439,13 de rendimento provisionado nos Sicredinvest). Pedir razão da 2876 para conferir. Perguntar se o rendimento provisionado deve ser lançado.
- Itaú conta 98720-1, agência 3892. Extratos Sicredi em `Arquivos PRECISION Dominio/2026/DCK` (PDF em imagem: `pdftoppm` e ler).

## 7-B. Análise do balancete (começou em 22/12/2026)

- Arquivos em `Korp/Analise_Balancete/`: balancetes 11/2026 (xlsx com nome .xls), plano de contas (`.txt` para consulta) e `scripts/analise.py`, que gera a planilha de achados e o consolidado.
- Balancete Korp: ativo positivo = devedor; passivo e resultado positivos = credor. Analisar sempre Matriz + Filial somadas (impostos são pagos na Matriz e provisionados em cada uma).
- Em 11/2026, sobre a receita contabilizada: PIS 0,65% e COFINS 3% nas duas; ISS 5% na Matriz e 2% na Filial.
- Regime tributário ainda não confirmado. Faltam: balancete 01/01–30/11, faturamento, apurações e extrato da aplicação Sicredi.

## 7-C. FECHAMENTO MENSAL (padrão: cirúrgico, um mês por vez)

Pedido da Rosangela (22/12/2026): analista que não perde tempo. Não verificar se guia foi paga (salvo se ela pedir). Fechar o mês pedido, sem abrir assunto de outro mês. Resposta curta: o que impede fechar, com nº do lançamento e D/C, e mais nada.

**Pedir de uma vez só:** balancete Matriz e Filial do mês; relatório "Acompanhamento de Serviços" das duas; saldo final dos extratos Sicredi (Matriz, Filial) e Itaú; guias (ISS, PIS, COFINS, DARF 1708/5952).

**Rodar:** `scripts/roteiro/p01_conferir_balancete.py` (uso no cabeçalho). Ordem: balancete fecha → bancos → 2872 zero → 3086 zerada na Korp → receita × serviços → ISS/PIS/COFINS → retidos → saldos invertidos.

**Regras:**
- PIS 0,65% e COFINS 3% sobre Matriz + Filial somadas (uma guia só, pela Matriz). ISS 5% Matriz e 2% Filial.
- Retidos de fornecedor: DARF 1708 = crédito do mês na 2498; 5952 = crédito na 2822.
- Nota com valor zero no relatório de serviços = cancelada.
- Impede fechar: balancete não bate, banco ≠ extrato, 2872 ≠ 0, receita ≠ relatório, imposto ≠ guia. Saldo antigo invertido é só observação.

## 7-D. Meses fechados

- **11/2026: PODE FECHAR** (22/12/2026). Todas as conferências do passo 1 (balancete) OK. 3085 = 1.358.271,90 (Matriz 308.390,72).
- Próximo: 12/2026. Observações antigas que não impedem: fornecedores devedor, 13º/férias devedor, 2822 com 33,49, IRRF da aplicação Sicredi, acumulado de receita (ver balancete desde 01/01).

## 7-E. Classificação das notas de fornecedores (pelo Diário do mês)

Pedir o **Diário Contábil** do mês (mostra débito e crédito de cada lançamento). Toda nota credita a 2230; conferir o débito. Depois listar pagamentos na 2230 sem nota (ver a regra de adiantamento abaixo).

| Conta | Fornecedores vistos em 11/2026 |
|---|---|
| 3065 Consultores | Instituto Synapse, Renata Favretto, Rocha, Guilherme Bandeira, Boca, DSM, Vinicius Ramos |
| 3139 Desenvolvedor | K B Robetti, Rafael Maffud, Gabriel Di Domenico, LNBXYZ, 3G, R M T Tyszka, Fernando Porto, Amos |
| 3138 Qualidade | Ribeiro e Sbardelotto |
| 2859 Softwares | Advant, ACBR, Simeão, Iandev, DG Technology |
| 2637 Terceiros Adm | Alex Sandro (PJ, gestor administrativo: confirmado) |
| 3003 / 2634 / 2628 / 2629 | Unimed / Gupy, Mapa HDS / Precision / Sufiatti |
| 2647 Viagens | Modena, Centro Cívico Apart-Hotel |
| 2649 Pequeno valor | compras de material e informática |

Confirmado pela Rosangela (22/12/2026), não perguntar de novo: Alex Sandro fica em 2637; VR Benefícios fica em 2634; NF de 1,39 da Renata Favretto está certa.

**A Korp não lança nota no fechamento (Rosangela, 22/12/2026):** pagamento na 2230 sem nota pode ser adiantamento, com a nota vindo no mês seguinte. Não mandar lançar; listar e conferir no mês seguinte se a nota chegou.

Em 11/2026 ficaram 87.722,29 pagos sem nota (conferir em 12/2026). O saldo anterior de -80.072,74 não foi baixado por notas de novembro: conferir de que mês vem.

Erros de 11/2026: Robson Del Angelo (consultoria) em 2663; compra Kabum em 2875 (deve ser 2649).

**Filial (9) em 11/2026:** só uma nota de fornecedor (154606, 74,00 → 3039, certa). Receita 500.475,76; lucro contábil 285.902,54 (sem IRPJ/CSLL). Fornecedores pagos pela Filial para a Matriz passam pela 2872. O Diário pode vir consolidado (empresas 1, 2 e 9): separar pela linha "Empresa:" antes de analisar.

**Regime (Rosangela, 22/12/2026):** Korp Matriz e Filial = **Lucro Real**; DCK = **Lucro Presumido**. Na Korp, IRPJ/CSLL saem do lucro ajustado (LALUR), não de presunção sobre a receita.

**Apuração mensal:** estimativa mensal (validada todo mês); a Korp está no prejuízo há alguns meses. A cada mês, conferir o **balancete de suspensão/redução** acumulado (01/01 até o mês): com prejuízo fiscal acumulado, suspende IRPJ e CSLL, desde que transcrito no Diário e no LALUR até o vencimento da estimativa (último dia útil do mês seguinte). 11/2026: vence 30/12/2026.

**Fontes no Drive:** `Arquivos PRECISION Dominio\2026\KORP\Balancetes` — `DRE Consolidada_KORP_MM.26.xlsx` (mensais) e `Lucro_Real_Suspensao_Reducao.xlsx` (LAIR Jan–Set). Em 05, 06 e 07 há versões sem e com folha: usar a **com folha**. As DREs são foto da data de emissão: para fechar, pedir balancete acumulado 01/01 até o mês tirado agora.

**Acumulado pelo balancete (método):** no balancete 01/01 até o mês, mesmo com `Desconsiderar Zeramento: Não`, acumulado = movimento do período na conta **2810** (meses já zerados; crédito = lucro, débito = prejuízo), somando Matriz e Filial, **mais** o saldo da 3122 (mês em aberto). Não precisa reemitir.

**11/2026 (confirmado pelos balancetes 01/01–30/11 com `Desconsiderar Zeramento: Sim`):** resultado líquido Matriz -5.771.975,85 + Filial 5.265.176,16 = **-506.799,69**. Para a suspensão partir da linha **3125 (antes do IRPJ e da CSLL)**: a provisão (conta 2748, -393.070,86) volta como adição → **-113.728,83**; suspende, salvo outras adições líquidas acima disso. Na tela do balancete acumulado: Data Inicial 01/01 e `Desconsiderar Zeramento` marcado.

## ROTEIRO MENSAL (usar primeiro)

Passos 1 a 6 em `scripts/roteiro/`, na ordem descrita em `scripts/roteiro/ROTEIRO.md`, um config por empresa e mês. Vale para Korp e DCK (a DCK é a próxima).

## 8. Scripts (`scripts/`)

| Script | Para que serve |
|---|---|
| `ocr.py`, `rows.py`, `parse_ext.py`, `parse_ext_dck.py`, `fixdesc.py` | Extrato Sicredi em imagem: OCR, montagem das linhas e conferência da cadeia de saldos |
| `parse_ext_txt.py` | Extrato com texto (depois de `pdftotext -layout`) |
| `parse_raz.py`, `parse_raz_dck.py` | Razão da Korp/DCK (depois de `pdftotext -layout`) |
| `match.py`, `porDia.py`, `dia.py`, `dia_dck.py` | Diferenças por dia e detalhe do dia |
| `build_unico.py` | Planilha completa Korp: itens na lista `I` |
| `build_acoes_korp.py` | Planilha do que lançar e corrigir: itens nas listas `L` e `C`, com nº do lançamento e D/C separados; confere os efeitos com a planilha completa |
| `build_dck.py` | Planilha DCK: itens na lista `I`; a aba Envios à Korp fica na lista `EN` |
| `ecd_contas.py` | Extrai do SPED ECD os saldos e lançamentos de contas (usado no mútuo 2023–2024) |
| `dump.py` | Mostra o conteúdo de uma planilha |

Os scripts usam os caminhos do repositório (`Korp/Conciliacao_Bancaria/...`). O histórico detalhado está em `Korp/Conciliacao_Bancaria/PASSAGEM_DE_SESSAO.md`.

## DRE (BI) no formato do cliente

`scripts/roteiro/p04_dre_depara.py` monta a DRE que o cliente quer (Matriz, Filial, Consolidado) e o De-Para conta → linha; é o vínculo a cadastrar no sistema. Caminhos dos balancetes e valores do "DRE (BI)" atual (`bi_hoje`) vão no config. Saída: `Korp/Analise_Balancete/DRE_BI_Korp_MM-AAAA.xlsx`. Conferir: lucro líquido = linha 3122 do balancete consolidado.

11/2026: correto -73.291,90; o "DRE (BI)" do sistema dá -122.434,95 (folhas por área não seguem as contas contábeis e Consultor Interno sai zerado). Grupo CS/Consultor Interno = Consultores (Rosangela, 22/12/2026). A confirmar: contas 2647/2680 (viagem adm.) na linha Comercial; 2648/2649/2651 sem linha no modelo.

## Lançamentos a 1 centavo (pedido de exclusão)

Quando a Rosangela pedir "os lançamentos a 1 centavo", entregar direto, sem perguntar o que é: tabela com nº do lançamento, data, empresa, conta (D e C), valor original e motivo, para ela pedir a exclusão. Rodar `scripts/roteiro/p06_centavos.py` em todos os diários e razões disponíveis, somar a lista abaixo e dizer quais meses não foram pesquisados. Não incluir os "TROCO DO MES/MÊS ANTERIOR" da folha (ex.: 150504, 155255). Ao deixar um novo lançamento com 0,01, acrescentar aqui.

| Lançamento | Data | Empresa | D e C | Valor original | Motivo |
|---|---|---|---|---|---|
| 148144 | 31/08/2026 | Filial | 3114 | 452,90 | IR que o fundo não descontou |
| 151418 | 28/09/2026 | Filial | 2871 | 70.000,00 | TED em duplicidade com o 153603 |
| 153562 | 06/11/2026 | Matriz | 2871 | 50.000,00 | lançado na Matriz, era da Filial |
| 154565 | 30/11/2026 | Matriz | 2871 | 85.000,00 | lançado na Matriz, era da Filial |

Pesquisado em 22/12/2026: diários 08 e 11 e razões 08–11 (2871 Filial, 2872, 3029, 3085, 3086). Faltam os diários 09 e 10, os meses 01–07 e a DCK.

## Relatório mensal para arquivo (pasta KORP\Balancetes)

Como a Rosangela quer (22/12/2026): **só o mês** (sem acumulado) e **sem o formato do cliente** (aquele é para o cliente). Entregar:
- `Korp_DRE_e_Balancetes_MM-AAAA.xlsx`: DRE explicada (Matriz, Filial, Consolidado, % e "o que é") e os balancetes da Matriz, da Filial e do Consolidado.
- `Korp_DRE_explicada_MM-AAAA.pdf`: indicadores, cascata do faturamento ao resultado, "de cada R$ 100", pontos principais e a DRE explicada.

Base: `scripts/roteiro/p05_dre_explicada.py` (config do mês; comentários e ajustes manuais vão no config).
