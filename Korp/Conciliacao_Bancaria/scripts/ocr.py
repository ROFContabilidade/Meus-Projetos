import sys,glob,json,os
from rapidocr_onnxruntime import RapidOCR
eng=RapidOCR()
out={}
for f in sorted(glob.glob(sys.argv[1])):
    res,_=eng(f)
    items=[]
    for box,txt,conf in (res or []):
        xs=[p[0] for p in box]; ys=[p[1] for p in box]
        items.append(dict(x0=min(xs),x1=max(xs),y=(min(ys)+max(ys))/2,h=max(ys)-min(ys),t=txt,c=conf))
    out[os.path.basename(f)]=items
    print(f,len(items),file=sys.stderr)
json.dump(out,open(sys.argv[2],'w'),ensure_ascii=False)
