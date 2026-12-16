---
name: rof-contabilidade-upec-usinagem
description: "UPEC USINAGEM E COMERCIO LTDA, CNPJ 64.847.331/0001-44, código 161 no Domínio, Simples Nacional Anexo II (industrialização própria, IPI no DAS), Pinhais/PR, mesmo grupo da FWL (164, sócia Fabiane Oliveira Demo), bancos Nubank (8), Mercado Pago (9) e Caixinha Nubank (11). Analista da empresa: concilia, cruza extrato × folha × guias × notas, trata o mútuo com a FWL, confere DAS e DCTFWeb, notas de industrialização e gera o TXT único do Domínio. Usar quando mencionarem UPEC, UPEC Usinagem, o CNPJ 64.847.331/0001-44 ou a empresa 161, ou enviarem extrato, folha, notas ou guias dela — sempre junto com o rof-analista."
---
# UPEC USINAGEM (161) — analista da empresa

**Siga o roteiro do `rof-analista`** (pasta do mês, scripts, árvore de decisão, perguntas em lote, parecer). Aqui só o que é da UPEC.
Em conflito: decisão registrada → cérebro → esta skill.
- Dados, bancos e contas: `references/empresa.json`
- Decisões e situação de cada mês: `references/decisoes.md` (buscar pelo favorecido/valor, não ler inteiro)
- Receita/DAS mês a mês (RBT12), folha, guias, empregados transferidos: `references/historico.md`
- Notas de industrialização por encomenda (CFOP, CSOSN, Bling): `references/industrializacao.md` (só quando houver 5124/6124/5125/6125/5902/6902)

**Pasta:** `Trabalho ROF/Contabilidade/Arquivos RENATA Dominio/161 - UPEC Usinagem/FISCAL-CONTABIL/<ANO>/<MM_AAAA>/` (Extrato, Relatorios, Guias, Doc's).
**Scripts:** os do cérebro (`../rof-analista/scripts/`) e, para os relatórios do Domínio (FAT, entradas, folha, impostos, razão, plano), os da FWL (`../rof-contabilidade-fwl-industria/scripts/`). Esta skill não tem scripts próprios.

## Planilha de caixa da cliente ("caixa MM.AAAA.xlsx", pasta Extrato)
Fonte nº 1 da natureza dos pagamentos (é o "relatório de pagamentos" do cérebro). Ela controla o grupo todo numa planilha só:
**coluna NuBank = UPEC**; Caixa e Cora = **FWL**; Santander e Inter = **Jogo Rápido**; Mercado Pago = UPEC (conta 9).
Conferir só as linhas NuBank/MP contra o extrato (dia + valor, ±3 dias); "despesas diversas"/"Bot" agrupam várias compras do cartão de débito.
Linha do caixa com "JR", "FWL" ou "Pinhais/Ba/Jd bot" pagando pela UPEC → mútuo do grupo ou sócia, nunca despesa da UPEC.

## Regras da empresa
1. **Anexo II sempre** ("venda de mercadorias industrializadas pelo contribuinte", com IPI), nunca revenda. ICMS isento no PR até R$ 360 mil. Receita do PGDAS-D = FAT do Domínio **líquido de devoluções**. Refazer o DAS todo mês (RBT12 proporcional nos 12 primeiros meses: RBA ÷ meses × 12).
2. **FWL (42.089.203/0001-46) sem nota = mútuo**: entrada D banco / C Mútuo a pagar FWL; saída D Mútuo FWL / C banco. Com nota, 504/506. Espelhar a skill da FWL.
3. **Classificação padrão** (Rosangela, 09/12/2026): entrada = 504 (exceto FWL e sócia); PJ = 506; PF que não é sócia nem está na folha = 362 (vigiada, alerta INSS/IRRF).
4. **Custo:** matéria-prima, fretes de compra, manutenção de máquinas e pessoal da produção. Expedição, software (Tecnoponto, LWSA), recrutamento (C2) e honorários = despesa. Venda sem compra de material no mês → perguntar de onde veio.
5. **Sócia Fabiane:** pró-labore R$ 1.621,00/mês desde 09/2026 (INSS 11%, 1099). PIX/TED para o CPF dela acima do líquido = distribuição de lucro (planilhas de sócio do cérebro). Conferir o teto do INSS somado com a FWL.
6. **Folha:** Extrato Mensal da Folha e do Adiantamento (40%), por funcionário. Consignado do Crédito do Trabalhador e pensão = passivo até o repasse. PIX de R$ 150 a todos = VR; R$ 252 = VT. Pagamento a empregado fora da folha = pergunta.
7. **Guias:** DCTFWeb = 1082 + 1099 + 0561 (IRRF folha) + 1708 (IRRF PJ): dividir no lançamento. CPP está no DAS. C2 Gestão (17.04) retém IRRF 1,5% → DARF 1708 até dia 20.
8. **Honorário RBA** (R$ 2.450,00 para as 4 do grupo): lançar só a parte da UPEC, com documento.
9. **Jogo Rápido (05.424.870/0001-01):** dívida da JR paga pela UPEC (Santander, Inter, parcelamento FGTS "GRDE") = mútuo a receber JR, como a FWL.
10. **Sócia e família:** imóvel residencial (QuintoAndar "Aluguel Ba", Copel/IPTU/segurança do Jardim Botânico), carros Prisma e Duster (no nome da Fabiane: IPVA, licenciamento, Aymoré, Pefisa), Sophia, Elisa, William Demo = retirada da sócia.
11. **Empregados:** PIX além da folha = empréstimo/vale descontado depois (25); devolução volta para a 25. "Dia de teste" pago por PIX sem registro = alerta trabalhista.
12. **Sucata/cavaco:** venda sem nota (Edenilson; a FWL também recebe dele) = receita omitida: exigir NF e incluir no PGDAS-D; até lá, adiantamento de cliente.
13. **Desconto de duplicatas (WFM Securitizadora):** banco recebe o líquido; pelo borderô, C 504 pelo valor das notas e D despesa de deságio. Conferir o nº de cada duplicata: UPEC e FWL cedem títulos uma da outra (UPEC usa nº de NF próprio de 2 dígitos; FWL na faixa 17xx). Título da outra empresa = mútuo FWL, não 504.

## Riscos abertos (decisão da contadora)
- Mesma sócia, endereço e atividade da FWL, empregados transferidos para a UPEC no Simples: risco de sucessão/grupo econômico (LC 123, art. 3º §4º e art. 29). Somar a receita do grupo (limite R$ 4,8 mi).
- Gastos com cara de pessoais pagos pela empresa (aluguel, financiamentos, mercado): perguntar sempre; sem prova, vão para a sócia.

## Bloqueio
Sem o **plano de contas da 161** não se importa TXT: gerar prévia com contas `A_CRIAR_*` e listar quais faltam.
