# Decisões da GL CAR

Memória do analista. Buscar (grep) pelo favorecido/valor; decisão nova entra no fim, com quem validou e quando.
Se o valor fugir mais de 20% do padrão ou o favorecido mudar, perguntar de novo.
"Validado": decisões abaixo vieram da skill anterior (acordo com a contadora); data exata só onde a skill a registrou.

| Data | Padrão/favorecido | Decisão (conta, natureza) | Vale até | Validado por |
|---|---|---|---|---|
| 06/2026 | Leiaute TXT | Arquivo único, todos os bancos, pagamentos e recebimentos juntos, ordenado por data (padrão Otimizza/Itaú jun/2026) | sempre | Contadora |
| 09/2026 | Lançamento composto | Tipos `C` (guia com multa/juros) e `D` (venda com repasse) testados e aprovados na importação | sempre | Contadora, importação set/2026 |
| 09/2026 | Recebimento de venda com repasse posterior | Tipo D: banco / C 530 (valor do repasse) / C 504 (diferença). Repasse: D 530 / C banco. Sem repasse no mês todo: C 504 inteiro. Repasse sem recebimento no mês: só D 530 / C banco | sempre | Contadora (regra definitiva) |
| 09/2026 | PF (exceto sócio e Lucas) | Abaixo de R$ 1.000 → 362; R$ 1.000 ou mais → 530. Vale também para nomes da tabela de classificação | sempre | Contadora |
| 09/2026 | Financiadoras PAN, BV, Itaú, Daycoval(?) | Liberação de financiamento = recebimento da venda (regra 530). Valor pequeno repassado no mesmo dia ao Itaú da empresa → 504 | sempre | Contadora |
| 07-09/2026 | Sócios Gustavo / Leonardo | Sem pró-labore; todo pagamento = retirada D 531 / 532. Entrada do sócio: D banco / C 531 ou 532 | até a folha ter pró-labore | Contadora (Extrato Mensal folha 07–09/2026) |
| 09/2026 | Transferência entre bancos próprios | Lançar uma vez só (D destino / C origem); não relançar o PIX RECEBIDO do outro banco. Rendimento "Cp :90400888" → Santander; "Cp :60701190" → Itaú | sempre | Contadora |
| 09/2026 | Devoluções (PIX/TED devolvido, estorno) | Mesma conta da saída original, invertida (procurar no mês e nos anteriores). Marketplace 10573521000191 → 359 | sempre | Contadora |
| 09/2026 | FGTS Digital ("PIX ENVIADO CEF MATRIZ") | Tipo C: FGTS → 192; consignado Lucas (433,60) → 564; atraso → 352/372 | sempre | Contadora |
| 06/2026 | Aplicação Contamax | Resgatada em 01/02/2026 (D banco / C 11); saldo R$ 0. Rendimentos de qualquer banco → C 432. Nova aplicação: lançar na 11 e avisar no parecer | sempre | Contadora |
| 06/2026 | IRRF s/ aplicação | D 38 / C banco | sempre | Contadora |
| 09/2026 | Rendimento "Recebimento Parc. CC POS Aut." | Venda no cartão: regra 530 (sem repasse → 504) | sempre | Contadora |
| 09/2026 | Itaú "FIN VEIC ITC" | Liberação de financiamento = recebimento de venda (regra 530) | sempre | Contadora |
| 09/2026 | Fornecedores marcados "confirmar com contadora" na tabela (525: Socarrão, Box Energy, Bom Negócio, Jaraguá Brindes, Marchetti, Copel; PAN/BV boleto) | **Lançar na conta da tabela, sem perguntar.** Listar no parecer como PROVÁVEL; só reabrir se o valor fugir 20% ou aparecer favorecido novo | sempre | Rosangela, 05/11/2026 (pedido: menos perguntas) |

## Perguntas abertas (fazer UMA vez, em lote, com sugestão)

| # | Assunto | Sugestão do analista |
|---|---|---|
| 1 | Agosto/2026 foi lançado com a regra antiga (recebimento inteiro em 530; pró-labore 188 de R$ 2.885,38). Pares pela regra nova: 17/08 26.900→Robson 25.000; 19/08 20.400 (BV)→André 19.000; 24/08 31.900 (PAN)→Gongra 29.000 | Reclassificar no TXT do mês seguinte (D 504 / C 530 pelo repasse) e estornar o 188 contra 531/532 |
| 2 | Salário do Lucas: pago R$ 1.766,40/mês × líquido da folha (08/2026: 1.110,11 + consignado 433,60) | Lançar em 187 como está e sinalizar a diferença no parecer até a contadora definir |
| 3 | Conta "5" no TXT RECEBER de jun/2026 para "PIX RECEBIDO GL CAR" | Tratar como transferência própria (D banco destino / C banco origem) se o outro extrato confirmar; perguntar só se não achar a origem |

## Memória 11/2026 (analista, 03/12/2026 — conferir no fechamento de 12/2026)

