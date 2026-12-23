# Roteiro mensal (Korp e DCK)

Um config por empresa e mês (copiar `config_korp_11-2026.json` ou `config_dck_modelo.json`).
Balancetes do mês vão para `trabalho/` (não vai para o git). Última visão do config = consolidado (ou a empresa única).

Rodar em ordem, de dentro desta pasta: `python3 -I pNN_....py config.json` (p06 recebe os PDFs).

| Passo | Script | Precisa de | Entrega |
|---|---|---|---|
| 1 | p01_conferir_balancete | balancetes do mês; extratos e relatório de serviços no config | PODE FECHAR ou a lista de erros; saldos invertidos |
| 2 | p02_ler_diario | Diário do mês (PDF) | notas x conta de despesa, pagamentos na 2230, lançamentos 0,01 |
| 3 | p03_resultado_acumulado | balancetes 01/01–fim do mês com "Desconsiderar Zeramento" marcado | resultado do ano; suspensão (só Lucro Real) |
| 4 | p04_dre_depara | balancetes do mês, plano de contas; `bi_hoje` e `ja_vinculadas` se houver DRE (BI) do sistema | DRE no modelo do cliente, De-Para e "Vincular contas" |
| 5 | p05_dre_explicada | balancetes do mês | PDF + Excel (DRE explicada e balancetes) para a pasta KORP\Balancetes |
| 6 | p06_centavos | diários e razões (PDF) | lançamentos a 1 centavo |

Julgamento (não é automático): classificar cada nota do passo 2 (seção 7-E da SKILL), adições e exclusões do passo 3,
conciliação bancária (seção 2), comentários do passo 5 (`comentarios` no config).

## Para a DCK (próxima)

- Pedir: balancete do mês e 01/01–fim do mês (Desconsiderar Zeramento), só empresa DCK; Diário do mês; extratos; relatório de serviços.
- Preencher no config: `extratos`, `faturamento` (valor e ISS), `mes`. Regime: Lucro Presumido (sem suspensão).
- Os passos foram testados com dados da Korp (inclusive em modo de uma empresa só); ainda não com balancete da DCK.
- `aliquotas`: confirmar PIS/COFINS da DCK no primeiro mês.
- Pendências conhecidas (seção 7): mútuo 3086 sem 50.000 + 30.000 + 85.000 na DCK; lançamento 154530 com 44,80 a mais no crédito.
