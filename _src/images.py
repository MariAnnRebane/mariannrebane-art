import os, json, shutil
from PIL import Image, ImageFilter, ImageOps
import numpy as np
OUT='out/assets/img'
os.makedirs(OUT,exist_ok=True)
def save(im,name,maxside,q):
    im=im.convert('RGB')
    w,h=im.size;k=min(1,maxside/max(w,h))
    if k<1: im=im.resize((round(w*k),round(h*k)),Image.LANCZOS)
    im.save(f'{OUT}/{name}.jpg',quality=q,optimize=True,progressive=True)
def both(im,name,full=1800,thumb=900):
    save(im,name,full,84); save(im,name+'-s',thumb,80)
def plate_crop(path,pad=0.07,square=True):
    im=ImageOps.exif_transpose(Image.open(path)).convert('RGB')
    W,H=im.size; s=max(W,H)/600
    sm=im.resize((round(W/s),round(H/s)),Image.BILINEAR).convert('L')
    a=np.asarray(sm).astype(float)
    b=np.concatenate([a[:6].ravel(),a[-6:].ravel(),a[:,:6].ravel(),a[:,-6:].ravel()])
    paper=np.median(b)
    m=(np.abs(a-paper)>35).astype(np.uint8)*255
    mi=Image.fromarray(m).filter(ImageFilter.MinFilter(7))
    m=np.asarray(mi)>0
    ys,xs=np.where(m)
    x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    x0,x1,y0,y1=[v*s for v in (x0-3,x1+3,y0-3,y1+3)]
    cx,cy=(x0+x1)/2,(y0+y1)/2;w,h=x1-x0,y1-y0
    if square: w=h=max(w,h)
    w*=1+2*pad;h*=1+2*pad
    box=(max(0,cx-w/2),max(0,cy-h/2),min(W,cx+w/2),min(H,cy+h/2))
    return im.crop(tuple(round(v) for v in box)),box
if __name__=='__main__':
    # existing items
    old=json.load(open('src/items_old.json'))
    for it in old:
        for n,tok in enumerate(it['imgs']):
            i=int(tok.strip('@'))
            im=Image.open(f'src/raw/{i}.jpg')
            nm=f"{it['id']}-{n+1}"
            shutil.copy(f'src/raw/{i}.jpg',f'{OUT}/{nm}.jpg'); save(im,nm+'-s',900,80)
    for i,nm in ((6,'hero'),(7,'statement')):
        shutil.copy(f'src/raw/{i}.jpg',f'{OUT}/{nm}.jpg')
    U='/mnt/user-data/uploads/'
    prints={'haldjas-1':('969baa2a-image.jpg',1),'haldjas-2':('ca892e61-image.jpg',1),
      'draakon-1':('1bc7ad9b-image.jpg',1),'paevakoer-1':('d8c5084e-image.jpg',1),'unenagudes-1':('1a126c29-image.jpg',1),
      'kuma-1':('0d706e14-image.jpg',0),'kuma-2':('d77da9b8-image.jpg',0)}
    for nm,(f,sq) in prints.items():
        im,box=plate_crop(U+f,square=bool(sq),pad=0.06 if sq else 0.05)
        both(im,nm); print(nm,im.size,[round(v) for v in box])
