# Método — como montar o comparativo dos regimes (2027)

Alíquotas e tabelas: `regras.json`. Tudo anual, em R$. Regra de ouro: **conservador e documentado**. Na dúvida, o crédito fica de fora e o débito entra.

## 1. Base de receita
- **Cliente no Domínio:** planilhas FAT mensais, aba "Empresa NN" (Resumo por Acumulador) → `scripts/dominio_faturamento.py`. Venda bruta − IPI − devoluções; conferir com o TOTAL do Domínio todo mês (diferença zero).
- **Separar o mix:** produção tributada × isenta de ICMS, revenda, exportação, serviços. Cada fatia tem tratamento próprio no DAS e na CBS/IBS.
- **Período:** últimos 12 meses fechados. Com menos meses, anualizar (× 12/n) e dizer isso.
- **Fora do padrão** (devolução atípica, venda única, mês parado): rodar também o cenário sem o evento e mostrar se o ranking muda.
- **Sem Domínio:** XML de NF-e/NFC-e, PGDAS-D, PDV → `scripts/motor/` (modo pasta).
- Conferir com o ano anterior fechado (balancete/ECD) como teste: "se repetir 2025".

## 2. Crédito de CBS/IBS das compras — nota a nota (`scripts/credito_entradas.py`)
Nunca estimar por percentual médio. O crédito é o que mais muda o resultado e o cliente vai perguntar.
1. Relatório de entradas de cada mês (Domínio, xlsx) → todas as notas: fornecedor, CFOP, acumulador, valor, ICMS, IPI.
2. Classificar por acumulador: insumos/industrialização, frete/energia/comunicação, uso e consumo, serviços tomados. **Não são compra:** devoluções de venda, remessas, retornos, consignação, simples faturamento duplicado.
3. CNPJ de cada fornecedor (do relatório, da chave da NF-e ou da lista) → regime pela consulta pública (minhareceita.org; BrasilAPI bloqueia em lote).
4. Alíquota do crédito por nota, sobre o valor **sem ICMS e IPI**:
   | Fornecedor | Crédito |
   |---|---|
   | Regime normal | CBS + IBS cheios (2027: 10,5%) |
   | Regime normal vendendo item com redução (ex.: Anexo IV −60%) | proporcional (4,2%) |
   | Simples Nacional | ≈ 1% (parcela CBS/IBS do DAS) |
   | MEI | zero |
   | CNPJ não localizado | zero, por prudência (rotular assim — **nunca "pessoa física"** sem provar) |
5. **Fora da conta:** plano de saúde, alimentação, veículos/uso pessoal (LC 214, art. 57), despesas de outras empresas do grupo, gastos não recorrentes (congresso anual, obra) — listar à parte com valor.
6. Mostrar ao cliente: resumo por regime do fornecedor + por grupo + tabela por fornecedor. Avisar meses de serviços ainda não escriturados.

## 3. Os regimes
**Débito CBS/IBS (Presumido, Real e híbrido):** receita × (1 − exportação) × [fatia com redução × (1 − redução) + resto] × (CBS + IBS). Cesta básica = zero; restaurante −40% (só regime regular).

**Lucro Presumido**
- IRPJ = receita × presunção × 15% + 10% sobre (base − R$ 240 mil); CSLL = receita × presunção CSLL × 9%. Comércio/indústria 8%/12% (≈ 2,28%); serviços 32%/32% (≈ 11,33% + adicional).
- + CBS/IBS (débito − crédito) + INSS patronal da folha (20% + RAT ajustado + terceiros ≈ 27,8%; pró-labore 20%) + ICMS/ISS do regime normal.
- Teto R$ 78 mi. Opção pelo 1º DARF do ano.

**Lucro Real** (comparar só com contabilidade confiável e completa)
- Lucro real = lucro contábil antes do IR + adições − exclusões − compensação de prejuízo fiscal (até 30% do lucro do período, Lei 9.065/1995, art. 15).
- IRPJ 15% + 10% acima de R$ 240 mil/ano; CSLL 9%. Prejuízo → IRPJ/CSLL zero.
- CBS/IBS **igual ao Presumido** a partir de 2027 (a não cumulatividade de PIS/COFINS acaba). A diferença entre Real e Presumido passa a ser **só IRPJ/CSLL** e a burocracia.
- Ganho típico: empresa com margem real baixa ou prejuízo. Pede: balancete mensal fechado, LALUR/LACS, estimativa mensal (balanço de suspensão) ou trimestral.
- Sem contabilidade confiável: dizer "Real fica para depois do ajuste do balanço" — não chutar.
- JCP: dedutível no Real (TJLP × PL); conferir a alíquota de IRRF vigente antes de usar.

