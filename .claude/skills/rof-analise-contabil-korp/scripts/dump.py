import sys
from python_calamine import CalamineWorkbook
wb=CalamineWorkbook.from_path(sys.argv[1])
for sh in wb.sheet_names:
    print('### SHEET',sh)
    for r in wb.get_sheet_by_name(sh).to_python():
        v=[str(c) for c in r if c not in (None,'')]
        if v: print(' | '.join(v))
