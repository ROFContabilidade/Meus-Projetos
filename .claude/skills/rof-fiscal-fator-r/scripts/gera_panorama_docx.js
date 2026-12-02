const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  AlignmentType, HeadingLevel, LevelFormat, BorderStyle, Footer, Header, PageNumber,
  TableOfContents, PageBreak,
} = require('docx');

const AZUL = '1F3A5F', AZUL_CLARO = 'E8EEF5', CINZA = '595959', DESTAQUE = 'FFF4E5', LARANJA = 'B45F06';
const W = 9638; // largura útil A4 com margens de 2 cm (11906 - 2*1134)

const t = (text, o = {}) => new TextRun({ text, ...o });
const p = (runs, o = {}) => new Paragraph({ children: Array.isArray(runs) ? runs : [t(runs)], spacing: { after: 120, line: 300 }, ...o });
const rich = (s) => s.split(/(\*\*[^*]+\*\*)/).filter(Boolean).map(x => x.startsWith('**') ? t(x.slice(2, -2), { bold: true }) : t(x));
const P = (s, o = {}) => p(rich(s), o);
const h1 = (s) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [t(s)] });
const h2 = (s) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [t(s)] });
const h3 = (s) => new Paragraph({ heading: HeadingLevel.HEADING_3, children: [t(s)] });
const b = (s, lvl = 0) => new Paragraph({ children: rich(s), numbering: { reference: 'bul', level: lvl }, spacing: { after: 80, line: 290 } });
let NI = 1; const novaLista = () => { NI += 1; };
const n = (s) => new Paragraph({ children: rich(s), numbering: { reference: 'num', level: 0, instance: NI }, spacing: { after: 80, line: 290 } });
const base = (s) => new Paragraph({ children: [t('Base legal: ', { bold: true, color: AZUL, size: 20 }), ...rich(s).map(r => r)], spacing: { after: 160 }, indent: { left: 0 }, border: { left: { style: BorderStyle.SINGLE, size: 12, color: AZUL, space: 6 } } });

function caixa(titulo, linhas, cor = DESTAQUE) {
  const cell = new TableCell({
    width: { size: W, type: WidthType.DXA }, shading: { type: ShadingType.CLEAR, fill: cor, color: 'auto' },
    margins: { top: 120, bottom: 120, left: 180, right: 180 },
    children: [new Paragraph({ children: [t(titulo, { bold: true, color: LARANJA })], spacing: { after: 80 } }),
      ...linhas.map(l => new Paragraph({ children: rich(l), spacing: { after: 60, line: 280 } }))],
  });
  return new Table({ width: { size: W, type: WidthType.DXA }, columnWidths: [W], rows: [new TableRow({ children: [cell] })] });
}

function tabela(cab, linhas, pesos) {
  const tot = pesos.reduce((a, c) => a + c, 0);
  const cw = pesos.map(x => Math.floor(W * x / tot)); cw[cw.length - 1] = W - cw.slice(0, -1).reduce((a, c) => a + c, 0);
  const mk = (txt, i, head, zebra) => new TableCell({
    width: { size: cw[i], type: WidthType.DXA },
    shading: { type: ShadingType.CLEAR, fill: head ? AZUL : (zebra ? 'F5F7FA' : 'FFFFFF'), color: 'auto' },
    margins: { top: 60, bottom: 60, left: 100, right: 100 },
    children: [new Paragraph({ children: head ? [t(txt, { bold: true, color: 'FFFFFF', size: 19 })] : rich(txt).map(r => r), spacing: { after: 0, line: 260 } })],
  });
  return new Table({
    width: { size: W, type: WidthType.DXA }, columnWidths: cw,
    rows: [new TableRow({ tableHeader: true, children: cab.map((c, i) => mk(c, i, true)) }),
      ...linhas.map((l, k) => new TableRow({ children: l.map((c, i) => mk(c, i, false, k % 2 === 1)) }))],
  });
}
const esp = () => new Paragraph({ children: [], spacing: { after: 120 } });

// ---------------- CONTEÚDO ----------------
const c = [];

// Capa
c.push(new Paragraph({ children: [], spacing: { before: 2400 } }));
c.push(new Paragraph({ children: [t('ROF CONTABILIDADE', { bold: true, color: CINZA, size: 24, characterSpacing: 40 })], spacing: { after: 400 } }));
c.push(new Paragraph({ children: [t('Simples Nacional 2027', { bold: true, size: 56, color: AZUL })], spacing: { after: 120 } }));
c.push(new Paragraph({ children: [t('Panorama das mudanças para as empresas sujeitas ao Fator R', { size: 34, color: AZUL })], spacing: { after: 600 },
  border: { bottom: { style: BorderStyle.SINGLE, size: 12, color: AZUL, space: 12 } } }));
c.push(p([t('Apresentação: 15 de dezembro de 2026', { size: 24 })]));
c.push(p([t('Legislação considerada até a Resolução CGSN nº 196/2026 (DOU de 24/11/2026)', { size: 22, color: CINZA })]));
c.push(p([t('Vigência das mudanças: períodos de apuração a partir de 1º de janeiro de 2027', { size: 22, color: CINZA })]));
c.push(new Paragraph({ children: [new PageBreak()] }));

