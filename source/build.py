import base64,io
from PIL import Image
v1=open('app/index_v1.html',encoding='utf-8').read()
pitch=v1.split('/*PITCH-START*/')[1].split('/*PITCH-END*/')[0]
imgs={}
for k,f in dict(base='rjy3',jump='7yov',cheer='bvmk',think='xf4c').items():
    b=io.BytesIO(); Image.open(f'assets/{f}.png').quantize(128,method=Image.Quantize.FASTOCTREE).save(b,'PNG',optimize=True)
    imgs[k]='data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
import json
s=open('src.html',encoding='utf-8').read().replace('//__PITCH__',pitch).replace('{/*__IMG__*/}',json.dumps(imgs))
open('app/index.html','w',encoding='utf-8').write(s); print(len(s))
