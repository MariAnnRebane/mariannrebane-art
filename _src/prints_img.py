import numpy as np
from PIL import Image, ImageOps, ImageFilter
from scipy import ndimage as ndi
import images as I
U='/mnt/user-data/uploads/'
PAPER=np.array([244,241,236],float)
def uniform(path, side=0.08, top=0.08, bottom=0.2):
    im=ImageOps.exif_transpose(Image.open(path)).convert('RGB'); W,H=im.size; s=max(W,H)/700
    sm=im.resize((round(W/s),round(H/s)),Image.BILINEAR); a=np.asarray(sm).astype(float); g=a.mean(2)
    b=np.concatenate([g[:6].ravel(),g[-6:].ravel(),g[:,:6].ravel(),g[:,-6:].ravel()]); paper=np.median(b)
    pm=ndi.binary_opening(np.abs(g-paper)>38,iterations=3)
    lab,n=ndi.label(pm); sizes=ndi.sum(pm,lab,range(1,n+1)); pm=lab==(1+int(np.argmax(sizes)))
    ys,xs=np.where(pm); x0,x1,y0,y1=xs.min(),xs.max(),ys.min(),ys.max()
    valid=~ndi.binary_dilation(pm,iterations=14)
    ill=np.zeros_like(a)
    for c in range(3):
        v=ndi.maximum_filter(a[...,c],size=9)*valid
        ill[...,c]=ndi.gaussian_filter(v,25)/np.maximum(ndi.gaussian_filter(valid.astype(float),25),1e-3)
    ill=np.maximum(ill,60)
    # upsample illumination to full res
    ill_full=np.stack([np.asarray(Image.fromarray(ill[...,c].astype(np.float32),mode='F').resize((W,H),Image.BILINEAR)) for c in range(3)],-1)
    orig=np.asarray(im).astype(float)
    pcol=np.median(np.stack([a[...,c][valid] for c in range(3)],-1),axis=0)
    inside=np.clip(orig*(PAPER/pcol),0,255)
    flat=np.clip(orig/ill_full*PAPER,0,255)
    L=flat.mean(2,keepdims=True); k=np.clip((L-PAPER.mean()+14)/10,0,1)
    flat=flat*(1-k)+PAPER*k
    pmf=ndi.gaussian_filter(ndi.binary_dilation(pm,iterations=6).astype(np.float32),4)
    pmf=np.asarray(Image.fromarray(pmf,mode='F').resize((W,H),Image.BILINEAR))[...,None]
    out=inside*pmf+flat*(1-pmf)
    pw,ph=(x1-x0)*s,(y1-y0)*s; cx0,cy0=x0*s,y0*s
    box=(cx0-side*pw,cy0-top*ph,cx0+pw+side*pw,cy0+ph+bottom*ph)
    res=Image.fromarray(out.astype(np.uint8))
    # pad canvas with PAPER if box leaves image
    bx=[round(v) for v in box]; cv=Image.new('RGB',(bx[2]-bx[0],bx[3]-bx[1]),tuple(int(v) for v in PAPER))
    cv.paste(res,(-bx[0],-bx[1])); return cv
SPEC=['haldjas-1:969baa2a','haldjas-2:ca892e61','draakon-1:1bc7ad9b','harilik-paevakoer-1:d8c5084e','unenagudes-1:1a126c29','kuma-1:0d706e14','kuma-2:d77da9b8',
 'iirise-oitsemine-1:d3b43ded','iirise-oitsemine-2:6f59d609','iirise-oitsemine-3:cb3f5c81','iirise-oitsemine-4:68614e36','iirise-oitsemine-5:cbef5b3b']
if __name__=='__main__':
    ims=[]
    for sp in SPEC:
        nm,f=sp.split(':'); im=uniform(U+f+'-image.jpg'); I.both(im,nm); ims.append(im.resize((360,round(360*im.height/im.width))))
    H=max(i.height for i in ims); sheet=Image.new('RGB',(360*6,H*2),(150,150,150))
    for k,t in enumerate(ims): sheet.paste(t,((k%6)*360,(k//6)*H))
    sheet.save('/home/claude/sheet_prints3.png')