// Sumário
c.push(new Paragraph({ children: [t('Sumário', { bold: true, size: 32, color: AZUL })], spacing: { after: 200 } }));
[
  ['1. Visão geral em um minuto', ''], ['2. Base normativa', ''], ['3. O que permanece igual', ''],
  ['4. As mudanças de 2027, uma a uma', ''],
  ['    4.1 Nova janela de apuração', ''], ['    4.2 Empresa em início de atividade', ''], ['    4.3 Novas tabelas dos Anexos III e V', ''],
  ['    4.4 CBS e IBS dentro do DAS', ''], ['    4.5 Opção por IBS e CBS fora do DAS', ''], ['    4.6 Receita bruta mais ampla', ''],
  ['    4.7 Fim do regime de caixa', ''], ['    4.8 Informação prévia de receita e folha (20/12/2026)', ''],
  ['    4.9 Crédito de IBS e CBS para o cliente PJ', ''], ['    4.10 Alíquota efetiva nos documentos fiscais', ''],
  ['5. Exemplo numérico', ''], ['6. Calendário', ''], ['7. Checklist para as empresas do Fator R', ''],
  ['8. Pontos de atenção e controvérsias', ''], ['9. Referências normativas', ''],
].forEach(([x]) => c.push(new Paragraph({ children: [t(x, { size: x.startsWith(' ') ? 21 : 23, bold: !x.startsWith(' '), color: x.startsWith(' ') ? '333333' : AZUL })], spacing: { after: x.startsWith(' ') ? 60 : 140 } })));
c.push(new Paragraph({ children: [new PageBreak()] }));

// 1. Visão geral
c.push(h1('1. Visão geral em um minuto'));
c.push(P('O Fator R **continua existindo em 2027**. A lista de atividades, o limite de **28%** e o que conta como folha de salários estão na LC 123/2006 e **não foram alterados**. O que muda é a forma de medir, as tabelas e o que vai dentro do DAS. São dez mudanças que afetam diretamente quem está no Fator R:'));
[
  '**Nova janela de 12 meses:** folha e receita passam a ser medidas nos 12 meses antecedentes ao **mês anterior** ao período de apuração. O mês imediatamente anterior sai da conta.',
  '**Pró-labore com dois meses de antecedência:** um aumento de pró-labore só produz efeito no DAS dois meses depois.',
  '**Início de atividade:** o fator r é fixado em **0,28 nos dois primeiros meses**, e a empresa nova começa no Anexo III.',
  '**Novas tabelas dos Anexos III e V:** a CBS entra no lugar do PIS e da Cofins, o IBS começa a entrar no lugar do ISS e a 6ª faixa tem alíquota menor em 2027-2028.',
  '**Opção semestral** por recolher IBS e CBS fora do DAS (regime regular), com efeito sobre o fator r.',
  '**Receita bruta mais ampla**, o que mexe no denominador do fator r.',
  '**Fim do regime de caixa:** o que ficou a receber em 31/12/2026 entra na receita de dezembro/2026 e pode derrubar o fator r ao longo de 2027.',
  '**Informação prévia de receita e folha até 20/12/2026** para quem entra no Simples em 01/01/2027, inclusive ex-MEI.',
  '**Crédito para o cliente PJ** limitado ao IBS e à CBS pagos no DAS, o que pesa na relação com clínicas e empresas.',
  '**Alíquota efetiva informada aos emissores de documento fiscal**, calculada a partir da receita e da folha declaradas.',
].forEach(x => c.push(n(x)));

