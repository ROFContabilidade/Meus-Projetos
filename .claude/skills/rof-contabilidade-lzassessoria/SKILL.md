---
name: rof-contabilidade-lzassessoria
description: "LZ ASSESSORIA ESPORTIVA LTDA, CNPJ 68.396.130/0001-29, código 1010 no Domínio, Simples Nacional - Anexo V com estratégia de Fator R (personal trainer). Lançamentos, conciliação Nubank + RDB, baixa do pró-labore e TXT Domínio. Usar quando mencionar LZ, LZ Assessoria, Lucas Zen, o CNPJ 68.396.130/0001-29, a empresa 1010, ou enviar extrato, folha ou guias dela — sempre junto com o rof-analista."
---
# LZ ASSESSORIA ESPORTIVA (1010)

**Antes de tudo, siga o roteiro do `rof-analista` (cérebro).** Esta skill só traz o que é da LZ.
- Dados e contas: `references/empresa.json`
- Favorecido → conta: `references/classificacao.md` (buscar pelo nome, não ler inteiro)
- Decisões já tomadas (não perguntar de novo): `references/decisoes.md`

**Pasta do mês:** Drive `1010 - LZ Assessoria/Fiscal_Contabil/MM_AAAA/Extrato` (OFX + CSV + PDF do Nubank).
Guias e recibo do pró-labore: `Folha de PGTO/MM_AAAA`. Use o **OFX**; o PDF só se faltar.

## Particularidades (o que foge do padrão ROF)

1. **Conta Nubank fica sempre em R$ 0,00.** Todo crédito vai automático para o RDB e todo pagamento
   sai de um resgate. Saldo inicial = saldo final = 0 → conferência: créditos = débitos do extrato.
   Toda "Aplicação RDB" (D 11 / C 8) e todo "Resgate RDB" (D 8 / C 11) entram no TXT, linha a linha.
2. **RDB conferido pelo "Extrato de Rendimentos - Caixinhas PJ" do Nubank** (PDF mensal, na pasta do mês).
   Todo resgate, inclusive de centavos, é D 8 / C 11. Rendimento só pela coluna "Rendimento" do
   extrato RDB → D 11 / C 432 (IR retido no resgate → D 369 despesa financeira / C 432, rendimento bruto; nunca 2.1.4.01.008. IOF → despesa bancária). Fechamento obrigatório:
   saldo da conta 11 = "Saldo no final do período" do extrato RDB (30/09/2026 = R$ 291,61; 31/10/2026 = R$ 39,03). Arquivo: `Extrato_RBD_MM.AA.pdf`.
3. **Pró-labore com Fator R:** o valor muda (07 e 08/2026 = 2.000; 09 e 10/2026 = 2.800). **Não perguntar**:
   ler o recibo de pagamento da folha em `Folha de PGTO`. A provisão (D pró-labore / C 188 e C 191)
   vem da **folha integrada do Domínio** — o TXT do banco **não** provisiona, só baixa.
4. **Retiradas do Lucas (pró-labore pago no mês seguinte):** no mês N, os PIX ao Lucas baixam primeiro,
   em **188**, o **líquido do pró-labore de N−1 lido no recibo da folha** (`Folha de PGTO/MM_AAAA`);
   o que passar vai para **526** (retirada/adiantamento ao sócio).
   ⚠️ **EXCEÇÃO ÚNICA — só 11/2026:** em vez do líquido de 10, baixar o **saldo total da 188 em 31/10/2026
   = R$ 4.272,00** (inclui o pró-labore de 07/2026, que nunca foi pago); a diferença vai para 526.
   **De 12/2026 em diante volta a regra normal** (líquido de N−1 pelo recibo da folha).
   PIX do Lucas **da conta Nubank pessoal dele** de volta para a empresa = devolução → C 526.
5. **DAS** pago no mês N = competência N−1 → D 479; conferir valor com a guia `DAS_LZ_MM.AA.pdf`.
   **DARF 1099** (INSS do pró-labore) → D 191; conferir com `DARF INSS.pdf`.
6. **Fator R:** depois de lançar, somar pró-labore 12 meses ÷ receita 12 meses. Abaixo de 28%
   → alerta no parecer (fica no Anexo V), com sugestão do pró-labore mínimo para o próximo mês.

## Leiaute TXT (único por mês, ordem de data)
```
|0000|68396130000129|
|6000|X||||
|6100|DD/MM/AAAA|DEBITO|CREDITO|VALOR||HISTORICO EXATO DO EXTRATO||||
```
Nome do arquivo: `LZ_ASSESSORIA_MM_AAAA.txt`, salvo na pasta do mês.

## Entrega obrigatória todo mês: TXT + planilha de retiradas para leigo
Nunca entregar o TXT sozinho. Junto vai **sempre** a planilha `LZ_Retiradas_Socio_AAAA.xlsx` (ano inteiro,
atualizada com o mês), escrita para quem não é contador entender:
`python scripts/planilha_retiradas_lz.py references/empresa.json LZ_Retiradas_Socio_AAAA.xlsx "08/2026=TXT_08" "09/2026=TXT_09" ...`
- Aba **Resumo**: um mês por linha: pró-labore bruto, INSS, líquido, total que saiu para o sócio,
  devolvido, quanto foi pró-labore, quanto foi além (adiantamento a acertar com lucros) e saldo acumulado,
  com um quadro "COMO LER" em palavras simples.
- Aba **Cada PIX**: cada transferência com "De → Para" e o que significa.
Antes de rodar, atualizar `empresa.json → socios[0].pro_labore` com o recibo da folha do mês.
Junto, em texto curto na conversa: total recebido no mês (base da NF) e total retirado pelo sócio.

## Gerar o TXT (script)
CSV `data|histórico|valor` do `_extrato.md` → 
`python scripts/gera_txt_lz.py <mes.csv> LZ_ASSESSORIA_MM_AAAA.txt <líquido do pró-labore de N−1 (em 11/2026: 4272.00)> <saldo 11 inicial> <último dia DD/MM/AAAA>`
Ele aplica as regras acima, confere créditos = débitos, mostra o saldo final da 11 (comparar com o extrato RDB),
o total recebido (base da NF) e as retiradas do Lucas (188/526). Referência: 11/2026 (exceção) → `4272.00 39.03 30/11/2026`; 12/2026 em diante → líquido de N−1 do recibo.
