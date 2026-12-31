"""Fond de la fenêtre d'installation de Splash. Produit fond.html (image seule) et maquette.html (fenêtre du Finder simulée).
Fenêtre utile 680 x 410 points, icônes de 128 points centrées en (190,200) et (490,200), texte 13. Rien d'essentiel sous y = 300 (barres du Finder).
L'image est plus grande que la fenêtre : si la personne agrandit, la mer et le ciel continuent.
Le Finder écrit les noms en noir sur un fond en image, en apparence claire comme sombre (constaté pour Wideye) : eau claire #7FCDF4 sous les noms."""
import math
W,H=1400,900
def vague(y,a,l,ph,c):
    p=" ".join(f"L{x} {y+a*math.sin(2*math.pi*x/l+ph)+a*.35*math.sin(4*math.pi*x/l+ph*1.7):.1f}" for x in range(0,W+7,6)); return f'<path fill="{c}" d="M0 {H}{p.replace("L","L",1)}L{W} {H}Z"/>'
def goutte(x,y,r,ang,c="#1E79C0"):  # pointe vers l'arrière du mouvement
    return f'<path transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({r/10})" fill="{c}" d="M-19 0C-10 -3 -7 -10 2 -10A10 10 0 0 1 2 10C-7 10 -10 3 -19 0Z"/>'
def arc(t): # de Splash vers Applications
    x0,y0,x1,y1,x2,y2=262,156,344,46,418,156
    x=(1-t)**2*x0+2*t*(1-t)*x1+t*t*x2; y=(1-t)**2*y0+2*t*(1-t)*y1+t*t*y2
    dx=2*(1-t)*(x1-x0)+2*t*(x2-x1); dy=2*(1-t)*(y1-y0)+2*t*(y2-y1); return x,y,math.degrees(math.atan2(dy,dx))
g=""
for t,r in((.05,4),(.21,5),(.38,6),(.56,7),(.75,8)): x,y,a=arc(t); g+=goutte(x,y,r,a)
x,y,a=arc(1); g+=f'<path transform="translate({x:.1f} {y:.1f}) rotate({a:.1f})" d="M-15 -14L2 0L-15 14" fill="none" stroke="#1E79C0" stroke-width="7.5" stroke-linecap="round" stroke-linejoin="round"/>'
import random;random.seed(4);sable="".join(f'<circle cx="{random.randint(0,W)}" cy="{random.randint(392,H)}" r="{random.choice([1.2,1.6,2])}" fill="{random.choice(["#C9AE76","#FFF3D2"])}"/>' for _ in range(420))
SVG=f'''<svg class="mer" width="{W}" height="{H}" viewBox="0 0 {W} {H}">{vague(202,9,470,.6,"#C4E9FB")}{vague(222,9,390,2.6,"#A5DDF8")}{vague(250,6,340,4.4,"#7FCDF4")}{vague(322,7,430,2.2,"#5DBFF0")}{vague(376,7,520,1.1,"#EBD7A6")}{sable}{g}</svg>'''
CSS=f'''@font-face{{font-family:B;src:url(/mnt/project-files/site-en-ligne/fonts/baloo2-700.woff2)}}@font-face{{font-family:N;font-weight:200 1000;src:url(/mnt/project-files/site-en-ligne/fonts/nunito.woff2)}}
*{{box-sizing:border-box;margin:0}}.fond{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:radial-gradient(420px 300px at 690px -30px,#FFF3C4,#FFF3C400),linear-gradient(#CBEBFC,#F3FBFF 250px)}}
.mer{{position:absolute;inset:0}}.fond img{{position:absolute}}.t{{position:absolute;top:18px;left:0;width:680px;text-align:center;color:#0E2F5A}}.t b{{display:block;font:700 27px/1.15 B}}.t span{{font:700 16px/1.4 N}}'''
N="/mnt/project-files/site/img/nuage_"
BULLES="".join(f'<img src="/mnt/project-files/site/img/bulle_m.webp" style="left:{x}px;top:{y}px;width:{d}px">' for x,y,d in((44,318,26),(74,296,14),(612,306,22),(642,334,13),(334,330,16),(354,310,9)))
FOND=f'''<div class="fond"><img src="{N}1.webp" style="left:-46px;top:62px;width:170px;opacity:.75"><img src="{N}2.webp" style="left:566px;top:58px;width:150px;opacity:.75"><img src="{N}3.webp" style="left:900px;top:40px;width:200px;opacity:.6">{SVG}{BULLES}
<div class="t"><b>Drag Splash into Applications</b><span lang="fr">Glissez Splash dans Applications</span></div></div>'''
open("fond.html","w").write(f"<!DOCTYPE html><meta charset=utf-8><style>{CSS}</style>{FOND}")
DOSSIER='''<svg width="128" height="128" viewBox="0 0 128 128"><defs><linearGradient id="a" x2="0" y2="1"><stop stop-color="#4FB4FA"/><stop offset="1" stop-color="#0A7BEF"/></linearGradient></defs><path fill="#0A6BD6" d="M10 28a8 8 0 0 1 8-8h26c4 0 6 2 8 4l4 4h54a8 8 0 0 1 8 8v20H10z"/><rect x="10" y="36" width="108" height="72" rx="9" fill="url(#a)"/><g fill="none" stroke="#0A62C4" stroke-width="5" stroke-linecap="round"><path d="M67 54L48 88M61 54L80 88M42 78h44"/></g></svg>'''
def fen(sombre):
    t="#fff" if sombre else "#1d1d1f"; b="#2b2b2d" if sombre else "#f6f6f6"
    return f'''<div class="fen" style="--t:{t};--b:{b}"><div class="barre"><i style="background:#ff5f57"></i><i style="background:#febc2e"></i><i style="background:#28c840"></i><b>Splash</b></div><div class="vue">{FOND}
<div class="ic" style="left:126px"><img src="/mnt/project-files/icone/splash-macos-1024.png" width="128" height="128"><span>Splash</span></div><div class="ic" style="left:426px">{DOSSIER}<span>Applications</span></div></div></div>'''
open("maquette.html","w").write(f'''<!DOCTYPE html><meta charset=utf-8><style>{CSS}
body{{background:#D7E3EC;padding:36px;display:flex;gap:36px;width:max-content}}.fen{{width:680px;border-radius:14px;overflow:hidden;box-shadow:0 18px 50px #0E2F5A55,0 0 0 1px #0002}}.barre{{height:40px;background:var(--b);color:var(--t);display:flex;align-items:center;gap:8px;padding:0 14px;font:600 14px Inter,sans-serif}}.barre i{{width:13px;height:13px;border-radius:9px}}.barre b{{margin-left:12px;font-weight:600}}
.vue{{position:relative;height:410px;overflow:hidden}}.vue>.ic{{position:absolute;top:136px;width:128px;text-align:center}}.ic img,.ic svg{{display:block}}.ic span{{font:500 13px/1.3 Inter,"Helvetica Neue",Arial,sans-serif;color:#000;display:block;margin-top:5px}}</style>{fen(0)}{fen(1)}''')