// 2. Base normativa
c.push(h1('2. Base normativa'));
c.push(P('As mudanças vêm de quatro camadas de normas. Na apresentação, vale deixar clara a diferença entre o que está **na lei complementar** e o que está **no regulamento do Comitê Gestor (CGSN)**.'));
c.push(tabela(['Norma', 'Papel no Fator R'], [
  ['**EC 132/2023**', 'Reforma tributária do consumo: cria o IBS e a CBS e mantém o Simples Nacional com regras próprias.'],
  ['**LC 123/2006, art. 18, §§ 5º-B, 5º-D, 5º-I, 5º-J, 5º-K, 5º-M, 24, 25 e 26** (redação da LC 155/2016)', 'Define as atividades sujeitas ao fator r, o limite de 28%, a janela de 12 meses (§5º-K) e o que é folha de salários. **Sem alteração pela LC 214/2025** no texto compilado do Planalto.'],
  ['**LC 214/2025** (IBS, CBS e Imposto Seletivo)', 'O art. 516 dá nova redação ao art. 3º, §1º, e inclui o §19 da LC 123 (receita bruta). Os arts. 541 a 544 tratam de revogações, remissões e produção de efeitos. Também regula o crédito do adquirente de optante do Simples.'],
  ['**LC 227/2026**', 'Complementa a LC 214. O art. 168 reescreve o art. 22 da LC 123 (repasses e o CGIBS).'],
  ['**Resolução CGSN 140/2018**', 'Regulamento do Simples: art. 21 (RBT12), art. 22 (início de atividade), art. 25, §1º, V (atividades do fator r), art. 26 (cálculo do fator r) e Anexos III e V.'],
  ['**Resolução CGSN 190/2026** (de 04/08/2026, DOU de 10/08/2026)', 'Reescreve os arts. 2º, 21, 22, 22-A, 26, 40-C a 40-E e 144-D e 144-E da Res. 140, com efeitos a partir de 01/01/2027. Os arts. 144-D e 144-E têm efeito imediato.'],
  ['**Resolução CGSN 196/2026** (de 16/11/2026, DOU de 24/11/2026)', 'Ajusta a Res. 190, **substitui os Anexos I a V** (art. 3º), cria o art. 144-C (transição do regime de caixa), muda os prazos de cancelamento do art. 40-D e revoga o §6º, I a III, do art. 26 da Res. 140.'],
], [4, 6]));
c.push(esp());
c.push(caixa('Ponto técnico para a apresentação', [
  'O §5º-K do art. 18 da LC 123 ainda diz "doze meses **anteriores** ao período de apuração". O deslocamento da janela para "12 meses antecedentes ao **mês anterior** ao período de apuração" está na **Res. CGSN 140, art. 26, na redação da Res. CGSN 190/2026**. A resolução cita como fundamento o art. 18, §24, e o art. 2º, I e §6º da LC 123 (competência regulamentar do CGSN).',
  'Na prática, vale a regra da resolução, porque é ela que o PGDAS-D aplica. Quem quiser discutir a legalidade tem um argumento: o texto da lei complementar e o da resolução não coincidem.',
]));

// 3. O que permanece
c.push(h1('3. O que permanece igual'));
c.push(h2('3.1 Atividades sujeitas ao Fator R'));
c.push(P('**Grupo A — começam no Anexo V e passam para o III quando r ≥ 0,28** (LC 123, art. 18, §5º-I c/c §5º-J):'));
[
  'Medicina veterinária (inciso II)',
  'Comissaria, despachantes, tradução e interpretação (V)',
  'Engenharia, medição, cartografia, topografia, geologia, geodésia, testes, suporte e análises técnicas e tecnológicas, pesquisa, design, desenho e agronomia (VI)',
  'Representação comercial e demais atividades de intermediação de negócios e serviços de terceiros (VII)',
  'Perícia, leilão e avaliação (VIII)',
  'Auditoria, economia, consultoria, gestão, organização, controle e administração (IX)',
  'Jornalismo e publicidade (X)',
  'Agenciamento, exceto de mão de obra (XI)',
  'Outras atividades intelectuais, de natureza técnica, científica, desportiva, artística ou cultural, profissão regulamentada ou não, que não sejam dos Anexos III ou IV (XII)',
].forEach(x => c.push(b(x)));
c.push(P('**Grupo B — começam no Anexo III e caem para o V quando r < 0,28** (LC 123, art. 18, §5º-M):'));
[
  '**§5º-M, I, que remete ao §5º-B:** fisioterapia (XVI); arquitetura e urbanismo (XVIII); medicina, inclusive laboratorial, e enfermagem (XIX); odontologia e prótese dentária (XX); psicologia, psicanálise, terapia ocupacional, acupuntura, podologia, fonoaudiologia, clínicas de nutrição e de vacinação e bancos de leite (XXI).',
  '**§5º-M, II, que remete a todo o §5º-D:** administração e locação de imóveis de terceiros; academias de dança, capoeira, ioga, artes marciais, atividades físicas, natação e escolas de esportes; elaboração e licenciamento de software; criação e manutenção de sites; montagem de estandes; laboratórios de análises clínicas; diagnóstico por imagem; serviços de prótese em geral.',
].forEach(x => c.push(b(x)));
c.push(P('**Fora do Fator R:** escritórios contábeis (§5º-B, XIV), corretagem de seguros (§5º-B, XVII), ensino, manutenção e reparos, agência de viagem, estética e beleza e demais serviços residuais (§5º-F) ficam no **Anexo III fixo**. O Anexo IV (§5º-C) e o MEI também não têm fator r.'));
c.push(h2('3.2 O limite de 28% e a composição da folha'));
c.push(b('**Fator r = FS12 ÷ RBT12r.** Com r ≥ 0,28, Anexo III. Com r < 0,28, Anexo V.'));
c.push(b('**Entram na folha:** remunerações pagas a pessoas físicas pelo trabalho, **pró-labore**, 13º, férias e a **CPP e o FGTS efetivamente recolhidos**.'));
c.push(b('**Só conta a remuneração declarada** na forma do art. 32, IV, da Lei 8.212/1991, ou seja, no eSocial e na DCTFWeb.'));
c.push(b('**Não entram:** distribuição de lucros e aluguéis.'));
c.push(base('LC 123/2006, art. 18, §§ 5º-J, 24, 25 e 26; Res. CGSN 140, art. 26, §1º (redação da Res. 190/2026).'));

// 4. Mudanças
c.push(h1('4. As mudanças de 2027, uma a uma'));

