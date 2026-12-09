---
name: rof-contabilidade-upec-usinagem
description: "UPEC USINAGEM E COMERCIO LTDA, CNPJ 64.847.331/0001-44, código 161 no Domínio, Simples Nacional - Anexo II (industrialização própria, com IPI no DAS), Pinhais/PR, mesmo grupo da FWL (empresa 164, sócia Fabiane Oliveira Demo). Lançamentos contábeis, conciliação bancária, conferência de folha, DAS e DCTFWeb, mútuo com a FWL e TXT Domínio. Usar quando mencionarem UPEC, UPEC Usinagem, o CNPJ 64.847.331/0001-44 ou a empresa 161, ou enviarem extrato, razão, balancete, folha, notas ou guias dela, sempre junto com o rof-analista."
---

# UPEC USINAGEM E COMERCIO LTDA (161)

**Siga o `rof-analista`.** Esta skill guarda só o que é desta empresa. Decisões tomadas ficam em `references/decisoes.md`: busque nele pelo favorecido ou pelo valor, sem ler o arquivo inteiro. Os dados da empresa estão em `references/empresa.json`. **Panorama (cadastro, grupo FWL, faturamento, DAS, entradas, folha, guias e pendências): `references/panorama.md`**. Consulte antes de classificar imposto, folha ou movimento de empresa do grupo.

Scripts de leitura dos relatórios do Domínio em `scripts/` (FAT/entradas `acomp_dominio.py` e `entradas_dominio.py`, folha `folha_extrato_mensal.py`, impostos `impostos_dominio.py`, razão, plano de contas, extrato e CNPJ), os mesmos da FWL.

Pasta do cliente no Drive: `Trabalho ROF/Contabilidade/Arquivos RENATA Dominio/161 - UPEC Usinagem/MM_AAAA/` com as subpastas `Relatorio` (FAT e NFS-e do Domínio, Bling), `Relatorios Claude` (folha, PGDAS-D, e-CAC, societário), `Doc's` (XML e DANFE) e `Guias` (DAS, Extrato do Simples, DARF).

## Perfil (o que muda a classificação)
- **Negócio real:** usinagem com venda de produção própria (CFOP 5.101/6.101, acumuladores 501 e 601, a prazo). Clientes: PKS Manufaturados (SC, cerca de metade da receita), Original Indústria Eletroeletrônica, Modelo Ferramentaria, WER Científica, Wafer.
- **Simples Nacional desde 02/02/2026, Anexo II** (decisão de 11/11/2026): no PGDAS-D usar "venda de mercadorias industrializadas pelo contribuinte", com IPI. Nunca "revenda". ICMS isento no PR (ME/EPP até R$ 360 mil). Regime de competência.
- **Receita do PGDAS-D = faturamento menos devoluções** (relatório FAT do Domínio, linha TOTAL). Se a declaração usar a receita bruta sem abater devolução, apontar.
- **Custo:** matéria-prima, mão de obra da produção (auxiliares, preparador, ajustador, supervisor, gerente industrial, qualidade), fretes de compra e manutenção de máquinas. Expedição, software (Tecnoponto, LWSA), recrutamento (C2) e honorários são despesa.
- **Compras:** em 10/2026 não houve compra de matéria-prima (cliente alertado). Mês com venda e sem compra = pergunta de onde veio o material (FWL sem nota = mútuo/remessa a regularizar).

## Notas fiscais (Bling)
- Venda de produção: 5101/6101, CSOSN 103, CST 49, sem destaque de IPI. Está correta no Bling.
- **Usinagem de peça do cliente = industrialização por encomenda: duas notas** (cobrança 5124/6124 ou 5125/6125, CSOSN 103; retorno 5902/6902 ou 5925/6925, CSOSN 400). Tabela completa, ajustes do Bling e a pendência da NF-e 79: `references/notas_industrializacao.md`.

## Contas
- Clientes **504** · Fornecedores **506** · serviço sem nota **362** (vigiada).
- Plano de contas, bancos e conta de mútuo com a FWL: **ainda não definidos** (Rosangela vai passar). Até lá, não gerar TXT.
- Integração fiscal e de folha feita pelo Domínio (RBA). O TXT do banco só baixa 504/506, impostos e folha.

## Regras fixas
1. **FWL IND MEC (42.089.203/0001-46, empresa 164) é do mesmo grupo: movimento sem nota é mútuo** (Rosangela, 10 e 11/11/2026). Recebimento da FWL: D Banco / C Mútuo a pagar – FWL. Pagamento à FWL: D Mútuo a pagar – FWL / C Banco (saldo invertido vai para Mútuo a receber – FWL). Com nota fiscal, 504/506. Conferir IOF do mútuo e pedir o contrato. Os lançamentos têm de espelhar os da skill `rof-contabilidade-fwl-industria`.
2. Grupo (contrato com a RBA): FWL, Jogo Rápido Usinagem (05.424.870/0001-01) e DMO Indústria (45.879.023/0001-56). Honorário único de R$ 2.450,00/mês para as 4: lançar na UPEC só a parte dela, com documento.
3. **Pró-labore da Fabiane: R$ 1.621,00/mês desde 09/2026** (INSS 11%, código 1099). Retirada da sócia = só PIX/TED para o CPF dela; o que passar do pró-labore líquido é distribuição de lucro (planilhas de sócio do cérebro). Conferir o teto do INSS somado com a FWL.
4. **Folha:** conferir pelo Extrato Mensal da Folha Mensal e do Adiantamento (40%), funcionário por funcionário. Consignado do Crédito do Trabalhador e pensão alimentícia descontados são passivo até o repasse (FGTS Digital / beneficiário). Empregados vieram de outra empresa do grupo: confirmar no eSocial antes de lançar rescisão com tempo anterior a 02/2026.
5. **DCTFWeb:** DARF com 1082 (INSS segurados), 1099 (pró-labore), 0561 (IRRF da folha, pelo mês do pagamento) e 1708 (IRRF de PJ). Dividir no lançamento: INSS a recolher, IRRF folha, IRRF de terceiros. A CPP patronal está no DAS (Anexo II), não na DCTFWeb. Conferir se o 0561 entrou: em 10/2026 o IRRF da folha (R$ 522,98) não apareceu na guia.
6. **IRRF de 1,5% nas notas de recrutamento da C2 Gestão (17.04):** a UPEC recolhe em DARF 1708 até o dia 20 do mês seguinte.
7. Conferir todo mês o DAS refazendo o cálculo pela tabela do Anexo II (RBT12 proporcional nos primeiros 12 meses: RBT12 ÷ meses de atividade × 12), com a parcela do ICMS isenta.

## Riscos abertos (decisão da contadora)
- Mesma sócia, endereço e atividade da FWL (excluída do Simples em 31/12/2025, com parcelamento de INSS retido e não repassado), empregados transferidos para a UPEC no Simples. Risco de sucessão ou grupo econômico e de questionamento do Simples (LC 123, art. 3º §4º e art. 29). Somar a receita das 4 empresas do grupo (limite R$ 4,8 mi).
- Rescisão de José Amarildo Stuber (09/2026, admitido em 2003) com FGTS rescisório zero: confirmar o tipo de desligamento.

## Pendências para lançar (atualizar ao receber)
Extratos bancários (OFX/XLS) de 10/2026 em diante · saldo de abertura (balancete 09/2026 ou da contabilidade de 02 a 08) · plano de contas da 161 · bancos · guia do FGTS Digital · situação de Izaias Ribeiro (sumiu da folha de 10 sem rescisão).
