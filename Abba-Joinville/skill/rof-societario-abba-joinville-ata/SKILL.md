---
name: "rof-societario-abba-joinville-ata"
description: "Atas, diretoria, conselho fiscal, reeleição e estatuto da Comunhão Cristã Abba Joinville (empresa 1008). Usar para a parte societária da Abba, não para lançamentos contábeis."
---

# Abba Joinville – Societário (Atas e Cargos)

## Leitura de Arquivos (padrão ROF, economia de tokens)

Regra obrigatória antes de abrir qualquer documento (validado por Rosangela, 29/10/2026). Ler sempre na ordem:

1. **MD** (`.md`): ler direto.
2. **OFX ou XML**: ler direto ou pelo script da skill.
3. **Planilha** (`.xlsx`, `.xls`, `.csv`): ler pelo script da skill.
4. **PDF**: **nunca abrir o PDF direto** (gasta muitos tokens). Antes:
   - se esta skill tem script que lê aquele PDF (ex.: `extrato_dominio.py ler`), usar o script;
   - senão, converter: `python scripts/ler_documento.py converter <arquivo.pdf>` (o `.md` fica salvo ao lado do PDF) e ler o `.md`.
5. **Nada funcionou** (PDF escaneado, conversão vazia): **parar e avisar a Rosangela**; não ler o PDF direto.

Para uma pasta inteira: `python scripts/ler_documento.py escolher <pasta>` mostra o que ler, na ordem, e o que ignorar (ex.: se existe `Entradas.xlsx`, o `Entradas.pdf` é ignorado).

## Entidade
- COMUNHAO CRISTA ABBA JOINVILLE, CNPJ 51.214.297/0001-29, código 1008 no Domínio.
- Organização religiosa sem fins lucrativos, prazo indeterminado, imune (CF art. 150, VI, b).
- Sede (local obrigatório das assembleias): Rua Eugênio Ernesto Kunde, 1015, Pirabeiraba, Joinville-SC, CEP 89239-000.
- Fundação: 08/10/2022.
- Pasta: G:\Meu Drive\Trabalho ROF\Contabilidade\Arquivos ROF Dominio\1008_Abba Joinville\Societario (Drive, pasta id 1gag1Ci8j_3jsguVTSYOGaYd-TiXpA0Pp)
  - Estatuto Abba Joinville SC_Outubro 2022.docx (estatuto de 08/10/2022)
  - Ata de reunião da Assembleia da Comunhão Cristã Abba Joinville (1).docx (AGO 07/12/2025)
  - Parecer_Abba_Joinville_Permanencia_Cargos.docx (1ª versão, 20/10/2026, só com a ata)
  - Contrato de Honorarios.pdf
  - Doc's Representante (documentos do presidente)
- Lançamentos contábeis e extrato ficam com a skill rof-contabilidade-abba-joinville.

## Composição eleita na AGO de 07/12/2025 (mandato 01/01/2026 a 31/12/2026)

Diretoria:
| Cargo | Nome |
| --- | --- |
| Presidente (representante no CNPJ) | Jaime Wilson Kramm Rodel |
| Vice-Presidente | Almir Amaro dos Reis |
| 1ª Secretária | Sara Jane Rödel |
| 2ª Secretária | Jessica Kamille Medeiros Tromm |
| 1ª Tesoureira | Daniele Pereira de Souza Santos |
| 2ª Tesoureira | Claudia Lima de Oliveira |

Conselho Fiscal (pelo texto da ata: 2 titulares e 3 suplentes):
| Posição | Nome |
| --- | --- |
| Titular | Deivid Daniel Tromm |
| Titular | Sandro de Oliveira |
| Suplente | André de Souza Santos |
| Suplente | Roseli Rebelo dos Reis |
| Suplente | Livia Herminia de Araujo e Silva Moura |

