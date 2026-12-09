# Notas de industrialização por encomenda (usinagem de peça do cliente)

Validado com Rosangela em 08 e 09/12/2026, a partir da NF-e 79 (17/11/2026, PKS, R$ 592,18, CFOP 6125).

## Regra
- Peça é da UPEC (comprou o material e fabricou) = **venda de produção**, nota única 5101/6101.
- Peça é do cliente e volta para ele produzir ou vender = **industrialização por encomenda** (NF-e, IPI dentro do DAS, Anexo II). Sem ISS (STF, Tema 816).
- Conserto ou serviço para uso final do cliente = **NFS-e de Pinhais**, ISS, Anexo III.
- Industrialização sempre tem **duas notas de saída**: cobrança + retorno das peças. E uma **entrada**: a remessa do cliente (ou do fornecedor dele).

## Tabela de CFOP e CSOSN
| Situação | No PR | Fora do PR | CSOSN | PIS/COFINS | IPI |
|---|---|---|---|---|---|
| Cobrança, peças enviadas pelo próprio cliente | 5124 | 6124 | 103 | CST 49 | sem destaque (CST 99) |
| Cobrança, peças vindas direto do fornecedor do cliente | 5125 | 6125 | 103 | CST 49 | sem destaque (CST 99) |
| Retorno das peças do cliente | 5902 | 6902 | 400 | CST 49 | CST 55, valor zero |
| Retorno das peças do fornecedor (conta e ordem) | 5925 | 6925 | 400 | CST 49 | CST 55, valor zero |
| Entrada das peças do cliente (remessa 5901/6901) | 1901 | 2901 | — | — | — |
| Entrada das peças do fornecedor (remessa 5924/6924) | 1924 | 2924 | — | — | — |

CSOSN 103 vale enquanto a receita do ano ficar até R$ 360 mil (isenção do PR para ME/EPP). Passando, rever o código.
Retorno: mesma quantidade e valor da nota de remessa, com a chave dela e o texto "Retorno de mercadoria recebida para industrialização pela NF nº ___, de __/__/____". Não gera contas a receber nem entra no faturamento.

## Bling (Cadastros > Naturezas de operação)
- "Venda de produção": correta (6101, CSOSN 103, CST 49). Não mexer.
- "Industrialização para terceiros": estava com nome "efetuada **por** terceiros", CFOP 6125, CSOSN 400 e CST 01. Corrigir para "efetuada **para** terceiros", 5124/6124, CSOSN 103, CST 49.
- "Retorno de industrialização": criar (5902/6902, CSOSN 400, CST 49, IPI CST 55, sem financeiro).

## Conferência ao receber notas da UPEC
1. CFOP 5124/6124/5125/6125 sem a nota de retorno (5902/6902/5925/6925) e sem a remessa do cliente = pendência.
2. CSOSN 400 ou CST 01 em nota de cobrança = erro de cadastro no Bling.
3. No Domínio, criar acumulador próprio para 5124/6124/5125/6125 (receita de industrialização, Anexo II, contra 504). O retorno não é receita.

## Situação da NF-e 79 (em aberto)
Informativo e fluxograma enviados ao cliente (Informativos/ no repositório Meus-Projetos). Aguardando: confirmação de que é industrialização, origem das peças (6124 ou 6125), nota de remessa da PKS e nota de retorno.