| Data | Padrão/favorecido | Decisão (conta, natureza) | Vale até | Validado por |
|---|---|---|---|---|
| 11/2026 | Mercado Pago (52) "Transferência recebida Money Plus SCMEPP" | BMP Money Plus: valor grande = liberação de financiamento = venda (regra 530); valor pequeno = comissão BMP → 504 (NFS-e 76 = 432,81 + 312,89) | sempre | analista, provado por NFS-e |
| 11/2026 | TED/PIX pequenos de Itaú (60701190), BV (59588111), Santander Corretora (04270778) | Comissão de financiamento → 504, sempre conferir com NFS-e emitida | sempre | analista, provado por NFS-e |
| 11/2026 | "PIX ENVIADO REVENDA MAIS" | Sistema Revenda Mais = Marchetti e Marchetti (NFS-e licença de software) → 525 | sempre | analista, provado por NFS-e |
| 11/2026 | Extrato de 10/2026 do Santander foi até 03/11 | Novembro lançado a partir de 03/11 (saldo inicial 27.343,18 = saldo 30/10). Se o TXT de 10 incluiu o 03/11, há duplicidade | conferir | analista |

### Guias de competência 10/2026 pagas em 11/2026 (Santander)
- ICMS 10: 200,75 + multa 7,28 + juros 2,07 = 210,10 pago 19/11 (vencto 12/11) — tipo C 172/352/372.
- ISS 10: 440,14 pago 19/11 (DAM base 8.802,68) — 173.
- PIS 10: pago 191,05 e COFINS 10: pago 881,78 (19/11, guias ORIGINAIS de 05/11). Guias "Atualizadas" de 19/11 (após EFD-Contribuições retificadora, base pela margem de veículos usados) = PIS 150,51 e COFINS 694,68 → **pagamento a maior PIS 40,54 + COFINS 187,10 = 227,64** (compensar/PER-DCOMP). PENDENTE contadora.
- DARF 511,29 (19/11) → 191 (DCTFWeb INSS 10, sem guia na pasta) · GPS 2× 327,40 → 191 (sem guia na pasta) · FGTS CEF 552,86 = FGTS 119,26 (192) + consignado 433,60 (564).

### Notas de 11/2026 (para conferir os recebimentos e as guias em 12/2026)
- NFS-e emitidas (comissões, 10.02.02, ISS 5%): 69 Itaú 60,36 (recebido 04/11) · 70 Santander Corretora 80,40 (recebido 30/11) · 71 Santander Financ. 6.797,23 (**não recebido em 11**) · 72 BMP 596,85 CANCELADA · 73 BV 2.583,53 (**não recebido em 11**) · 74 PAN 505,27 (**não recebido em 11**) · 75 BV 596,85 (recebido 30/11) · 76 BMP 745,70 (recebido 04 e 19/11 no MP) · 77 Diogo Luiz de Araújo 5.390,00 (venda consignado/consórcio) · 78 "Clientes diversos" 20.000,00 compet. 30/11, item 17.06 propaganda, tomador não identificado (**estranho — confirmar**).
- NF-e saídas: 54 Enzo Gustavo Simões 12.000 (5919 consignação) · 56/57 Diogo L. Araújo 17.390 (5115/5102, ICMS 169,55) · 50/52 Adriane R. da Rocha (devolução consignação, valor 0).
- NF-e entradas: Socarrão 573,85 (NF 32494, 107) · Enzo 12.000 (1917 consignação + 1113 compra 12.000) · Adriane (1917, 0) · Megacar 80,00 (NF 36078 de 26/10).
- NFS-e tomadas 11: ABA 101,79 · Marchetti 1.040 · Dental Uni 106,38 · Unimed 1.211,00 (**não paga pelo extrato — conferir**) · Serv. Distrital 2× 68,68 · Bom Negócio 798,55 · Check Certo 237,55 · Chaves na Mão 371,85 · Ligga 6,29/44,09/12,60 · BVIA · Mercado Livre 819,23 · Webmotors 727,12 · Facebook 151,74.
- Faturamento 11: vendas 17.390,00 + serviços 36.759,34 = 54.149,34.

### Guias de competência 11/2026 (a pagar em 12/2026 — conferir no extrato de 12)
- ISS 11: 1.837,96 (base 36.759,34 × 5%; venc. ~20/12) → 173.
- ICMS 11: 169,55 (venc. 12/12) → 172.
- PIS 11: 350,87 e COFINS 11: 1.619,39 pela base cheia 53.979,79 (venc. 25/12) — **pode cair se aplicar a margem nos veículos (como na retificação de 10)**. Confirmar o valor final da guia.
- DCTFWeb/GPS/FGTS da folha 11 (Lucas) — sem documento ainda.
- IRPJ/CSLL 4º trimestre: só em 01/2027.