// 4.1
c.push(h2('4.1 Nova janela de apuração: sai o mês imediatamente anterior'));
c.push(P('**O que diz a norma:** a folha (inciso I) e a receita bruta total, dos mercados interno e externo (inciso II), passam a ser medidas "nos 12 (doze) meses antecedentes ao **mês anterior** ao período de apuração". O RBT12 que define a faixa de alíquota segue a mesma regra (art. 21, II, "a").'));
c.push(P('**Na prática:**'));
c.push(tabela(['Período de apuração (PA)', 'Regra até 2026', 'Regra a partir de 2027'], [
  ['Novembro/2026', 'Nov/2025 a out/2026', '—'],
  ['Dezembro/2026', 'Dez/2025 a nov/2026', '—'],
  ['**Janeiro/2027**', '—', '**Dez/2025 a nov/2026** (a mesma janela do PA de dez/2026)'],
  ['Fevereiro/2027', '—', 'Jan/2026 a dez/2026'],
  ['Março/2027', '—', 'Fev/2026 a jan/2027'],
], [3, 3, 4]));
c.push(esp());
c.push(P('**Impactos para as empresas do Fator R:**'));
c.push(b('**Regra do PA-2:** para valer no período de apuração X, o pró-labore precisa estar **pago** até o mês X-2. Um aumento pago em março só conta a partir do PA de maio.'));
c.push(b('**Transição:** os PAs de dezembro/2026 e de janeiro/2027 usam exatamente a mesma janela. Por isso, um ajuste de pró-labore feito em dezembro/2026 já não salva o PA de janeiro/2027.'));
c.push(b('**Planejamento:** quem está perto dos 28% deve revisar o pró-labore **agora**, porque o efeito chega com atraso.'));
c.push(base('Res. CGSN 140, art. 21, II, "a", e art. 26, I e II, §1º e §5º, IV e V (redação da Res. CGSN 190/2026); efeitos a partir de 01/01/2027 (Res. 190, art. 9º, II, na redação da Res. 196/2026).'));

// 4.2
c.push(h2('4.2 Empresa em início de atividade'));
c.push(tabela(['Momento', 'Alíquota (faixa)', 'Fator r'], [
  ['1º e 2º mês de atividade', '1ª faixa do anexo (art. 22, §2º, I)', '**Fixado em 0,28** (art. 26, §6º): Anexo III'],
  ['Do 3º ao 13º mês', 'RBT12 = média da receita dos meses antecedentes ao mês anterior ao PA × 12 (art. 22, §2º, II)', 'Folha anualizada pelo mesmo critério (art. 26, §4º)'],
  ['A partir do 14º mês', 'Regra geral (art. 22, §4º, II)', 'Regra geral (12 meses antecedentes ao mês anterior)'],
], [3, 4, 4]));
c.push(esp());
c.push(b('**Empresa em início de atividade** é a que se inscreveu no CNPJ e ainda está no ano-calendário da inscrição (art. 2º, IV).'));
c.push(b('**Efeito prático:** o profissional que abre um CNPJ não precisa de pró-labore alto nos dois primeiros meses para ficar no Anexo III. A partir do 3º mês, a média de folha conta, e a folha do 1º mês já precisa existir para o PA do 3º mês.'));
c.push(b('**ISS retido:** se o serviço for prestado no mês de início ou no mês seguinte, a alíquota informada na nota é de **2%** (art. 27, II).'));
c.push(b('A Res. 196/2026 revogou os incisos I a III do §6º do art. 26, que traziam a regra antiga (art. 7º, III).'));
c.push(base('Res. CGSN 140, arts. 2º, IV; 22, §§ 2º e 4º; 26, §§ 4º, 6º e 7º; 27, II (redação das Res. 190/2026 e 196/2026). Os incisos do §7º do art. 26 não constam do texto consultado e devem ser conferidos no DOU.'));

// 4.3
c.push(h2('4.3 Novas tabelas dos Anexos III e V'));
c.push(P('A Res. 196/2026 (art. 3º) substituiu os Anexos I a V da Res. 140. Para o Fator R, **as faixas e as alíquotas da 1ª à 5ª faixa não mudam**. A 6ª faixa tem uma redução pequena em 2027 e 2028.'));
c.push(tabela(['Faixa (RBT12)', 'Anexo III — nominal / dedução', 'Anexo V — nominal / dedução'], [
  ['1ª — até R$ 180.000', '6,00% / —', '15,50% / —'],
  ['2ª — até R$ 360.000', '11,20% / 9.360', '18,00% / 4.500'],
  ['3ª — até R$ 720.000', '13,50% / 17.640', '19,50% / 9.900'],
  ['4ª — até R$ 1.800.000', '16,00% / 35.640', '20,50% / 17.100'],
  ['5ª — até R$ 3.600.000', '21,00% / 125.640', '23,00% / 62.100'],
  ['6ª — até R$ 4.800.000', '**32,90%** em 2027-2028 e 33,00% a partir de 2029 / 648.000', '**30,40%** em 2027-2028 e 30,50% a partir de 2029 / 540.000'],
], [3, 4, 4]));
c.push(esp());
c.push(P('**Mensagem central:** a diferença entre o Anexo III e o Anexo V continua grande. Na 1ª faixa são **9,5 pontos percentuais** (6% contra 15,5%). Ficar abaixo dos 28% continua sendo o erro mais caro do Simples.'));
c.push(base('Res. CGSN 196/2026, art. 3º (Anexos III e V da Res. CGSN 140).'));

