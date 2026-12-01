---
name: "rof-fiscal-fator-r"
description: "ROF Contabilidade - análise do FATOR R do Simples Nacional (Anexo III x Anexo V) com base legal integral: LC 123/2006 art. 18 §§ 5º-B, 5º-D, 5º-I, 5º-J, 5º-K, 5º-M, 24 a 26 (redação LC 155/2016), LC 214/2025, Resolução CGSN 140/2018 art. 21, 22, 25 e 26 com a redação das Resoluções CGSN 190/2026 e 196/2026 (efeitos a partir de 1º/01/2027: janela de 12 meses antecedentes ao mês anterior ao PA, fator r = 0,28 nos 2 primeiros meses, novos Anexos III e V com CBS e IBS, opção semestral por IBS/CBS no regime regular). Diz se a atividade é alcançada, calcula o Fator R mês a mês pela regra vigente em cada período de apuração, o pró-labore mínimo e o DAS no III x V. Usar quando falarem em Fator R, fator r, folha x receita, 28%, pró-labore para Anexo III, Anexo V, abertura de CNPJ de profissional de saúde/serviços, Resolução CGSN 190 ou 196, ou Simples Nacional em 2027."
---

# ROF - Fator R (Simples Nacional): base legal, regra até 2026 e regra a partir de 2027

Entrega: **parecer técnico com citação do dispositivo** (para a analista), **resumo em linguagem simples** (para o
cliente) e, quando houver números, a saída do `scripts/fator_r.py`. Toda afirmação sobre o Fator R deve vir com o
dispositivo legal. Blogs e sites de contabilidade **não** são fonte: só lei complementar, resolução CGSN e o PGDAS-D.

## 1. Perguntas antes de analisar (uma mensagem só)

1. CNPJ (se já existe) **ou** descrição exata do serviço prestado (o serviço real, não só o CNAE).
2. Receita bruta mensal (mercado interno e exportação separados) dos últimos 13 meses, ou a prevista.
3. Folha mensal efetivamente paga nos últimos 13 meses: pró-labore, salários, 13º, férias, FGTS e CPP recolhidos.
4. Data de inscrição no CNPJ / início de atividade.
5. Perfil dos clientes (PF, PJ do Lucro Real/Presumido, órgão público) - pesa na opção por IBS/CBS fora do DAS.

São 13 meses porque, a partir de 2027, a janela pula o mês imediatamente anterior ao período de apuração (seção 4).
Se a empresa tem skill própria (`rof-contabilidade-<empresa>`), ler o anexo registrado lá primeiro.

## 2. Hierarquia das fontes

| Nível | Norma | O que define |
|---|---|---|
| Lei complementar | **LC 123/2006, art. 18, §§ 5º-B, 5º-D, 5º-I, 5º-J, 5º-K, 5º-M, 24, 25 e 26** (redação da LC 155/2016) | Quais atividades, o limite de 28%, o que é folha de salários |
| Lei complementar | **LC 214/2025** (IBS/CBS) - art. 516 deu nova redação ao art. 3º, §1º e incluiu o §19 da LC 123 (receita bruta); arts. 541 a 544 (revogações, remissões e produção de efeitos); **LC 227/2026** (art. 168: nova redação do art. 22 da LC 123 - repasses do IBS) | Receita bruta (denominador do Fator R), CBS/IBS no DAS, opção pelo regime regular |
| Regulamento | **Resolução CGSN 140/2018**, arts. 21, 22, 25 e 26 + Anexos III e V | Cálculo do RBT12, do fator "r" e as tabelas |
| Regulamento | **Resolução CGSN 190/2026** (04/08/2026, DOU 10/08/2026) | Reescreve os arts. 21, 22, 26, 40-C, 40-D e os Anexos da Res. 140 com efeitos a partir de 1º/01/2027 |
| Regulamento | **Resolução CGSN 196/2026** (16/11/2026, DOU 24/11/2026) | Ajusta a Res. 190, substitui os Anexos I a V (art. 3º), revoga o art. 26, §6º, I a III, da Res. 140 (art. 7º, III) e cria o art. 144-C (fim do regime de caixa) |