## Estatuto de 08/10/2022 – regras principais
- Art. 9º, § 1º: Presidente = sempre o Pastor líder do Grupo Familiar Abba Joinville, mandato de 5 anos, "podendo ser prorrogáveis, enquanto bem servir". Demais membros da Diretoria e do Conselho Fiscal: mandato de 1 ano (janeiro a dezembro), "podendo permanecer na função caso o Presidente assim o desejar". O Presidente escolhe os membros da Diretoria (ver também art. 7º, II).
  - NÃO há limite de reeleição, rodízio nem impedimento por parentesco.
  - Mandato do Presidente contado da fundação: 08/10/2022 a 07/10/2027. A ata de 2025 registrou 1 ano (errado). Prorrogação precisa ser aprovada e registrada em ata antes de 07/10/2027; o estatuto não diz quem aprova.
- Art. 9º, § 2º, V, e § 6º, II: Presidente movimenta contas bancárias assinando em conjunto com o Tesoureiro.
- Art. 9º, § 8º: Conselho Fiscal com 8 membros = 4 da Diretoria + 4 indicados pela Assembleia (maiores de 18); suplentes = 2 da Diretoria + 2 da Assembleia. Mandato 1 ano. Compete: parecer anual sobre as contas à Assembleia e sugestões sobre os registros contábeis. Não existe cargo de "Presidente do Conselho Fiscal".
- Art. 11: AGO sempre no 1º trimestre do ano civil (jan a mar), convocada pelo Presidente com edital afixado no quadro de avisos da sede com 8 dias de antecedência e pauta. AGO aprecia o parecer do CF, aprova o balanço e elege titulares e suplentes do CF. AGE: mesmo prazo e forma.
  - Votam só membros efetivos civilmente capazes; sem procuração.
  - Quórum: 1ª convocação metade mais um dos membros efetivos; 2ª convocação, 30 minutos depois, qualquer número.
  - Presidente da Diretoria preside; 1º Secretário secretaria. Deliberações por maioria dos presentes. Assembleias só na sede. Atas registradas no RCPJ de Joinville.
- Art. 12: votam-se obrigatoriamente em AGE: destituição de administradores, alteração do estatuto, aprovação do parecer do CF/balanço/contas (contradiz o art. 11, § 4º) e dissolução.
- Art. 16: na dissolução, patrimônio vai para a Comunhão Cristã ABBA (CNPJ 00.395.488/0001-01) ou igrejas filhas.

## Divergências da ata de 07/12/2025 com o estatuto
1. AGO feita em dezembro (estatuto exige 1º trimestre).
2. CF com 5 membros, todos da Assembleia (estatuto: 8, metade da Diretoria).
3. Presidente eleito para 1 ano (estatuto: 5 anos).
4. Diretoria "eleita" pela assembleia (estatuto: escolhida pelo Presidente; a ata deve citar a indicação).
5. Quórum sem número de membros efetivos nem de presentes; lista não anexada.
6. Cita "Presidente do Conselho Fiscal" (cargo não previsto).
7. Contas: pauta jan a nov x parecer "ojaneiro a dezembro"; sem valores; dezembro/2025 sem aprovação formal.
8. Erros: mandato sem o "a" ("01/01/2026 31/12/2026"); Daniele sem e-mail e com telefone igual ao de Jessica; André com CPF incompleto (315.464.780-9) e "40 nos"; telefone da Livia (47) 9903-8700 parece com dígito a menos.

## Proximidade (mesmo endereço) entre Conselho Fiscal e Diretoria
- Sandro de Oliveira (CF titular) – proximidade com Claudia (2ª Tesoureira). Ponto mais sensível.
- André de Souza Santos (CF suplente) – proximidade com Daniele (1ª Tesoureira).
- Deivid Daniel Tromm (CF titular) – mesmo endereço de Jessica (2ª Secretária).
- Presidente Jaime e 1ª Secretária Sara – mesmo endereço.
- Estatuto não proíbe. Recomendação: titulares do CF sem proximidade com as tesoureiras; Roseli e Livia como titulares; Sandro passa a suplente; André permanece suplente.

