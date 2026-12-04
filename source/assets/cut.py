from PIL import Image, ImageDraw
import glob
src='/mnt/user-data/uploads/Downloads/'
for f in sorted(glob.glob(src+'Gemini*.png')):
    im=Image.open(f).convert('RGB'); n=f.split('_')[-1][:4]
    m=im.copy()
    W,H=im.size
    seeds=[(x,y) for x in range(0,W,64) for y in (0,H-1)]+[(x,y) for y in range(0,H,64) for x in (0,W-1)]
    for s in seeds:
        p=m.getpixel(s)
        if p!=(255,0,255) and min(p)>235: ImageDraw.floodfill(m,s,(255,0,255),thresh=22)
    a=Image.new('L',im.size,255); a.putdata([0 if p==(255,0,255) else 255 for p in m.getdata()])
    # 생성 워터마크 등 모서리 잔여물은 그대로 두고 여백만 자름
    out=im.convert('RGBA'); out.putalpha(a)
    out=out.crop(a.getbbox()); out.thumbnail((360,360),Image.LANCZOS); out.save(n+'.png'); print(n,out.size)
