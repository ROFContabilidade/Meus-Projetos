---
name: "analise-tributaria"
description: "ROF Contabilidade - ANÁLISE TRIBUTÁRIA de qualquer cliente (indústria, comércio, serviço): Lucro Real × Lucro Presumido × Simples Nacional (puro e híbrido), com a reforma tributária (CBS, IBS, Imposto Seletivo). Base pelos relatórios do Domínio (faturamento por acumulador, entradas nota a nota, balancete, EFD) ou XML/PGDAS; crédito de CBS/IBS nota a nota com o regime de cada fornecedor pelo CNPJ; créditos de ICMS, IPI e estoque; relatório de pontos de atenção do balanço (mútuo e IOF, distribuição de lucros, pró-labore, adiantamento de clientes, devoluções, pejotização, despesas de ligadas). Entrega PDF limpo para o cliente e Excel no Drive. Usar quando falarem em estudo, análise ou planejamento tributário, mudar ou comparar regime, sair ou entrar no Simples, Lucro Real, reforma tributária para cliente, pontos frágeis para reunião, proposta de estudo ou terceirização, ou pedirem para atualizar as regras tributárias."
---

# Análise tributária — Real × Presumido × Simples (puro e híbrido)

Postura: **analista experiente, não operacional**. Buscar os dados sozinho nas pastas e no Drive. Perguntar só o que tiver base e mudar o resultado. Com a Rosangela: conciso e cirúrgico. Para o cliente: **limpo, objetivo e conservador** ("eles se deslumbram" — número inflado volta contra nós).

| Arquivo | Uso |
|---|---|
| `references/regimes.md` | **Método**: base de receita, crédito nota a nota, fórmulas dos 4 regimes, o que fica fora da conta, conferências |
| `references/pontos-de-atencao.md` | Varredura do balancete com bases legais (mútuo/IOF, distribuição, pró-labore etc.) |
| `references/regras.json` | Fonte única de alíquotas e tabelas (Simples I–V, Fator R, presunções, Real, IOF, dividendos) |
| `references/reforma-2027.md` · `setores.md` | Regras de 2027; notas por setor (cafeteria/bebidas, indústria odonto-médica, serviços) |
| `references/honorarios.md` | Valores e formato de proposta aprovados |
| `scripts/dominio_faturamento.py` | FAT mensais do Domínio → acumuladores por mês + total de conferência |
| `scripts/credito_entradas.py` | Entradas do Domínio → crédito CBS/IBS nota a nota (regime pelo CNPJ) + Excel |
| `scripts/consulta_cnpj.py` | CNPJ: Simples/MEI, CNAEs, sócios |
| `scripts/motor/` · `gerar_simulador.py` | Modo pasta (XML/PGDAS/PDV, pequenos negócios) e simulador Excel |
| `scripts/html_para_pdf.js` | `node html_para_pdf.js /abs/entrada.html /abs/saida.pdf` (caminhos absolutos) |
| `modelos/` | `relatorio_estudo.html`, `pontos_atencao.html`, `grupos_acumuladores_exemplo.json`, proposta, mensagem, simulador |

## 1. Fluxo
1. **Identificar:** `consulta_cnpj.py` de todas as empresas do grupo. Conferir regime real × declarado, CNAEs × atividade, sócios em comum (limite do Simples somado), vedações.
2. **Coletar** na pasta do cliente (Drive `Arquivos RENATA Dominio/<empresa>` ou `Trabalho ROF › ESTUDOS TRIBUTÁRIOS`, id `1pkSKGYGLuEqaTzMPL9W5tUuFSfuXLPGJ`, com `<Empresa>/ENTRADA` e `/RESULTADO`; pequeno negócio com XML/PGDAS: `python3 scripts/motor/processar_pasta.py <scratchpad>/estudos`): FAT mensais, NF entrada mensais, balancetes (fim do ano anterior + último), ECD/ECF, EFD ICMS/IPI, folha (Extrato Mensal), guias. Baixar para o scratchpad. Pedir ao cliente só o que faltar.
3. **Receita:** `dominio_faturamento.py <pasta FAT> fat.json` → classificar os acumuladores de saída (tributada, isenta, revenda, exportação, serviço, devolução); conferir com o total do Domínio; anualizar.
4. **Crédito:** copiar `modelos/grupos_acumuladores_exemplo.json`, ajustar aos acumuladores da empresa e às exclusões, rodar `credito_entradas.py --entradas <pasta NF entrada> --grupos <json> --saida <pasta> [--cnpjs cadastro.json]`.
5. **Regimes:** montar o Excel do estudo (fórmulas vivas, amarelo = dado de entrada) pelas fórmulas de `regimes.md`; recalcular (`recalc.py` da skill xlsx) e conferir à mão.
6. **Pontos de atenção:** varrer os balancetes com `pontos-de-atencao.md`.
7. **Entregar** (seção 3) e responder em poucas linhas: regime mais barato, diferença, o que pesa, pendências.