## Parecer ao cliente – versão final (21/10/2026)
Consulta: pessoas há tempo nos mesmos cargos podem continuar? Há prazo máximo?
Resposta: SIM, podem continuar. Nem a lei nem o estatuto limitam mandatos ou reeleições (art. 9º, § 1º).

Arquivo: Parecer_Abba_Joinville_Permanencia_Cargos_v2.docx (+ PDF), no papel timbrado da ROF, 2 páginas.

Como a Rosangela quer o parecer (respeitar nas próximas versões):
- Formato carta: "Joinville, 21 de outubro de 2026." à direita; "À Comunhão Cristã Abba Joinville / CNPJ / A/C Pastor Jaime Wilson Kramm Rodel, Presidente"; Assunto; "Prezado Pastor Jaime,"; fecho "Atenciosamente," e assinatura "Rosangela de O. Furtado da Silva / ROF Contabilidade".
- Abertura deve dizer que a análise teve como base SOMENTE a ata da AGO de 07/12/2025 e o Estatuto Social de 08/10/2022. Não citar o primeiro parecer nem "substitui o anterior".
- Seções que ficam: Resposta à consulta; Situação de cada cargo (tabela Cargo | Nome | Observação, na página 2); parágrafo de proximidade com as tesoureiras; Conclusão curta; frase "Este parecer tem caráter orientativo e foi elaborado com base na ata de 07/12/2025 e no Estatuto Social de 08/10/2022."
- Seções EXCLUÍDAS a pedido (não recolocar no parecer): "O que o estatuto pede e a ata de 2025 não seguiu", "Pontos do próprio estatuto", "Sugestão para a renovação de 2027". Esses pontos ficam só como controle interno (seções acima).
- Usar a palavra "proximidade" (não "mora no mesmo endereço"):
  - Sandro: "Por ter proximidade com a 2ª Tesoureira, sugerimos que passe a suplente."
  - André: "Por ter proximidade com a 1ª Tesoureira, sugerimos que permaneça como suplente."
  - "recomendamos que os titulares do Conselho não tenham proximidade com as tesoureiras."
- Pendências do documento: rodapé do timbrado sem endereço/telefone/e-mail/CNPJ (modelo tem campos em branco; foi deixado só "ROF CONTABILIDADE"); confirmar cidade (Joinville) e se inclui CRC na assinatura.

### Fundamentação constitucional – como explicar (texto aprovado)
O "impede" do texto vem da própria CF, mas não é absoluto. Explicação:
- Art. 5º, VI: liberdade de crença e livre exercício dos cultos.
- Art. 5º, XVIII: criação de associações independe de autorização, "vedada a interferência estatal em seu funcionamento".
- Art. 19, I: veda ao poder público "embaraçar-lhes o funcionamento" (igrejas).
- CC art. 44, § 1º: livre criação, organização, estruturação interna e funcionamento; poder público não pode negar registro.
- Na prática: o Estado não decide a organização interna (quem ocupa cargos, por quanto tempo, quantas reeleições). Mas a igreja continua sujeita às leis em geral: registro de estatuto e atas no cartório, contabilidade e obrigações acessórias à Receita (mesmo imune), leis trabalhistas/previdenciárias se tiver empregados, alvará e normas municipais. O cartório pode recusar ata que descumpra o próprio estatuto (não é interferência).
- Redação sugerida para o parecer:
  "Do lado da lei, a Constituição Federal (art. 5º, VI e XVIII, e art. 19, I) assegura a liberdade de organização religiosa e não permite que o poder público interfira na forma como a igreja se organiza internamente, como a escolha dos dirigentes e a duração dos mandatos. A igreja continua sujeita às obrigações legais em geral, como o registro das atas em cartório e as obrigações contábeis e fiscais."