// 4.4
c.push(h2('4.4 CBS e IBS dentro do DAS'));
c.push(P('A partir de 2027, o DAS passa a recolher a **CBS** no lugar do PIS e da Cofins. O **IBS** entra com percentual simbólico em 2027-2028 e cresce de 2029 a 2033, no lugar do ISS. A alíquota total do anexo, definida pelo fator r, **já inclui** CBS e IBS. Muda apenas a repartição interna.'));
c.push(tabela(['Ano', 'Anexo III (1ª faixa): CBS / IBS', 'Anexo V (1ª faixa): CBS / IBS'], [
  ['2027-2028', '15,43% / 0,17%', '16,96% / 0,19%'],
  ['2029', '15,60% / 3,35%', '17,15% / 1,40%'],
  ['2030', '15,60% / 6,70%', '17,15% / 2,80%'],
  ['2031', '15,60% / 10,05%', '17,15% / 4,20%'],
  ['2032', '15,60% / 13,40%', '17,15% / 5,60%'],
  ['2033', '15,60% / 33,50%', '17,15% / 14,00%'],
], [2, 4, 4]));
c.push(esp());
c.push(b('Os percentuais acima são **partes da alíquota efetiva**, não alíquotas sobre a receita. Exemplo: um DAS de 6% no Anexo III tem 15,43% desses 6% destinados à CBS, ou seja, cerca de **0,93% da receita**.'));
c.push(b('O **ISS** tem limite de 5% de percentual efetivo. O excesso é redistribuído entre os tributos federais e o IBS da mesma faixa (art. 21, III, na redação da Res. 196).'));
c.push(base('Res. CGSN 140, art. 4º, IX e X; art. 21, III; Anexos III e V (redação das Res. 190/2026 e 196/2026).'));

// 4.5
c.push(h2('4.5 Opção por recolher IBS e CBS fora do DAS (regime regular)'));
c.push(P('**Como funciona:** a empresa continua no Simples, mas paga IBS e CBS pelo regime regular da LC 214. Paga com alíquota cheia, gera crédito integral para o cliente e aproveita créditos das próprias compras. O DAS passa a ser calculado **sem as parcelas de CBS e IBS da faixa**.'));
c.push(tabela(['Regra', 'Conteúdo', 'Dispositivo'], [
  ['Faculdade', 'O optante pode apurar IBS e CBS pelo regime regular; essas parcelas deixam de ser cobradas no DAS', 'Art. 40-C'],
  ['Cálculo do DAS', 'DAS do art. 22 deduzidas as parcelas de CBS e IBS previstas para a faixa', 'Art. 22-A'],
  ['Periodicidade', 'Semestral (janeiro e julho) e irretratável', 'Art. 40-D, caput'],
  ['Prazo para o 1º semestre', 'De 1º a 30/09 do ano anterior', 'Art. 40-D, I'],
  ['Prazo para o 2º semestre', 'De 1º a 31/03 do mesmo ano', 'Art. 40-D, II'],
  ['Manutenção', 'Sem renúncia, a opção continua nos semestres seguintes', 'Art. 40-D, §1º'],
  ['Cancelamento', 'De 1º a 30/11 (para a opção de setembro) e de 1º a 31/05 (para a de março)', 'Art. 40-D, §2º (redação da Res. 196)'],
  ['Empresa nova', 'A opção é feita junto com a do Simples e vale desde a inscrição no CNPJ', 'Art. 40-D, §§ 3º e 4º'],
  ['Vedação', 'Quem recebeu ressarcimento de créditos de IBS ou CBS no ano corrente ou no anterior não pode recolhê-los pelo DAS', 'Art. 40-E; LC 214, art. 41, §5º'],
], [2.2, 5.5, 2.3]));
c.push(esp());
c.push(P('**Efeito sobre o Fator R:**'));
c.push(b('O fator r **continua definindo o anexo** para o que fica no DAS: IRPJ, CSLL, CPP e ISS. A economia de ficar no Anexo III continua relevante.'));
c.push(b('O IBS e a CBS pagos no regime regular **não integram a receita bruta** (art. 2º, §5º, VIII). O denominador do fator r não incha por causa deles.'));
c.push(b('**Quando avaliar:** clientes PJ do Lucro Real ou Presumido que tomam crédito (clínicas, indústrias, empresas). Para clientes pessoa física, o regime regular tende a só aumentar a carga.'));
c.push(caixa('Atenção de prazo', [
  'Para o 1º semestre de 2027, a opção fechou em 30/09/2026 e o cancelamento em 30/11/2026, pela redação da Res. 196. A próxima janela é **1º a 31/03/2027**, com efeitos em 01/07/2027.',
]));
c.push(base('Res. CGSN 140, arts. 2º, §5º, VIII; 22-A; 40-C; 40-D; 40-E (redação das Res. 190/2026 e 196/2026). A Res. 190 cita a LC 123, art. 13, §§ 10 e 11.'));