**Ponto técnico importante:** no texto compilado da LC 123 (Planalto), os §§ 5º-J, 5º-K, 5º-M, 24, 25 e 26 do art. 18
continuam com a redação da LC 155/2016. **Não há nota de alteração pela LC 214/2025 nesses parágrafos.** O §5º-K
ainda diz "doze meses anteriores ao período de apuração". O deslocamento da janela para "12 meses antecedentes ao
**mês anterior** ao período de apuração" vem da **Resolução CGSN 190/2026** (nova redação do art. 26 da Res. 140),
que cita como fundamento o art. 18, §24 e o art. 2º, inciso I e §6º da LC 123 (competência do CGSN para regulamentar).
Para o PGDAS-D a partir de 01/2027 vale a regra da resolução, porque é ela que o sistema aplica. Se o cliente
questionar a legalidade, registrar a divergência entre o texto da LC (§5º-K) e o da resolução, sem tomar partido.

## 3. Atividades alcançadas (LC 123/2006, art. 18)

O texto legal não usa o nome "Fator R". Fala na razão entre folha de salários e receita bruta (§§ 5º-J e 5º-M). Na
Resolução CGSN 140, as atividades estão no **art. 25, §1º, inciso V**, e os títulos dos Anexos III e V (Res. 196/2026,
art. 3º) repetem a regra: Anexo III para os "serviços descritos no inciso V quando o fator 'r' for igual ou superior a
28%", e Anexo V "quando o fator 'r' for inferior a 28%".

### 3.1 §5º-I + §5º-J: Anexo V, que vira Anexo III se r ≥ 0,28
| Inciso §5º-I | Atividade |
|---|---|
| II | Medicina veterinária |
| V | Serviços de comissaria, de despachantes, de tradução e de interpretação |
| VI | Engenharia, medição, cartografia, topografia, geologia, geodésia, testes, suporte e análises técnicas e tecnológicas, pesquisa, design, desenho e agronomia |
| VII | Representação comercial e demais atividades de intermediação de negócios e serviços de terceiros |
| VIII | Perícia, leilão e avaliação |
| IX | Auditoria, economia, consultoria, gestão, organização, controle e administração |
| X | Jornalismo e publicidade |
| XI | Agenciamento, exceto de mão de obra |
| XII | Outras atividades do setor de serviços decorrentes de atividade intelectual, de natureza técnica, científica, desportiva, artística ou cultural, que constitua profissão regulamentada ou não, desde que não sujeitas ao Anexo III ou IV |

Os incisos I, III e IV foram revogados pela LC 155/2016: medicina, odontologia e psicologia passaram para o §5º-B.

### 3.2 §5º-M: Anexo III, que cai para o Anexo V se r < 0,28
**§5º-M, I: "nos incisos XVI, XVIII, XIX, XX e XXI do § 5º-B"**
| §5º-B | Atividade |
|---|---|
| XVI | Fisioterapia |
| XVIII | Arquitetura e urbanismo |
| XIX | Medicina, inclusive laboratorial, e enfermagem |
| XX | Odontologia e prótese dentária |
| XXI | Psicologia, psicanálise, terapia ocupacional, acupuntura, podologia, fonoaudiologia, clínicas de nutrição e de vacinação e bancos de leite |

**§5º-M, II: "no § 5º-D"** (o parágrafo inteiro, sem restrição de inciso)
| §5º-D | Atividade |
|---|---|
| I | Administração e locação de imóveis de terceiros |
| II | Academias de dança, de capoeira, de ioga e de artes marciais |
| III | Academias de atividades físicas, desportivas, de natação e escolas de esportes |
| IV | Elaboração de programas de computadores, inclusive jogos eletrônicos, desenvolvidos em estabelecimento do optante |
| V | Licenciamento ou cessão de direito de uso de programas de computação |
| VI | Planejamento, confecção, manutenção e atualização de páginas eletrônicas, em estabelecimento do optante |
| IX | Empresas montadoras de estandes para feiras |
| XII | Laboratórios de análises clínicas ou de patologia clínica |
| XIII | Tomografia, diagnósticos médicos por imagem, registros gráficos e métodos óticos, ressonância magnética |
| XIV | Serviços de prótese em geral |