Outras bases: CC art. 54, V e VI (por analogia – estatuto define escolha dos administradores, lei não fixa prazo); CF art. 150, VI, b (imunidade não depende de troca de diretoria); Lei 6.015/1973, arts. 114 e 121 (registro no RCPJ); limites de reeleição de outras leis (ex.: entidades esportivas com recurso público) não se aplicam.

## AGO e AGE juntas (renovação 2027) – controle interno (SUPERADO: Rosangela decidiu fazer só a AGO de 13/12/2026, ver abaixo)
- AGO = assembleia anual obrigatória (contas e eleição do CF, 1º trimestre). AGE = assuntos especiais (estatuto, destituição, dissolução, prorrogação do Presidente).
- Juntas = mesmo dia, um edital, uma lista de presença, uma ata com duas partes. Resolve a contradição art. 11, § 4º x art. 12, III (contas votadas nas duas).
- Minutas prontas (scratchpad, não salvas no Drive): Edital_AGO_AGE_Abba_Joinville_2027.docx e Minuta_Ata_AGO_AGE_Abba_Joinville_2027.docx.
  - Data sugerida 10/01/2027 (domingo), 9h30 1ª convocação / 10h00 2ª, na sede; edital afixado em 27/12/2026 (prazo mínimo 02/01/2027).
  - Pauta AGO: contas jan-dez/2026 + parecer CF; ratificação de dez/2025; eleição do CF (8 membros) 2027; referendo da Diretoria indicada pelo Presidente.
  - Pauta AGE: aprovação das contas (art. 12, III); prorrogação do mandato do Presidente de 08/10/2027 a 07/10/2032.
  - CF sugerido: Assembleia – titulares Roseli e Livia; suplentes Deivid e Sandro ou André. Diretoria – titulares Almir e Sara ou Jessica; suplentes a outra secretária e o Presidente. Tesoureiras fora do CF.
- Alteração estatutária sugerida a médio prazo (com advogado): CF sem membros da Diretoria e sem proximidade com tesoureiros; corrigir art. 12, III; permitir AGO de eleição em dezembro; definir quem aprova a prorrogação do Presidente; corrigir caput do art. 9º.

## Pendências gerais
- Confirmar com o cliente se o estatuto de 08/10/2022 é a versão registrada (sem alterações) e se a ata de 07/12/2025 foi registrada.
- Salvar parecer v2 na pasta Societario.
- Preencher dados da ROF no rodapé do timbrado.

## Papel timbrado ROF
- Modelo atual: "Papel_timb. ROF_ 10.2026.docx" (Drive id 1ekrT_RGDY4ZqXXmM4C75o0HZjYIUFfPA). Cabeçalho = imagem faixa azul-marinho com logo ROF dourada; rodapé com linha dourada e "ROF CONTABILIDADE" (linhas de endereço/telefone/CNPJ ainda com campos em branco – remover ou preencher).
- Cores: texto 1F2937, títulos 0E1A2E, dourado D4AF37. Fonte Calibri 11. Margens do modelo (topo 2700 twips, laterais 1600).
- Gerar o documento abrindo o modelo com python-docx, limpando o corpo e mantendo cabeçalho/rodapé.

## Forma de trabalho
- Pareceres para o cliente: linguagem simples, sem cara de IA (texto corrido, poucos tópicos, sem rótulos em negrito em toda linha, sem repetição), base legal citada, análise cargo a cargo quando a consulta envolver cargos.
- Sempre no papel timbrado da ROF.
- Entregar em Word (e PDF para conferência) e salvar na pasta Societario.

## AGO de 13/12/2026 – FEITA (decisões de Rosangela, 09 a 11/12/2026)