// 4.6
c.push(h2('4.6 Receita bruta mais ampla: o denominador do Fator R'));
c.push(P('A LC 214/2025 (art. 516) deu nova redação ao art. 3º, §1º, da LC 123. A receita bruta passa a incluir também "as demais receitas da atividade ou objeto principal" da empresa. O novo §19 manda considerar "todas as atividades econômicas exercidas". A Res. 190 detalhou:'));
c.push(b('**Integram a receita bruta:** operações com bens materiais ou imateriais, inclusive direitos, ou com serviços (art. 2º, §3º-A); gorjetas não repassadas integralmente aos trabalhadores; royalties, aluguéis e demais receitas de cessão de direito de uso ou gozo (art. 2º, §4º).'));
c.push(b('**Não integram:** rendimentos de aplicações financeiras; IBS e CBS recolhidos no regime regular; gorjetas repassadas integralmente aos trabalhadores (art. 2º, §5º, VII a IX).'));
c.push(P('**Impacto:** quanto maior o RBT12r, menor o fator r. Uma empresa de serviços que também recebe aluguel, royalties ou licenciamento precisa recalcular, porque essas receitas agora entram no denominador.'));
c.push(base('LC 123, art. 3º, §1º e §19 (redação e inclusão pela LC 214/2025, art. 516); Res. CGSN 140, art. 2º, §§ 3º-A, 4º e 5º (redação da Res. 190/2026).'));

// 4.7
c.push(h2('4.7 Fim do regime de caixa e o "salto" de receita em dezembro/2026'));
c.push(P('O optante pelo regime de caixa em 2026 que tiver valores a receber em 31/12/2026, "ainda que de parcelas não vencidas", deve **incluí-los na base de cálculo de dezembro/2026**. O recebimento posterior não é tributado de novo. Devoluções e cancelamentos a partir de 01/01/2027 são ajustados no período original.'));
c.push(P('**Por que isso importa para o Fator R:**'));
c.push(b('A receita de dezembro/2026 aumenta de uma vez só. Esse mês entra no RBT12r dos PAs de **fevereiro/2027 a janeiro/2028**.'));
c.push(b('A folha não aumenta na mesma proporção, então o **fator r cai** durante 12 períodos de apuração. Uma empresa que hoje está com 29% ou 30% pode passar para o Anexo V por um ano inteiro.'));
c.push(b('**Antídoto:** simular agora o fator r com a receita de dezembro/2026 "cheia" e, se preciso, ajustar o pró-labore a partir de dezembro/2026.'));
c.push(base('Res. CGSN 140, art. 144-C, caput e §§ 1º e 2º (incluído pela Res. CGSN 196/2026, art. 1º).'));

// 4.8
c.push(h2('4.8 Informação prévia de receita e folha: prazo de 20/12/2026'));
c.push(P('**Quem precisa informar:** empresas cuja opção pelo Simples produz efeitos em **01/01/2027** e que, em 2026, não estavam no Simples ou estiveram só em parte do ano. Também quem passa para o Simples em 01/01/2027 por **desenquadramento do MEI (Simei)** ocorrido em 2026.'));
c.push(b('A informação serve para formar o **RBT12 e a FS12**, que definem a alíquota efetiva e o fator r desde o primeiro DAS de 2027.'));
c.push(b('É feita no módulo **"Receitas Anteriores à Opção"** do PGDAS-D, que pode vir pré-preenchido com dados da EFD-Contribuições e do **eSocial**.'));
c.push(b('**Prazos:** competências de dez/2025 a nov/2026 até **20/12/2026**; competência de dez/2026 até **20/01/2027**.'));
c.push(b('**Sem manifestação, vale o pré-preenchimento**, inclusive para a alíquota efetiva informada aos emissores de documentos fiscais. Se o eSocial estiver incompleto (pró-labore não declarado), a folha sai menor e o fator r cai.'));
c.push(b('Não se aplica à empresa em início de atividade que está no Simples desde a inscrição no CNPJ (§1º).'));
c.push(caixa('Ação imediata', ['Levantar os clientes que entram no Simples em 01/01/2027, inclusive ex-MEI, e conferir receita e folha no PGDAS-D **antes de 20/12/2026**. Estes arts. 144-D e 144-E já estão em vigor.']));
c.push(base('Res. CGSN 140, arts. 144-D e 144-E (incluídos pela Res. CGSN 190/2026, com efeitos imediatos pelo art. 9º, I).'));

// 4.9
c.push(h2('4.9 Crédito de IBS e CBS para o cliente PJ'));
c.push(b('O cliente que compra de uma empresa do Simples só aproveita crédito de IBS e CBS no limite do **valor efetivamente devido no DAS** sobre aquela operação. No Anexo III, 1ª faixa, isso é cerca de 0,94% da nota. O fornecedor do regime regular gera crédito pela alíquota cheia.'));
c.push(b('Clínicas, hospitais e empresas do Lucro Real ou Presumido podem começar a **pressionar preço** ou a preferir fornecedores do regime regular. Isso entra na decisão da seção 4.5.'));
c.push(b('Se houver diferença entre o IBS ou a CBS destacados na nota e o que foi declarado no PGDAS-D, **prevalece o PGDAS-D** para apurar o tributo devido no Simples.'));
c.push(base('LC 214/2025 (crédito do adquirente de optante do Simples); Res. CGSN 196/2026. Conferir no DOU o dispositivo exato antes de citar.'));