### Respostas da Rosangela (03/12/2026) — perguntas de 11/2026
| Data | Padrão/favorecido | Decisão (conta, natureza) | Vale até | Validado por |
|---|---|---|---|---|
| 11/2026 | Andriana Dalla Stella (7.000) e Gabriela Cordeiro Dalla S. (1.500) — PF parentes, sem nota | 362 (não é 530 nem retirada) | reabrir se o valor fugir 20% | Rosangela, 03/12/2026 |
| 11/2026 | Tatiane Vieira Soc. Ind. de Advocacia (3.500), sem NFS-e | PJ confirmada (CNPJ 55.403.071/0001-27 no extrato) → 506 | idem | Rosangela, 03/12/2026 |
| 11/2026 | Adriano Lopes Pereira MEI 51.267.998/0001-26 (5.999), sem nota | PJ confirmada (CNPJ no extrato) → 506 | idem | Rosangela, 03/12/2026 |
| 11/2026 | PIS/COFINS 10/2026 pagos a maior (40,54 + 187,10 = 227,64) | Rosangela vai pedir RESTITUIÇÃO (não compensar). Saldo devedor fica em 179/180 até a restituição | até restituir | Rosangela, 03/12/2026 |
| 11/2026 | DARF 511,29 (19/11) | DCTFWeb 10/2026 INSS: segurados 111,80 + patronal 313,05 (298,15 + GILRAT 14,90) + terceiros 86,44 = 511,29 → 191. PROVADO pelo print da DCTFWeb (total da DCTFWeb 1.356,48 com PIS 150,51 e COFINS 694,68) | — | print DCTFWeb, 03/12/2026 |
| 11/2026 | GPS 2× 327,40 (19/11) | Continua sem guia → 191 PROVÁVEL; pedir a guia | — | pendente |
| 11/2026 | PF parente de sócio ≥ R$ 1.000 sem nota | 362 (exceção à regra PF ≥ 1.000 → 530) | sempre | Rosangela, 03/12/2026 |
| 11/2026 | REGRA sem nota (confirmada) | Pagamento sem nota: PJ CONFIRMADA (CNPJ no extrato/comprovante ou razão social Ltda/S.A./MEI) → 506; se não dá para confirmar que é PJ → 362. Não há conflito com a regra antiga | sempre | Rosangela, 03/12/2026 |

## Memória 10/2026 (escriturado em 03/12/2026)
- Saldos: Santander 37.524,76→27.343,18 · Itaú 13.618,89→1.604,29 · Rendimento 1.726,30→0 · MP 0→0 (conferidos com os extratos de 09). Extrato Santander de out. vai até 03/11: o dia 03/11 fica em novembro.
- Guias 09 pagas 19/10: PIS 177,06 (179), COFINS 817,20 (180), IRPJ 3º tri 3.902,40 (**176**, plano padrão, a confirmar), CSLL 3º tri 2.496,24 (**177**, a confirmar), ISS 1.362,01 (173), DCTFWeb 616,07 (191), GPS 2×328,47 (191), CEF 576,71 = 192 143,11 + 564 433,60.
- Entrada e saída de mesmo valor no mesmo dia (repasse integral, ex.: 766.800 Porsche/Stuttgart e 766.800 → Edson Leandro dos Reis) → C 530 / D 530, sem receita (o pareia_530 só casa repasse MENOR).
- Comissões BV/PAN pequenas recebidas no Santander e repassadas ao Itaú no mesmo dia → 504 no Santander; transferência Santander→Itaú lançada uma vez.
- Retiradas 10: Gustavo 13.309,54 (inclui Rendimento 172,50), Leonardo 14.500,00. Planilha anual refeita em ordem 10→11.
- Folha 10 e 11: aguardando (Rosangela vai pôr na pasta Extrato de 11).
- Folha 10 conferida: FGTS 119,26 + consignado 433,60 = CEF 552,86; INSS total 511,29 = DARF. Líquido Lucas 945,36 × pago 1.766,40. GPS 2×327,40 NÃO é da folha (perguntar de quem é). Folha 11 pendente.
- REGRA 530 (Rosangela 04/12/2026): repasse de até 2 dias ANTES ou depois do recebimento (até 20 dias depois, dif. ≤15%, valor igual também vale) casa; sem repasse = 100% em 504. Entrada e saída iguais no mesmo dia (ex.: 766.800 ×2 em 10/2026) casam normalmente. IRPJ/CSLL: a provisão vem do fiscal; no extrato só baixa o DARF pago (176/177).
- PADRÃO RETIRADAS (Rosangela 04/12/2026): UMA planilha no ano, GL_CAR_Retiradas_Socios_AAAA.xlsx, com aba Resumo (mês × sócio + acumulado) e uma aba por sócio por mês ("Gustavo 10-2026"). Só os lançamentos 531/532 × banco, sem textos/observações. Gerar com scripts/retiradas_socios.py passando todos os TXT do ano. Não gerar planilhas separadas por sócio.
- CONTAS GL CAR (balancete, Rosangela 04/12/2026): **IRPJ A RECOLHER = 577**, **CSLL A RECOLHER = 575** (176/177 NÃO existem na GL Car). 173 ISS, 179 PIS, 180 COFINS. DARF IRPJ/CSLL pago → D 577/575 / C banco; a provisão vem do fiscal.
