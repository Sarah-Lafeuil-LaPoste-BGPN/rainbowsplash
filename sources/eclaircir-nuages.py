# Éclaircit les ombres grises des nuages 3D : python eclaircir-nuages.py dossier_source dossier_sortie
import sys,numpy as np
from PIL import Image
for k in(1,2,3):
    a=np.array(Image.open(f'{sys.argv[1]}/nuage_{k}.webp').convert('RGBA')).astype(float)
    l=a[...,:3].mean(-1,keepdims=True)/255
    o=np.clip((1-l)*.5,0,1)                       # ombre réduite de moitié
    c=255*(1-o*np.array([1.15,.62,.18]))          # et teintée bleu ciel
    Image.fromarray(np.dstack([np.clip(c,0,255),a[...,3]]).astype('uint8'),'RGBA').save(f'{sys.argv[2]}/nuage_{k}.webp',quality=86,method=6)