Pela letra do §5º-M, II, todo o §5º-D está sujeito ao fator r, inclusive locação e administração de imóveis de
terceiros e academias. Se o PGDAS-D ou o histórico da empresa vier tratando essas atividades como Anexo III fixo,
apontar a divergência com o dispositivo e recomendar manter r ≥ 0,28.

### 3.3 Fora do Fator R
- **§5º-B, demais incisos (Anexo III fixo):** I ensino; II agência de correios; III agência de viagem; IV autoescola;
  V lotérica; IX instalação, reparos e manutenção; XIII transporte municipal; **XIV escritórios contábeis**;
  XV produções culturais; **XVII corretagem de seguros** (o §5º-M não inclui o XVII).
- **§5º-F (residual):** serviços não listados vão para o Anexo III fixo. Exemplos: estética e beleza
  (9602-5/01 e 9602-5/02) e massoterapia não acupuntural.
- **§5º-C (Anexo IV):** construção, vigilância, limpeza, paisagismo, advocacia.
- **MEI (art. 18-A):** valor fixo, sem fator r. Em 2027-2028 o DAS do MEI passa a incluir CBS (R$ 0,994) e IBS
  (R$ 0,006), conforme o Anexo XIII da Res. 140, incluído pela Res. 190.

### 3.4 Casos do escritório
| Caso | Enquadramento |
|---|---|
| Massoterapia (8690-9/01) | Não está no §5º-B XXI, salvo acupuntura, nem no §5º-D. Vai para o §5º-F, **Anexo III fixo**. Não é permitida ao MEI. Se houver acupuntura, aplica-se o §5º-B XXI e o fator r. |
| Massagem estética (9602-5/02) | §5º-F, Anexo III fixo. Permitida ao MEI. |
| Fisioterapia | §5º-B XVI + §5º-M, I: fator r. |
| Médico, dentista, psicólogo, nutricionista, fonoaudiólogo, terapeuta ocupacional | §5º-B XIX a XXI + §5º-M, I: fator r. |
| Software e sites | §5º-D IV a VI + §5º-M, II: fator r. |
| Consultoria e suporte em TI | §5º-I VI ou IX: fator r. |
| Representação comercial | §5º-I VII: fator r. |
| Contabilidade | §5º-B XIV: Anexo III fixo. |

O anexo é o da **atividade efetivamente prestada em cada nota** (item da LC 116 + discriminação), não só o do CNAE principal.

## 4. Regra de cálculo: até 2026 x a partir de 2027

### 4.1 Composição da folha (inalterada) - LC 123, art. 18, §§ 24 a 26; Res. 140, art. 26, §1º
- **Entra:** o montante **pago** a título de remuneração a pessoas físicas pelo trabalho e de **pró-labore**,
  **mais** a contribuição patronal previdenciária (CPP) e o FGTS **efetivamente recolhidos**.
- **Só vale o que foi informado** na forma do art. 32, IV, da Lei 8.212/1991 (§25). Hoje isso significa eSocial e DCTFWeb.
- **Não entra (§26):** aluguéis e distribuição de lucros.
- Regime de caixa da folha: conta o mês do **pagamento**, não o da competência.

### 4.2 Até o PA de dezembro/2026 - Res. 140, art. 26 (redação anterior) + LC 123, §5º-K
- FS12 e RBT12 = **12 meses anteriores ao período de apuração (PA)**.
- Exemplo: no PA de 11/2026, a base vai de 11/2025 a 10/2026.

### 4.3 A partir do PA de janeiro/2027 - Res. 140 com redação da Res. 190/2026 (efeitos em 1º/01/2027, art. 9º, II, na redação da Res. 196)
- **Art. 26, I:** folha "nos 12 (doze) meses antecedentes ao **mês anterior** ao período de apuração".
- **Art. 26, II:** receita bruta total acumulada, **mercados interno e externo**, no mesmo período.
- **Art. 26, §5º, IV e V:** FS12 e RBT12r medidos nos 12 meses antecedentes ao mês anterior ao PA.
- **Art. 21, II, "a":** o RBT12 da alíquota também passa a ser a "receita bruta acumulada nos doze meses
  antecedentes ao mês anterior ao do período de apuração".
