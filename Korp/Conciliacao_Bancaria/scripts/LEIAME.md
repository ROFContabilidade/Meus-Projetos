# Conciliação Sicredi × razão 2871 – Korp (Matriz 70514-7 / Filial 83185-9)

Extrato do Sicredi em PDF-imagem (sem texto) → OCR com `rapidocr-onnxruntime`; razão da Korp em PDF com texto → `pdftotext -layout`.

1. `pdftoppm -r 200 -png EXTRATO.pdf MTZ_11` (nomes MTZ_MM / FIL_MM) e `python3 ocr.py "img/*.png" ocr.json`
2. `python3 parse_ext.py ocr.json bank.pkl` – monta as linhas e confere a sequência de saldos (0 quebras = leitura certa)
3. `python3 fixdesc.py bank.pkl img` – relê as descrições que o OCR não pegou
4. `pdftotext -layout Razao.pdf razao.txt` e `python3 parse_raz.py razao.txt '2871 - Banco' raz_mtz.pkl`
5. `python3 porDia.py bank.pkl raz_mtz.pkl MTZ` – dias com diferença; `python3 dia.py bank.pkl raz_mtz.pkl MTZ 19/11/2026` – detalhe do dia
6. Itens de correção são escritos à mão em `build.py` (lista IT) e a planilha é gerada com `python3 build.py <pasta> Matriz|Filial saida.xlsx` (precisa de `transf.pkl`, o cruzamento das transferências).