**Simples Nacional puro**
- Efetiva = (RBT12 × nominal − dedução) ÷ RBT12, por anexo. DAS = soma por fatia de receita, tirando da partilha: ICMS da venda isenta/ST; CBS+IBS, IPI e ICMS da exportação.
- CPP dentro do DAS (exceto Anexo IV, que paga patronal à parte).
- Limite R$ 4,8 mi somando empresas dos mesmos sócios (LC 123, art. 3º, §4º); sublimite ICMS/ISS R$ 3,6 mi.
- Cliente PJ recebe só a CBS/IBS do DAS como crédito.

**Simples híbrido** (CBS/IBS por fora)
- DAS sem a parcela de CBS/IBS + CBS/IBS do regime regular (débito − crédito das compras). Só compensa quando os clientes são PJ que tomam crédito. Opção semestral — conferir janela no CGSN.

## 3.1 Entradas que mais erram — como apurar
- **Folha / INSS patronal:** Extrato Mensal da folha do ano. Patronal 2027 = média dos últimos meses estáveis × 12 + 13º (20% + RAT ajustado + terceiros sobre salários; 20% sobre pró-labore). Rescisões e meses atípicos fora da média. No Simples (Anexos I, II, III e V) esse valor some: a CPP vai para o DAS.
- **ICMS no regime normal:** EFD ICMS/IPI de cada mês, registros E110 (débitos, créditos, saldo credor) e E111 (ajustes). ICMS a recolher = E110 do período, não estimativa.
- **IPI:** saldo credor do E520; zera em 2027 (exceto ZFM) → ressarcimento do saldo de 31/12/2026.
- **Partilha do Simples:** `regras.json` traz a 5ª faixa de 2027 (Anexos I e II); em outra faixa, usar a partilha do anexo da LC 123 para a faixa e marcar "a confirmar" até o ato do CGSN de 2027.
- **Cenário "se repetir o ano anterior":** receita, devoluções, exportação e patronal do ano fechado (balancete/ECD); crédito de CBS/IBS = crédito nota a nota do período atual × (receita do ano anterior ÷ receita atual anualizada). Dizer isso na planilha.
- **Clientes PF × PJ:** % pela relação de saídas por CPF/CNPJ do destinatário; decide se o híbrido faz sentido.

## 4. O que fica fora da conta anual, mas pesa na decisão
- Crédito presumido sobre o estoque de 31/12/2026 (9,25%, LC 214, art. 381) — só fora do Simples; usar **só matéria-prima e produto acabado** (posição aprovada pela Rosangela), valor final pelo inventário.
- Saldo credor de ICMS e indébito: no Simples a conta gráfica acaba e o crédito para.
- Saldo credor de IPI de 31/12/2026: pedir ressarcimento (IPI zera em 2027).
- Clientes PJ: crédito de R$ X a cada R$ 100 comprados em cada regime.

## 5. Conferências antes de entregar
- Excel recalculado sem erro (`recalc.py`); 2–3 números refeitos à mão.
- Total da receita = Domínio; crédito = soma da tabela por fornecedor.
- Ranking testado nos cenários: base, ano anterior, sem evento atípico.
- Cada número do PDF existe no Excel com o mesmo valor (arredondado); cada valor do Excel tem fonte na aba "Dados e regras".
- Alíquotas conferidas com `regras.json` do dia (CBS, IBS, reduções, partilha) e itens "a confirmar" citados em "Bases".
- Nenhum dado afirmado sem verificação: regime de fornecedor só pela consulta; o que não foi achado é dito como "não localizado".
- Linha "crédito que empata" e tabela de sensibilidade: **uso interno**. No material do cliente, no máximo uma frase ("o Simples só ficaria mais barato se o crédito caísse abaixo de R$ X").