- **Exemplo:** no PA de **01/2027**, a base vai de **12/2025 a 11/2026**. O mês de 12/2026 fica de fora.
- **Transição:** o PA de 12/2026 usa 12/2025 a 11/2026, e o PA de 01/2027 usa a mesma janela. Um mesmo mês de
  folha ou receita pode pesar em dois PAs seguidos, e um aumento de pró-labore só passa a contar com dois meses de atraso.
  **Planejamento:** para ter r ≥ 0,28 no PA X, o pró-labore precisa estar pago até o mês X-2.

### 4.4 Início de atividade a partir de 2027
- **Art. 2º, IV:** empresa em início de atividade é a inscrita no CNPJ até o fim do ano-calendário da inscrição.
- **Art. 22, §2º, I:** no 1º e no 2º mês de atividade, aplica-se a **alíquota da 1ª faixa** do anexo.
- **Art. 26, §6º:** "O fator 'r' referente aos 2 (dois) primeiros meses de início de atividades será considerado
  **0,28**". Na prática, o Anexo III vale automaticamente nos dois primeiros meses.
- **Art. 22, §2º, II:** do 3º ao 13º mês, RBT12 = média aritmética da receita dos meses antecedentes ao mês anterior
  ao PA × 12.
- **Art. 26, §4º:** com mais de 2 e menos de 14 meses de atividade, a folha é anualizada pelo mesmo critério da receita.
- **Art. 22, §4º:** a partir do 14º mês, aplica-se a regra geral.
- A Res. 196/2026, no art. 7º, III, revogou os incisos I a III do §6º do art. 26 da Res. 140, que traziam a regra antiga
  de início de atividade.
- O §7º do art. 26 trata do cálculo após o 2º mês. Os incisos não estavam no texto consultado: conferir no DOU antes de citar.

### 4.5 Tabelas - Anexos III e V da Res. 140 (substituídos pela Res. 196/2026, art. 3º)
| Faixa (RBT12) | Anexo III nominal / dedução | Anexo V nominal / dedução |
|---|---|---|
| 1ª até 180.000 | 6,00% / 0 | 15,50% / 0 |
| 2ª até 360.000 | 11,20% / 9.360 | 18,00% / 4.500 |
| 3ª até 720.000 | 13,50% / 17.640 | 19,50% / 9.900 |
| 4ª até 1.800.000 | 16,00% / 35.640 | 20,50% / 17.100 |
| 5ª até 3.600.000 | 21,00% / 125.640 | 23,00% / 62.100 |
| 6ª até 4.800.000 | **32,90%** (2027-2028) e **33,00%** (2029 em diante) / 648.000 | **30,40%** (2027-2028) e **30,50%** (2029 em diante) / 540.000 |

**Partilha da 1ª faixa** (CBS no lugar de PIS/Cofins; IBS entra aos poucos no lugar do ISS):
| Ano | Anexo III CBS / IBS | Anexo V CBS / IBS |
|---|---|---|
| 2027-2028 | 15,43% / 0,17% | 16,96% / 0,19% |
| 2029 | 15,60% / 3,35% | 17,15% / 1,40% |
| 2030 | 15,60% / 6,70% | 17,15% / 2,80% |
| 2031 | 15,60% / 10,05% | 17,15% / 4,20% |
| 2032 | 15,60% / 13,40% | 17,15% / 5,60% |
| 2033 | 15,60% / 33,50% | 17,15% / 14,00% |

A alíquota total do anexo, escolhida pelo fator r, já contém CBS e IBS. Quanto ao ISS, a Res. 140, art. 21, III
(redação da Res. 196) limita o percentual efetivo a 5% e redistribui a diferença aos tributos federais e ao IBS da
mesma faixa.

## 5. Opção por IBS/CBS fora do DAS e efeito sobre o Fator R

- **Res. 140, art. 40-C** (incluído pela Res. 190): o optante pode apurar IBS e CBS pelo regime regular da LC 214.
  Nesse caso, essas parcelas não são cobradas no DAS.