## 2. Lições que valem para todo estudo
- **Fonte primária e do zero.** Nunca complementar análise de outra sessão ou de terceiros; refazer com as nossas bases.
- **Receita pelo faturamento mensal** (acumuladores), não pela DARF. Conferir com o Domínio centavo a centavo.
- **Crédito de CBS/IBS nota a nota**, nunca por % médio: fornecedor do Simples ≈ 1%, MEI zero, produto com redução proporcional, base sem ICMS/IPI. Plano de saúde, alimentação, veículo, despesas de ligadas e gastos não recorrentes ficam fora, listados.
- **Sem CNPJ ≠ pessoa física.** Rotular "CNPJ não localizado no relatório (sem crédito, por prudência)". Nunca afirmar o que não foi verificado.
- **Lucro Real** só com contabilidade fechada e confiável. Se a contabilidade do ano não estiver integrada (receita contábil ≠ fiscal), avisar a Rosangela e deixar o Real para depois.
- **Crédito de ICMS:** usar o saldo da planilha de controle do cliente + EFD; sem ressalvas que ninguém pediu.
- **Estoque (crédito 9,25%):** só matéria-prima + produto acabado.
- **Teste de robustez:** ano anterior completo e cenário sem evento atípico — dito em uma frase, não em tabela.

## 3. Entregáveis (para o cliente)
- **PDF do estudo** (2–3 págs., `modelos/relatorio_estudo.html`): resultado em caixa, comparativo, base, crédito nota a nota, créditos que pesam, outros pontos, bases.
- **Excel do estudo**, nesta ordem de abas: Comparativo · Base mensal (só receita) · Créditos CBS-IBS (resumo + fornecedor) · Estoque · Crédito ICMS · Se repetir [ano anterior] · Dados e regras.
- **PDF de pontos de atenção** (até 3 págs., `modelos/pontos_atencao.html`) para a reunião.
- **Não entra no material do cliente:** tabela de sensibilidade, linha "crédito que empata", números de ocorrência/protocolo, pendências internas, marca da ROF, assuntos do escritório.
- PDF: conferir com `pdftoppm -r 45 -png` (sem página quase vazia, sem quebra estranha).
- **Drive:** `create_file` com `base64Content: "sha256:<hash>:<caminho absoluto>"` e `disableConversionToGoogleType: true` na pasta do estudo; **trash da versão anterior** (só funciona em arquivo criado pelo conector). Mandar os links.

## 4. Regras atualizadas
Valores só de `regras.json`; `"status": "a_confirmar"` vira alerta. **Antes de cada análise**, olhar `atualizado_em`: com mais de 30 dias, ou havendo norma nova (Senado, CGSN, MP do IS), atualizar primeiro. Ao pedirem "atualizar as regras": pesquisar Senado (CBS), CGSN (PGDAS 2027, partilha, híbrido), MP do Imposto Seletivo, Receita (IOF, dividendos), SEFA-PR; atualizar `regras.json` e `reforma-2027.md`; listar o que mudou e quais estudos refazer.

## 5. Prazos e proposta
Opção pelo Simples até o último dia útil de janeiro; Presumido no 1º DARF de IRPJ; Real: estimativa mensal ou trimestral. Pedido do crédito de estoque até 30/06/2027.
Proposta de estudo ou terceirização: `references/honorarios.md` (1 página, só nosso valor + horas; sugestão ao cliente só no estudo).

## 6. Dados de cliente
Ficam só no Drive e no scratchpad, nunca no repositório (nada de CNPJ, nomes ou valores de cliente nos arquivos da skill).
