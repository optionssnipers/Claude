# usage: python3 prep_photo.py <cutout.png> [out.png]  -> square head-and-shoulders crop (default logos/wasi.png)
import sys
from PIL import Image
im=Image.open(sys.argv[1]).convert('RGBA'); out=sys.argv[2] if len(sys.argv)>2 else 'logos/wasi.png'
bb=im.getchannel('A').point(lambda a:255 if a>40 else 0).getbbox() or (0,0,im.width,im.height)
x0,y0,x1,y1=bb; w,h=x1-x0,y1-y0; s=min(w,int(h*0.92)) if h>w else w
cx=(x0+x1)//2; l=max(0,min(im.width-s,cx-s//2)); t=y0
c=im.crop((l,t,l+s,min(im.height,t+s))); c.thumbnail((700,700)); c.save(out); print(out,c.size)
