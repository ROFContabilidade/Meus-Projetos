import pickle,sys
from PIL import Image
from rapidocr_onnxruntime import RapidOCR
eng=RapidOCR(); B=pickle.load(open(sys.argv[1],'rb'))
n=0
for k,st in B.items():
    for r in st['recs']:
        if len(r['desc'].replace(' ',''))<12:
            im=Image.open(f"{sys.argv[2]}/{r['pg']}"); c=im.crop((250,r['y']-28,1050,r['y']+28)); c=c.resize((c.width*2,c.height*2))
            c.save('/tmp/claude-0/s/077453034098/scratchpad/crop.png')
            res,_=eng('/tmp/claude-0/s/077453034098/scratchpad/crop.png')
            t=' '.join(x[1] for x in sorted(res or [],key=lambda x:x[0][0][0]))
            print(k,r['data'],r['valor'],'->',t); r['desc']=t or r['desc']; n+=1
pickle.dump(B,open(sys.argv[1],'wb')); print(n)