Decisões (respeitar, não reabrir):
- Uma única Assembleia Geral Ordinária, sem AGE. Não corrigir nada de 2025 nem ratificar dezembro/2025.
- Data: domingo, 13/12/2026, às 11h00 (1ª convocação; 2ª convocação 30 min depois), na sede. Local nunca se pergunta ao cliente.
- Prestação de contas de 01/01/2026 a 30/11/2026 (dezembro/2026 fica para a próxima).
- Edital: só 2 itens de pauta – (1) prestação de contas 01/01 a 30/11/2026 com parecer do CF; (2) composição da Diretoria e eleição do CF (titulares e suplentes) para 01/01/2027 a 31/12/2027. NÃO pôr no edital a permanência do Pastor Jaime nem o parágrafo "somente membros civilmente capazes / sem procuração". Sem menção a WhatsApp e sem cobrar os 8 dias de antecedência. Data do edital: 11/12/2026 (não antedatar).
- A permanência do Pastor Jaime como Presidente (art. 9º, § 1º) fica registrada só na ATA, no item 2; os demais cargos como indicação dele, referendada pela Assembleia.
- Ata SEM valores (padrão da ata de 2025); os valores ficam no parecer do CF e no balancete jan–nov/2026. Ata enviada ao cliente em 11/12/2026.
- Secretária da assembleia e que lavra a ata: Daniele.
- Checklist ao cliente: dirigido a "Prezados" (quem cuida é a Sara e a Daniele, não o Pastor); só pergunta o horário; lista os cargos com os nomes para confirmar; pede atualização de TODOS os dados de todos (nome, CPF, RG/órgão/UF, nascimento, nacionalidade, estado civil, profissão, endereço com CEP, telefone, e-mail). Formato Excel (aba Checklist + aba Dados dos Membros).
- Documentos da igreja (edital, lista, ata) saem com cabeçalho da Abba (nome, CNPJ, endereço), não no timbrado da ROF. Lista de presença: Nº | Nome do membro | CPF | Assinatura (40 linhas), total de presentes e assinaturas do Presidente e da Secretária.

Composição 2027 (mandato 01/01/2027 a 31/12/2027) – confirmada pelo cliente:
| Cargo | Nome |
| --- | --- |
| Presidente | Jaime Wilson Kramm Rodel |
| Vice-Presidente | Almir Amaro dos Reis |
| 1ª Secretária | Daniele Pereira de Souza Santos |
| 2ª Secretária | Jessica Kamille Medeiros Tromm |
| 1ª Tesoureira | Claudia Lima de Oliveira |
| 2ª Tesoureira | Sara Jane Rödel |
| CF titular | Deivid Daniel Tromm |
| CF titular | Roseli Rebelo dos Reis |
| CF titular | Livia Herminia de Araujo e Silva Moura |
| CF suplente | André de Souza Santos |
| CF suplente | Sandro de Oliveira |

