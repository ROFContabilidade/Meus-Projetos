---
name: rof-cadastro-reforma
description: Controle do cadastro de produtos para IBS/CBS 2027 das empresas do escritório. Usar ao pedirem planilha de ajuste de cadastro, mapeamento Simples/reforma, ou para saber o que já foi feito e quando.
---

# Cadastro IBS/CBS 2027: controle

## Onde está o controle
`Controle_Cadastro_IBS_CBS_2027.xlsx`, na mesma pasta do Drive de "Regime normal ou hibrido.xlsx".
Usar sempre o mais recente e manter só um: subir a versão nova e mandar a anterior para a lixeira.
Colunas: situação, data da planilha, arquivo, envio ao cliente, ajuste no sistema.
Situações: Não iniciada, Planilha salva, Enviada ao cliente, Ajustada no sistema, Sem nota emitida, Não precisa, Sem notas no Drive.
"Enviada" e "Ajustada" só quando a usuária disser.

## Como fazer cada empresa
1. Ler todas as notas de ENTRADA de janeiro a novembro que houver na pasta do cliente (DownloadDFe_*.zip, NFe.zip, notasXML, xml_nfe), sem repetir nota (paginar a busca até o fim: os meses antigos ficam nas subpastas, inclusive `full_AAAAMMDD_*.zip`). Fora: consumo, embalagem, material de propaganda, brindes, combustível e ingredientes. Indústria e marmoraria: os produtos vendidos saem das notas de venda, porque a entrada é matéria-prima.
   Quem salva na pasta do cliente e mantém o controle sou eu; a usuária não precisa clicar nem salvar nada.
2. Uma planilha por empresa, nunca misturar. Nome: `<código>_<Empresa>_Cadastro_NFe_2027.xlsx`, na pasta 2026 da empresa.
3. Abas: Parametros (CRT, CSOSN/CST, datas), Operacoes (CFOP, CST IBS/CBS, cClassTrib), Produtos (NCM e CEST de hoje e corretos, o que mudar).
4. Conferir cada NCM na tabela oficial antes de entregar. Sem o nome do escritório no material do cliente.
5. Atualizar o controle e o registro abaixo, com a data.

6. Só marcar "Sem nota emitida" depois de procurar na pasta inteira do cliente, todos os meses: cupons (NFC-e, `*-nfce.zip`), NF-e, DownloadDFe, XML solto, relatórios `Saídas.xls` e o nome pela razão social (ex.: Dona Maria = M C da Silva).

## Regras
- Simples puro: IBS/CBS nos documentos a partir de 01/03/2027, CRT 1, CST 000, cClassTrib 000001, cAtivSN 01 em venda e industrialização, sem destaque.
- Híbrido e regime normal: desde 01/01/2027; CBS 10,4%, IBS UF 0,05%, IBS Mun 0,05%; cobrança e fim do PIS/Cofins em 01/03/2027.
- Venda para outro estado a não contribuinte: 6107 (produção) ou 6108 (revenda).
- PR, alíquota 19,5%: consumidor final paga 19,5%; venda a contribuinte que revende ou industrializa tem carga de 12% (CST 51, diferimento 38,46%, cBenef PR830001).
- Veículos usados: CEST 25.003.00 (até 1.000 cm³, NCM 8703.21.00), 25.004.00 (até 1.500, 8703.22.10), 25.006.00 (até 3.000, 8703.23.10), 26.001.00 (moto, 8711).

## Registro
| Data | Empresa | Feito |
|---|---|---|
| 29/12/2026 | 164 FWL Indústria | Planilha de cadastro (híbrido) |
| 29/12/2026 | 147 SDM Compensados | Planilha salva |
| 29/12/2026 | 67 Ligiane | Planilha salva, com 19,5% e 12%; corrigir CRT para 3 já em janeiro |
| 29/12/2026 | 18 GL Car | Planilha salva; conferir notas 56 e 57 (11/2026) |
| 29/12/2026 | 23 Marca Metal | Planilha salva (notas de 07 a 10/2026) |
| 29/12/2026 | 148 Mundo Marceneiro | Planilha salva (entradas 03 a 11) |
| 29/12/2026 | 20 Aphrodite | Planilha salva (entradas 03 a 11) |
| 29/12/2026 | 1005 Miss Mohr | Planilha salva (entradas 02 a 11) |
| 29/12/2026 | 110 Cacau Ribeiro | Planilha salva (entradas 01 a 10) |
| 29/12/2026 | 85 Leticia Doces | Planilha salva, revenda (entradas 05 a 11) |
| 29/12/2026 | 80 LFE, 82 FWS, 161 UPEC | Planilhas salvas, pelas notas de venda (indústria) |
| 29/12/2026 | Controle | Criado com 27 empresas do Simples com venda de produto |
| 29/12/2026 | 15 Império Baggio | Planilha salva (entradas 02 a 11), revenda |
| 29/12/2026 | 75 A F Emerich, 115 G M | Planilhas salvas (entradas 08 a 11 e 09 a 11) |
| 29/12/2026 | 120 Guria Chic, 72 Loucos por Papelaria | Planilhas salvas (entradas 02 a 11 e 06 a 11) |
| 29/12/2026 | 34, 118 e 66 Óticas | Planilhas salvas (entradas 02/03 a 11) |
| 29/12/2026 | 25 Celular no Boleto | Planilha salva (vendas 08 a 11); NCM errado em todos os itens |
| 29/12/2026 | 39 Artsu | Planilha salva (compras e vendas 07 e 08) |
| 29/12/2026 | 64 LMP3 | Não precisa: só serviço |
| 29/12/2026 | 163 D M O | Sem pasta e sem notas no Drive |
| 30/12/2026 | 30 F.V.S | Planilha salva (vendas 12/2025 a 03/2026); SP sem ICMS-ST de cosméticos desde 01/04/2026 |
| 30/12/2026 | 156 Dona Maria | Planilha salva (cupons 09 a 11); refeição 5101, bebida com ST 5405/500 |
| 30/12/2026 | 97 L. Vitória | Planilha salva (cupons 12/2025 a 05/2026); cupom sai com NCM 00000000 |
| 30/12/2026 | 59, 150, 157 | Conferidas: não emitem nota de venda |