// 4.10
c.push(h2('4.10 Alíquota efetiva nos documentos fiscais'));
c.push(P('A partir de 2027, a administração tributária disponibiliza aos emissores de documentos fiscais a **alíquota efetiva** de cada optante, calculada com o RBT12 e a FS12 declarados. Como o fator r escolhe o anexo, **um erro na folha (pró-labore fora do eSocial) passa a aparecer também nas notas** e no crédito do cliente, e não só no DAS.'));
c.push(base('Res. CGSN 140, art. 144-E, parágrafo único (redação da Res. 190/2026); LC 123, art. 23, §2º.'));

// 5. Exemplo
c.push(h1('5. Exemplo numérico'));
c.push(P('Prestadora de serviço do Grupo B (por exemplo, fisioterapia), com receita mensal de **R$ 8.000,00** e RBT12 de R$ 96.000,00 (1ª faixa).'));
c.push(tabela(['Item', 'Anexo III (r ≥ 0,28)', 'Anexo V (r < 0,28)'], [
  ['Pró-labore mensal necessário', 'R$ 2.240,00 (28% de R$ 8.000)', 'Abaixo de R$ 2.240,00'],
  ['DAS do mês', 'R$ 480,00 (6%)', 'R$ 1.240,00 (15,5%)'],
  ['Parcela de CBS dentro do DAS (2027)', 'R$ 74,06 (15,43%)', 'R$ 210,30 (16,96%)'],
  ['Parcela de IBS dentro do DAS (2027)', 'R$ 0,82 (0,17%)', 'R$ 2,36 (0,19%)'],
  ['INSS do sócio (11% do pró-labore)', 'R$ 246,40', 'Depende do valor'],
  ['**Diferença de DAS por mês**', 'R$ 760,00 a favor do Anexo III', '—'],
], [3.4, 3.3, 3.3]));
c.push(esp());
c.push(b('**Regra de 2027:** para estar no Anexo III no PA de **março/2027**, o pró-labore de R$ 2.240,00 precisa ter sido pago de **fevereiro/2026 a janeiro/2027**.'));
c.push(b('**Efeito do regime de caixa:** se essa empresa tiver R$ 20.000,00 a receber em 31/12/2026, a receita de dez/2026 vira R$ 28.000,00. O RBT12r de fev/2027 vai para R$ 116.000,00, e o pró-labore de R$ 2.240,00 deixa o fator r em **23,2%**, o que leva ao Anexo V.'));

// 6. Calendário
c.push(h1('6. Calendário'));
c.push(tabela(['Data', 'O que acontece', 'Base'], [
  ['**Até 20/12/2026**', 'Confirmar receita e folha de dez/2025 a nov/2026 de quem entra no Simples em 01/01/2027, inclusive ex-MEI', 'Res. 140, art. 144-E, I'],
  ['**31/12/2026**', 'Fim do regime de caixa: valores a receber entram na base de dez/2026', 'Res. 140, art. 144-C'],
  ['**01/01/2027**', 'Vigência das novas regras: janela, tabelas, CBS e IBS no DAS', 'Res. 190, art. 9º, II'],
  ['**20/01/2027**', 'Informar a competência de dez/2026 (art. 144-D)', 'Res. 140, art. 144-E, II'],
  ['**Fev/2027**', 'Primeiro DAS (PA jan/2027) com as regras novas', 'Res. 140, art. 26'],
  ['**01 a 31/03/2027**', 'Opção por IBS e CBS no regime regular para o 2º semestre de 2027', 'Res. 140, art. 40-D, II'],
  ['**01 a 31/05/2027**', 'Cancelamento da opção feita em março', 'Res. 140, art. 40-D, §2º, II'],
  ['**01 a 30/09/2027**', 'Opção para o 1º semestre de 2028', 'Res. 140, art. 40-D, I'],
  ['**2029 a 2033**', 'O IBS cresce dentro do DAS no lugar do ISS', 'Anexos III e V'],
], [2.2, 5.5, 2.3]));

