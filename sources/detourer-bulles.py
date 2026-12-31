# Détoure les 3 bulles d'air de la planche d'objets : verre rendu transparent (le gris du fond est retiré).
import numpy as np
from PIL import Image
im=np.asarray(Image.open("/mnt/project-files/assets-prototype/objets/planche-objets.jpg").convert("RGB")).astype(float)
S="/mnt/project-files/site/img/"
for nom,cx,cy,r in(("bulle_l",394,188.500,82),("bulle_m",244,259.500,60),("bulle_s",351,350,60)):
    # affiner centre et rayon : extension des pixels bleutés
    y0,x0,m=int(cy-r-14),int(cx-r-14),2*r+28
    c=im[y0:y0+m,x0:x0+m];bleu=(c[...,2]-c[...,0])>14
    yy,xx=np.mgrid[0:m,0:m];bleu&=np.hypot(xx-m/2,yy-m/2)<r+9
    ys,xs=np.where(bleu.sum(1)>3)[0],np.where(bleu.sum(0)>3)[0]
    ccx,ccy=(xs[0]+xs[-1])/2,(ys[0]+ys[-1])/2;R=max(xs[-1]-xs[0],ys[-1]-ys[0])/2+1
    fond=np.array([157,157,157.])
    d=c-fond;a=np.where(d>0,d/(255-fond),-d/fond).max(2)
    a=np.clip((a-.03)/.97,0,1)
    F=fond+d/np.maximum(a,1e-3)[...,None]
    a=np.clip(a*1.25,0,1)*np.clip(R+.5-np.hypot(xx-ccx,yy-ccy),0,1)
    o=np.dstack([np.clip(F,0,255),a*255]).round().astype("uint8")
    b=[int(ccx-R-1),int(ccy-R-1),int(ccx+R+2),int(ccy+R+2)]
    Image.fromarray(o,"RGBA").crop(b).save(S+nom+".webp",quality=90,exact=False);print(nom,round(R,1),b)