Cadastro atualizado (planilha do cliente, 11/12/2026; todos brasileiros, casados, Joinville-SC):
| Nome | CPF | RG | Nascimento | Profissão | Endereço | Telefone | E-mail |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Jaime Wilson Kramm Rodel | 403.848.290-15 | 8025682472 SSP-RS | 21/11/1963 | comerciário | R. Alvin Buhnemann, 52, casa, Pirabeiraba, 89.239-214 | (41) 99246-9163 | jaimerodel@gmail.com |
| Almir Amaro dos Reis | 595.105.449-49 | 43903604 SSP-PR | 08/11/1965 | comerciário | R. Helena Degelmann, 200, Apto 103, Costa e Silva, 89.218-580 | (41) 99202-8411 | almir.amaro@yahoo.com.br |
| Daniele Pereira de Souza Santos | 023.777.039-33 | 3073673302 SSP-SP | 10/05/1978 | comerciária | R. Marques de Olinda, 3.275, Apto 302, América, 89.216-100 | (47) 98862-2585 | danninha78@hotmail.com |
| Jessica Kamille Medeiros Tromm | 059.422.589-29 | 5491596 SSP-PR | 19/08/1988 | do lar | Estrada Caminho Curto, s/n, Pirabeiraba, 89.239-780 | (47) 99705-3313 | jessicakamillemedeiros@gmail.com |
| Claudia Lima de Oliveira | 003.984.599-08 | 127047952 SSP-PR | 10/02/1980 | empresária | R. Ricardo Buhnemann, 36, Pirabeiraba, 89.239-190 | (41) 99267-6108 | qualidade@modelatech.com.br |
| Sara Jane Rödel | 962.848.709-49 | 31462622 SSP-PR | 25/09/1960 | treinadora comportamental | R. Alvin Buhnemann, 52, casa, Pirabeiraba, 89.239-214 | (41) 99213-3339 | sarajrodel@yahoo.com.br |
| Deivid Daniel Tromm | 083.569.889-00 | 5556319 SSP-SC | 16/03/1989 | construtor civil | Estrada Caminho Curto, s/n, Pirabeiraba, 89.239-780 | (47) 99969-8712 | deivid.tromm@gmail.com |
| Roseli Rebelo dos Reis | 553.326.849-91 | 31726476 SSP-PR | 27/03/1961 | do lar | R. Dona Francisca, 820, Apto 104, Saguaçu, 89.221-006 | (41) 99137-5753 | roseli.rebelo@hotmail.com |
| Livia Herminia de Araujo e Silva Moura | 017.884.533-79 | 7229538 SSP-SC | 01/08/1986 | fonoaudióloga | R. Gustavo Kunde, 90, casa, Pirabeiraba, 89.239-020 | (47) 99903-8700 | livia.araujo.fono@gmail.com |
| André de Souza Santos | 315.846.478-09 | 286807336 SSP-SP | 07/04/1983 | analista de TI | R. Marques de Olinda, 3.275, Apto 302, América, 89.216-100 | (47) 98857-5590 | adrsantos83@hotmail.com |
| Sandro de Oliveira | 018.372.419-45 | 2766076 SSP-SC | 09/02/1973 | empresário | R. Ricardo Buhnemann, 36, Pirabeiraba, 89.239-190 | (41) 99678-0178 | sandroluisoliveira@hotmail.com |

Conferência do cadastro (sempre validar dígitos do CPF):
- CPFs da Claudia e do Sandro vieram com dígitos trocados na planilha (003.948.599-08 e 018.372.719-45, inválidos); usados os da ata de 2025, válidos.
- Diferenças frente à ata de 2025, usadas como o cliente mandou: RG do Jaime (antes 7025682472), RG do Almir (antes 4.290.360-4), órgão do RG da Daniele (antes SSP-SC) e da Jessica (antes SSP-SC), nº da Roseli (antes 829), e-mail da Sara (antes sarajrodel01@gmail.com), profissão da Daniele (antes assistente de compras). Resolvidos: telefone da Daniele, telefone da Livia e CPF completo do André.

Arquivos (repositório Meus-Projetos, pasta Abba-Joinville, Word + PDF):
- Checklist_AGO_Abba_Joinville_13-12-2026.xlsx
- Edital_AGO_Abba_Joinville_13-12-2026
- Lista_Presenca_AGO_Abba_Joinville_13-12-2026
- Ata_AGO_Abba_Joinville_13-12-2026
- O Google Docs antigo "Ata_AGO_Abba_Joinville_2027_RASCUNHO" (Drive) está superado por estes arquivos.

Pendências da AGO de 13/12/2026:
- Lançar o extrato de 11/2026 (skill rof-contabilidade-abba-joinville) e montar o parecer do Conselho Fiscal sobre as contas de 01/01 a 30/11/2026, com o balancete, para assinatura do CF de 2026 (titulares Deivid e Sandro) e leitura na assembleia.
- Salvar edital, lista, ata, checklist e parecer na pasta Societario do Drive.
- Após a assembleia: receber ata e lista assinadas e encaminhar o registro no RCPJ de Joinville.
- Controle interno (não levar ao cliente agora): mandato de 5 anos do Presidente vence em 07/10/2027; CF com 5 membros, todos da Assembleia (estatuto prevê 8); Sandro (suplente do CF) tem proximidade com a 1ª Tesoureira Claudia.