// 7. Checklist
c.push(h1('7. Checklist para as empresas do Fator R'));
novaLista();
[
  '**Classificar a atividade** de cada nota: Grupo A (§5º-I), Grupo B (§5º-M) ou fora do Fator R. O anexo é o da atividade prestada, não só o do CNAE principal.',
  '**Calcular o fator r de jan/2027 a mar/2027** já pela nova janela, que exclui o mês anterior.',
  '**Revisar o pró-labore agora**, lembrando da regra PA-2 e de ter uma margem acima de 28%, por exemplo 30%.',
  '**Conferir o eSocial e a DCTFWeb:** pró-labore e salários não declarados não contam e ainda alimentam o pré-preenchimento.',
  '**Simular dezembro/2026** para quem usa regime de caixa, porque o "salto" de receita derruba o fator r em 2027.',
  '**Separar receitas de aluguel, royalties e cessão de direitos**, que agora entram no denominador.',
  '**Clientes que entram no Simples em 01/01/2027, inclusive ex-MEI:** conferir o módulo "Receitas Anteriores à Opção" até 20/12/2026.',
  '**Mapear os clientes PJ** de cada empresa e avaliar a opção por IBS e CBS fora do DAS na janela de março/2027.',
  '**Atualizar contratos e preços** com clínicas e empresas, considerando o crédito limitado ao que é pago no DAS.',
  '**Documentar** a interpretação adotada nas atividades com divergência (§5º-D e §5º-F).',
].forEach(x => c.push(n(x)));

// 8. Pontos de atenção
c.push(h1('8. Pontos de atenção e controvérsias'));
c.push(b('**A lei e a resolução usam janelas diferentes:** o §5º-K da LC 123 fala em 12 meses anteriores ao PA; a Res. 140 (redação da Res. 190) fala em 12 meses antecedentes ao mês anterior. Vale a resolução no PGDAS-D, mas a questão pode ser discutida.'));
c.push(b('**§5º-D inteiro no Fator R:** pela letra do §5º-M, II, locação e administração de imóveis de terceiros e academias também estão sujeitas ao fator r. Parte do mercado ainda trata essas atividades como Anexo III fixo.'));
c.push(b('**Massoterapia e terapias não listadas:** ficam no §5º-F, Anexo III fixo, salvo acupuntura, que está no §5º-B, XXI, com fator r.'));
c.push(b('**Textos a conferir no DOU:** a Res. 196/2026 foi lida em réplica (LegisWeb); os incisos do §7º do art. 26 da Res. 140 não constavam do texto consultado; e os §§ 10 e 11 do art. 13 da LC 123, citados pela Res. 190, não aparecem no texto compilado do Planalto.'));
c.push(b('**Normas em movimento:** a Res. 190 já foi alterada pela Res. 196 menos de quatro meses depois. Antes do dia 15/12, conferir se saiu uma nova resolução do CGSN.'));

// 9. Referências
c.push(h1('9. Referências normativas'));
[
  'Emenda Constitucional nº 132/2023.',
  'Lei Complementar nº 123/2006: art. 2º, I e §6º; art. 3º, §1º e §19; art. 18, §§ 1º, 2º, 5º-B, 5º-D, 5º-F, 5º-I, 5º-J, 5º-K, 5º-M, 24, 25 e 26; art. 23.',
  'Lei Complementar nº 155/2016 (redação atual dos §§ do art. 18 sobre o Fator R).',
  'Lei Complementar nº 214/2025: arts. 41, §5º; 516; 541 a 544.',
  'Lei Complementar nº 227/2026: art. 168.',
  'Resolução CGSN nº 140/2018: arts. 2º, 4º, 21, 22, 22-A, 25, 26, 27, 40-C a 40-E, 144-C a 144-E; Anexos III e V.',
  'Resolução CGSN nº 190, de 04/08/2026 (DOU de 10/08/2026).',
  'Resolução CGSN nº 196, de 16/11/2026 (DOU de 24/11/2026).',
  'Lei nº 8.212/1991, art. 32, IV (declaração das remunerações).',
].forEach(x => c.push(b(x)));

// ---------------- DOCUMENTO ----------------
const doc = new Document({
  creator: 'ROF Contabilidade',
  title: 'Simples Nacional 2027 - Panorama do Fator R',
  styles: {
    default: { document: { run: { font: 'Arial', size: 21 } } },
    paragraphStyles: [
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: 'Arial', size: 30, bold: true, color: AZUL },
        paragraph: { spacing: { before: 360, after: 160 }, keepNext: true, outlineLevel: 0,
          border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: AZUL, space: 4 } } } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: 'Arial', size: 25, bold: true, color: AZUL },
        paragraph: { spacing: { before: 280, after: 120 }, keepNext: true, outlineLevel: 1 } },
      { id: 'Heading3', name: 'Heading 3', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: 'Arial', size: 22, bold: true, color: CINZA },
        paragraph: { spacing: { before: 200, after: 100 }, keepNext: true, outlineLevel: 2 } },
    ],
  },
  numbering: { config: [
    { reference: 'bul', levels: [
      { level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 270 } } } },
      { level: 1, format: LevelFormat.BULLET, text: '–', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 1080, hanging: 270 } } } }] },
    { reference: 'num', levels: [
      { level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
    headers: { default: new Header({ children: [new Paragraph({ alignment: AlignmentType.RIGHT, children: [t('ROF Contabilidade  |  Simples Nacional 2027 — Fator R', { size: 16, color: CINZA })] })] }) },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [t('Página ', { size: 16, color: CINZA }), new TextRun({ children: [PageNumber.CURRENT], size: 16, color: CINZA })] })] }) },
    children: c,
  }],
});

Packer.toBuffer(doc).then(buf => { fs.writeFileSync(process.argv[2], buf); console.log('ok'); });
