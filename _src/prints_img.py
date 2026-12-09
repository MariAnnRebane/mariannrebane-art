import numpy as np, os
from PIL import Image, ImageOps, ImageFilter, ImageDraw
import images as I
U='/mnt/user-data/uploads/'
PAPER=(244,241,236)
def uniform(path, circle=True, pad=0.045):
    im=ImageOps.exif_transpose(Image.open(path)).convert('RGB'); W,H=im.size; s=max(W,H)/600
    sm=np.asarray(im.resize((round(W/s),round(H/s)),Image.BILINEAR).convert('L')).astype(float)
    b=np.concatenate([sm[:6].ravel(),sm[-6:].ravel(),sm[:,:6].ravel(),sm[:,-6:].ravel()]); paper=np.median(b)
    m=(np.abs(sm-paper)>35).astype(np.uint8)*255
    m=np.asarray(Image.fromarray(m).filter(ImageFilter.MinFilter(7)))>0
    ys,xs=np.where(m); x0,x1,y0,y1=[v*s for v in (xs.min()-3,xs.max()+3,ys.min()-3,ys.max()+3)]
    # level paper colour to PAPER (per channel, from border median of full-res)
    a=np.asarray(im).astype(float)
    bb=np.concatenate([a[:12].reshape(-1,3),a[-12:].reshape(-1,3),a[:,:12].reshape(-1,3),a[:,-12:].reshape(-1,3)]); pc=np.median(bb,axis=0)
    a=np.clip(a*(np.array(PAPER)/pc),0,255)
    # mask
    K=4; mk=Image.new('L',(W*K//2,H*K//2),0); d=ImageDraw.Draw(mk); r=K/2
    e=1.02 if circle else 1.006
    cx,cy=(x0+x1)/2,(y0+y1)/2; w=(x1-x0)*e; h=(y1-y0)*e
    box=[(cx-w/2)*r,(cy-h/2)*r,(cx+w/2)*r,(cy+h/2)*r]
    (d.ellipse if circle else d.rectangle)(box,fill=255)
    mk=mk.resize((W,H),Image.LANCZOS); mm=np.asarray(mk).astype(float)[...,None]/255
    out=a*mm+np.array(PAPER)*(1-mm)
    res=Image.fromarray(out.astype(np.uint8))
    if circle: w=h=max(w,h)
    w*=1+2*pad; h*=1+2*pad
    return res.crop(tuple(round(v) for v in (max(0,cx-w/2),max(0,cy-h/2),min(W,cx+w/2),min(H,cy+h/2))))
SPEC={'haldjas-1':('969baa2a-image.jpg',1),'haldjas-2':('ca892e61-image.jpg',1),'draakon-1':('1bc7ad9b-image.jpg',1),
 'harilik-paevakoer-1':('d8c5084e-image.jpg',1),'unenagudes-1':('1a126c29-image.jpg',1),
 'kuma-1':('0d706e14-image.jpg',0),'kuma-2':('d77da9b8-image.jpg',0),
 'iirise-oitsemine-1':('d3b43ded-image.jpg',1),'iirise-oitsemine-2':('6f59d609-image.jpg',1),'iirise-oitsemine-3':('cb3f5c81-image.jpg',1),
 'iirise-oitsemine-4':('68614e36-image.jpg',1),'iirise-oitsemine-5':('cbef5b3b-image.jpg',1)}
if __name__=='__main__':
    ims=[]
    for nm,(f,c) in SPEC.items():
        im=uniform(U+f,bool(c),0.045 if c else 0.03); I.both(im,nm); ims.append(im.resize((360,round(360*im.height/im.width))))
    H=max(i.height for i in ims); sheet=Image.new('RGB',(360*6,H*2),(150,150,150))
    for k,t in enumerate(ims): sheet.paste(t,((k%6)*360,(k//6)*H))
    sheet.save('/home/claude/sheet_prints2.png')