- **Art. 22-A:** quem opta paga o DAS do art. 22 **deduzidas as parcelas de CBS e IBS da faixa**. O fator r continua
  escolhendo o anexo para o restante: IRPJ, CSLL, CPP e ISS ou ICMS.
- **Art. 40-D:** a opção é semestral e irretratável.
  - Semestre que começa em janeiro: opção de 1º a 30/09 do ano anterior.
  - Semestre que começa em julho: opção de 1º a 31/03.
  - Sem renúncia, a opção se mantém nos semestres seguintes (§1º).
  - Cancelamento (§2º, redação da Res. 196): de 1º a 30/11, para a opção de setembro, e de 1º a 31/05, para a de março.
  - Empresa nova faz a opção junto com a do Simples, com efeitos desde a inscrição no CNPJ (§§3º e 4º).
- **Art. 40-E:** quem recebeu ressarcimento de créditos de IBS/CBS no ano corrente ou no anterior fica impedido de
  recolhê-los pelo DAS (LC 214, art. 41, §5º).
- **Receita bruta:** os valores de IBS e CBS recolhidos no regime regular **não integram a receita bruta**
  (Res. 140, art. 2º, §5º, VIII, redação da Res. 190). Isso afeta o denominador do fator r.
- **Regime de caixa:** a Res. 140, art. 144-C (incluído pela Res. 196) manda o optante pelo regime de caixa em 2026
  levar os valores não recebidos até 31/12/2026 para a base de dezembro/2026. Isso aumenta a receita de 12/2026, que
  entra no RBT12 dos PAs de 2027.

## 6. Cálculo

```bash
S=.claude/skills/rof-fiscal-fator-r/scripts
python3 $S/fator_r.py --receitas receitas.csv --folhas folhas.csv --mes 2027-01 [--inicio 2026-10]
python3 $S/fator_r.py --simular --receita-mensal 8000 [--folha-mensal 2240] [--ano 2027]
```
- CSV com uma linha por mês, no formato `AAAA-MM;valor`. A folha já deve vir com FGTS e CPP recolhidos, pelo mês do pagamento.
- O script escolhe a regra pelo PA: até 12/2026 usa os 12 meses anteriores; a partir de 01/2027 usa os 12 meses
  antecedentes ao mês anterior. Aplica a regra de início de atividade, as tabelas do ano, o pró-labore mínimo e o DAS no III e no V.
- Pró-labore mínimo sem outra folha: o necessário para FS12 ≥ 0,28 × RBT12. Somar ao custo o INSS de 11% do sócio
  e o IRRF, e comparar o custo total, não só o DAS.

## 7. Como entregar
1. **Parecer técnico:** atividade → dispositivo (LC 123, art. 18, §...) → anexo; regra do período (seção 4.2 ou 4.3,
   com o artigo da Res. 140 e a resolução que deu a redação); cálculo; alertas.
2. **Resumo para o cliente:** se a atividade é ou não de Fator R, o pró-labore mínimo e até quando ele precisa ser
   pago, o DAS no III e no V e o que muda em 2027.
3. **Alertas obrigatórios:**
   - Atividade da nota diferente do CNAE.
   - Folha não declarada no eSocial ou na DCTFWeb.
   - Distribuição de lucros sendo usada como se fosse pró-labore.
   - r entre 0,28 e 0,30.
   - Aumento de pró-labore feito tarde demais para a janela de 2027 (X-2).
   - Divergência entre o texto da LC e o da resolução.
4. Se a analista firmar uma interpretação, registrar aqui na seção 3.4, com data e dispositivo.

## 8. Pendências de conferência no DOU
- Res. CGSN 196/2026: texto lido em réplica (LegisWeb), não no DOU, porque o in.gov.br estava fora do ar. Conferir as tabelas.
- Res. 140, art. 26, §7º: incisos não localizados.
- LC 123, art. 13, §§10 e 11, citados pela Res. 190 como base da opção por IBS/CBS: não aparecem no texto compilado
  do Planalto consultado. Conferir na LC 214/2025 (disposições finais) ou na LC 227/2026.
