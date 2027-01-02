import re
def wave(col,amp,h,cls,p):
    d=f"M0 {h/2} "
    for i in range(8): d+=f"q 90 {-amp if i%2==0 else amp} 180 0 "
    d+=f"V{h} H0 Z"
    return f'<div class="wave {cls}" data-p="{p}" aria-hidden="true"><svg viewBox="0 0 1440 {h}" preserveAspectRatio="none"><path fill="{col}" d="{d}"/></svg></div>'
import random; random.seed(4)
def bulles(n,ps,bord=True,haut=4):
    # bord : bulles dans les marges, jamais derrière le texte (RGAA 3.2)
    o=""
    for i in range(n):
        s=random.choice([18,24,34,50,78]);c="bl" if s>60 else random.choice(["bm","bs"])
        pos=f"{random.choice(['left','right'])}:calc(50% + min(580px,50% - 20px) + 6px + max(0px,50% - 600px)*{random.random()*.8:.2f})" if bord else f"left:{random.randint(2,94)}%"
        o+=f'<i class="b {c}" data-p="{random.choice(ps)}" style="{pos};top:{random.randint(haut,94)}%;width:{s}px;height:{s}px"></i>'
    return o
CSS='''
*{box-sizing:border-box;min-width:0}
html{scroll-behavior:smooth;scroll-padding-top:80px}
body{margin:0;color-scheme:light;background:#0E2F5A;color:#0E2F5A;font:500 17px/1.55 Nunito,system-ui,sans-serif;overflow-x:clip}
img{max-width:100%;height:auto;display:block}
h1,h2,h3{font-family:"Baloo 2",Nunito,sans-serif;font-weight:700;line-height:1.08;margin:0;text-wrap:balance}
h1{font-size:clamp(36px,5.4vw,60px)}h2{font-size:clamp(30px,4vw,46px)}h3{font-size:24px}
p{margin:0}a{color:inherit}
.in{width:min(1160px,100% - 40px);margin-inline:auto;position:relative;z-index:1}
.btn,button{font:800 16px/1.2 Nunito,system-ui,sans-serif;min-height:46px;padding:12px 22px;border:2px solid transparent;border-radius:26px;cursor:pointer;display:inline-flex;align-items:center;justify-content:center;text-decoration:none}
.pri{background:#175E99;color:#fff}.pri:hover{background:#0E4470}
.sec{background:#fff;color:#0E2F5A;border-color:#175E99}.sec:hover{background:#EAF6FE}
:focus-visible{outline:3px solid #0E2F5A;outline-offset:3px;box-shadow:0 0 0 3px #fff}
.skip{position:absolute;left:16px;top:-80px;z-index:20;background:#fff;padding:12px 18px;border-radius:12px}.skip:focus{top:12px}
header .in{z-index:auto}header{position:sticky;top:0;z-index:10;background:#fff;border-bottom:2px solid #A9D6F2}
header .in{display:flex;align-items:center;gap:6px 22px;min-height:64px}
.logo{font:700 26px/1 "Baloo 2",sans-serif;text-decoration:none;margin-right:auto;min-height:44px;display:flex;align-items:center;gap:10px}.logo img{width:46px;height:46px}.logo:hover img{animation:saute2 .6s}@keyframes saute2{40%{transform:translateY(-5px) rotate(-5deg)}}
header nav{display:flex;gap:4px}header nav a{padding:11px 12px;font-weight:700;text-decoration:none;border-radius:12px}header nav a:hover{background:#EAF6FE}
#calme{padding:0 14px;min-height:36px;height:36px;font-size:15px;border:1px solid #6E8FAE;gap:8px;position:relative}#calme::before,.pill::before{content:"";position:absolute;inset:-6px 0}
#calme svg{flex:none}.calm .ipause,html:not(.calm) .iplay{display:none}
#son{justify-self:start;gap:10px;margin-top:4px}#son svg{flex:none}.sonne #son .muet,html:not(.sonne) #son .ondes{display:none}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.langs{position:relative;flex:none}
.pill{position:relative;display:flex;gap:6px;height:36px;min-height:36px;padding:0 12px;border:1px solid #6E8FAE;background:#fff;color:#0E2F5A;font-size:15px;white-space:nowrap}.pill:hover,#calme:hover{background:#EAF6FE}
.chevron{transition:rotate .15s}[aria-expanded=true]>.chevron{rotate:180deg}
#lang-list{position:absolute;z-index:8;right:0;top:calc(100% + 10px);min-width:200px;margin:0;padding:8px;list-style:none;border:1px solid #A9D6F2;border-radius:20px;background:#fff;box-shadow:0 14px 34px #0e2f5a38}
#lang-list[hidden]{display:none}
#lang-list button{display:flex;justify-content:space-between;width:100%;min-height:46px;padding:0 14px;border:0;border-radius:12px;background:none;color:#0E2F5A;font-size:17px;font-weight:700}
#lang-list button:hover,#lang-list [aria-current]{background:#EAF6FE}
#lang-list [aria-current]::after{content:"";width:7px;height:13px;margin-right:4px;border:solid currentColor;border-width:0 2.5px 2.5px 0;rotate:45deg;translate:0 -2px}
section{position:relative;overflow-x:clip}
.hero{--mer:clamp(84px,13vh,130px);--nar:min(400px,74vw,46vh);box-sizing:border-box;min-height:clamp(600px,calc(100svh - 64px),980px);padding-bottom:calc(var(--mer) + .66*var(--nar));background:linear-gradient(#CDEEFD,#EAF8FF 46%,#BDE7FB 70%);overflow:hidden;overflow:clip}
.hero .in{padding-top:clamp(28px,6vh,72px);z-index:3;text-align:center;display:grid;justify-items:center;gap:16px}
.hero p{max-width:60ch;text-wrap:balance;font-size:clamp(17px,1.6vw,20px)}
.acts{display:flex;flex-wrap:wrap;gap:12px;justify-content:center}
.note{font-size:15px!important;font-weight:700}
.cl{position:absolute;left:0;z-index:1}.cl img{width:100%;animation:derive var(--d) linear var(--r) infinite;will-change:transform}
@keyframes derive{from{transform:translateX(100vw)}to{transform:translateX(-105%)}}
.soleil{position:absolute;inset:0;z-index:0;pointer-events:none;overflow:hidden;background:radial-gradient(circle at 100% 0,#FFFDF4 0,#FFF4C9e6 9%,#FFF3C69e 21%,#FFF7DB57 38%,#FFFBEE00 58%)}
.soleil i{position:absolute;right:-900px;top:-900px;width:1800px;height:1800px;background:repeating-conic-gradient(from 184deg,#fff0 0 5deg,#fffbe8b3 9deg,#fff0 14deg 19deg,#fffbe880 22deg,#fff0 27deg);-webkit-mask:radial-gradient(circle,#000 8%,#0009 30%,#0000 68%);mask:radial-gradient(circle,#000 8%,#0009 30%,#0000 68%);animation:rayons 24s ease-in-out infinite alternate}
@keyframes rayons{from{transform:rotate(-4deg);opacity:.65}to{transform:rotate(5deg);opacity:1}}
.star{position:absolute;left:50%;bottom:0;z-index:4;width:var(--nar);transform-origin:50% 90%}
.star{left:var(--x,50%);bottom:var(--mer)}.star>div{position:relative;transform:translateX(-50%) scale(var(--k,1));transform-origin:50% 100%}
.star img{width:100%}
/* au repos, l'eau arrive sous le sourire de Splash */
.nageur{position:relative;transform:translateY(18%)}.nageur .bond{position:absolute;inset:0;opacity:0}.star.saute-la .nageur img{opacity:0}.star.saute-la .nageur .bond{opacity:1}
/* gouttes plates, aux couleurs des trois vagues */
.embruns{position:absolute;left:50%;bottom:0}.embruns svg{position:absolute;left:0;top:0;opacity:0;overflow:visible}
.wave{position:absolute;left:0;width:100%;bottom:0;overflow:hidden;pointer-events:none}
.wave svg{display:block;width:200%;height:100%}
.w1{height:240px;z-index:2;bottom:calc(var(--mer) - 30px)}.w2{height:180px;z-index:3;bottom:calc(var(--mer) - 20px)}.w3{height:130px;z-index:5;bottom:calc(var(--mer) - 46px);overflow:visible}.w3::after{content:"";position:absolute;inset:calc(100% - 1px) 0 auto;height:200px;background:#5DBFF0}
.b{position:absolute;background:center/contain no-repeat;pointer-events:none}.bl{background-image:url(img/bulle_l.webp)}.bm{background-image:url(img/bulle_m.webp)}.bs{background-image:url(img/bulle_s.webp)}
.story{background:linear-gradient(#5DBFF0,#1B6FB3);padding:90px 0 70px}
.story .tete{max-width:640px;display:grid;gap:14px}
.duo{display:grid;gap:40px}
.stage{display:none}
.step{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr);gap:22px;align-items:center}
.bub{position:relative;background:#fff;border-radius:28px;padding:26px 28px;display:grid;gap:8px}
.step:nth-child(odd) img{order:0}
.steps{display:grid;gap:34px;margin-top:44px}
.demo{background:linear-gradient(#1B6FB3,#175E99);color:#fff;padding:56px 0 90px}
.demo .in{display:grid;gap:26px}.demo .txt{max-width:64ch;display:grid;gap:12px}
.mac{border-radius:26px;overflow:hidden;background:linear-gradient(160deg,#EAF6FE,#B9E2FA 60%,#8CC8EE);border:3px solid #0E2F5A;color:#0E2F5A;position:relative;height:560px}
.bar{display:flex;justify-content:flex-end;gap:16px;align-items:center;background:#fff;height:38px;padding:0 18px;font-weight:800;font-size:15px}
.bar svg{width:13px;height:17px;margin-right:6px;vertical-align:-3px}
.doc{position:absolute;left:4%;top:74px;width:46%;height:340px;background:#fff;border-radius:16px;border:2px solid #A9D6F2;padding:54px 26px;display:grid;gap:14px;align-content:start}
.doc::before{content:"";position:absolute;left:18px;top:18px;width:12px;height:12px;border-radius:50%;background:#A9D6F2;box-shadow:20px 0 #A9D6F2,40px 0 #A9D6F2}
.doc i{height:12px;border-radius:6px;background:#DCEFFB}
.pet{position:absolute;right:5%;bottom:14px;width:240px;height:240px}
.pet img{position:absolute;inset:0;width:100%;height:100%;object-fit:contain}
.pet .fx{inset:auto;left:50%;bottom:-8px;width:0;height:auto;transform:translateX(-50%)}
.pet .ic{inset:auto;right:-6px;top:10px;width:58px;height:auto}
.say{position:absolute;right:4%;bottom:262px;width:min(390px,92%);background:#fff;border-radius:24px;border:2px solid #A9D6F2;padding:18px 20px;display:grid;gap:14px}
.say::after{content:"";position:absolute;right:104px;bottom:-13px;width:22px;height:22px;background:#fff;border:solid #A9D6F2;border-width:0 2px 2px 0;transform:rotate(45deg)}
.say p{font-weight:800;font-size:19px;line-height:1.3}.say div{display:flex;flex-wrap:wrap;gap:8px}.say button{padding:10px 16px;font-size:15px;min-height:44px}
.demo .acts{justify-content:flex-start}
.calmos{background:#175E99;color:#fff;padding:70px 0 90px}
.calmos .in{display:grid;gap:44px}
.regles{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:34px 48px;margin:0;padding:0;list-style:none}
.regles li{display:grid;grid-template-columns:84px 1fr;gap:18px;align-items:start}.regles li img{width:84px;height:84px}.regles li div{display:grid;gap:6px}
.suivi{background:linear-gradient(#175E99,#12477A);color:#fff;padding:60px 0 100px}
.suivi .in{display:grid;gap:40px;align-items:center}
.suivi .txt{display:grid;gap:14px;max-width:56ch}
.fig{margin:0;display:grid;gap:12px}.fig figcaption{font-size:15px}
.win{background:#EAF6FE;color:#0E2F5A;border-radius:18px;overflow:hidden;box-shadow:0 0 0 1px #0E2F5A40,0 30px 70px #06182F8c;display:grid;font-size:15px;line-height:1.35}
.cote{display:none;position:relative;background:#B9E2FA;padding:14px 10px 220px}
.feux{display:flex;gap:8px;padding:0 4px 22px}.feux i{width:12px;height:12px;border-radius:50%;background:#FF5F57}.feux i+i{background:#FEBC2E}.feux i+i+i{background:#28C840}
.nav{display:flex;align-items:center;gap:10px;padding:7px 9px;border-radius:10px;font-weight:800}.nav img{width:25px;height:25px;object-fit:contain}.feux+.nav{background:#fff}
.eau{position:absolute;inset:auto 0 0;height:120px}.eau img{position:absolute;width:136px;left:50%;margin-left:-68px;bottom:104px;transform:scaleX(-1)}.eau svg{position:absolute;inset:0 0 auto;width:100%;height:20px;top:-19px}.onde{position:absolute;inset:0;opacity:.86}.eau b{position:absolute;inset:0;background:linear-gradient(#1B6FB3,#12508A)}
.corps{padding:24px 18px;display:grid;gap:14px;align-content:start}.corps .large,.tete{grid-column:1/-1}
.tete{display:flex;justify-content:space-between;align-items:center;gap:12px}.tete h3{font:800 28px/1.15 Nunito,sans-serif}.tete img{width:88px;flex:none}.corps p{color:#3A5878}
.card{background:#fff;border:1px solid #A9D6F2;border-radius:20px;padding:16px}.card h4{font:800 16px/1.3 Nunito,sans-serif;margin:0 0 12px}
.obj{display:flex;align-items:center;gap:14px}.ann{position:relative;width:96px;flex:none}.ann svg{display:block}.ann img{position:absolute;inset:20px;width:56px;height:56px;object-fit:contain}.nb{font-size:30px;line-height:1.1;font-weight:800}
.sem,.ver{display:grid;grid-template-columns:repeat(7,1fr);gap:4px;margin:0;padding:0;list-style:none;text-align:center;font-size:13px}.ver{grid-template-columns:repeat(auto-fit,minmax(74px,1fr));gap:12px 6px;font-weight:700;font-size:14px}
.sem div,.ver li{display:grid;justify-items:center;align-content:start;gap:3px}.sem b{font-size:14px}
.win .pl,.win .vi{display:block;width:100%;max-width:31px;height:38px;padding:3px;border-radius:9px;border:2px solid #1B6FB3;background:#CDE9FB}.win .vi{border:2px dashed #55799B;background:none}.ver .pl,.ver .vi{max-width:58px;height:66px;border-radius:14px;padding:5px}
.pau{display:flex;align-items:center;gap:14px}.pau img{width:46px;flex:none}.card.pau h4{margin:0;color:#AD2F6E}
.gestes{display:flex;flex-wrap:wrap;gap:10px;font-weight:800;pointer-events:none}.gestes span{padding:9px 16px;border-radius:99px;border:2px solid #1B6FB3;color:#175E99;background:#fff}.gestes span:first-child{background:#1B6FB3;color:#fff}
.win .av{display:grid;place-items:center;height:38px}.win .av::before,html[lang=fr] .sem>div:first-child i::before{content:"";width:8px;height:8px;border-radius:50%;background:#55799B}html[lang=fr] .sem>div:first-child{order:1}html[lang=fr] .sem>div:first-child i{display:grid;place-items:center;border-color:transparent}html[lang=fr] .sem>div:first-child img{display:none}
.pl img,.vi img{width:100%;height:100%;object-fit:contain;filter:saturate(1.35) contrast(1.12) brightness(.93)}
@media(min-width:640px){.win{grid-template-columns:188px 1fr}.cote{display:block}}
@media(min-width:700px){.corps{grid-template-columns:1fr 1.15fr;padding:28px 24px}}
small{font-size:14px}
.faq{background:linear-gradient(#12477A,#0E2F5A);color:#fff;padding:60px 0 80px}
.faq .in{display:grid;gap:28px}
details{border-bottom:2px solid #ffffff40}summary{cursor:pointer;font:700 21px/1.3 "Baloo 2",sans-serif;padding:18px 0}
details p{padding:0 0 22px;max-width:66ch}
.demo :focus-visible,.calmos :focus-visible,.suivi :focus-visible,.faq :focus-visible,.fond :focus-visible{outline-color:#fff;box-shadow:0 0 0 6px #0E2F5A}
.fond{background:#0E2F5A;color:#fff;height:760px;overflow:hidden;overflow:clip}
.fond .in{z-index:4;text-align:center;display:grid;justify-items:center;gap:16px;padding-top:50px}
.dodo{position:absolute;left:50%;bottom:96px;z-index:3;width:min(330px,66vw)}.dodo>div{transform:translateX(-50%);position:relative}
.dodo .z{position:absolute;left:78%;top:2%;width:28%;aspect-ratio:387/237;margin-left:-50%}.z img{position:absolute;transform-origin:20% 90%;animation:souffle 4.8s ease-in-out infinite}.z img+img{animation-delay:-4.1s}.z img+img+img{animation-delay:-3.4s}
.sol{position:absolute;left:0;width:100%;bottom:0}.sol svg{display:block;width:100%;height:100%}
.s1{height:300px;z-index:1}.s2{height:190px;z-index:2}.s3{height:110px;z-index:4;bottom:-10px}
.mer{position:absolute;z-index:5}
footer{background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='185' height='115'%3E%3Ccircle cx='14' cy='22' r='1.6' fill='%23C9AE76'/%3E%3Ccircle cx='63' cy='9' r='1.1' fill='%23FFF3D2'/%3E%3Ccircle cx='97' cy='41' r='1.4' fill='%23C9AE76'/%3E%3Ccircle cx='142' cy='18' r='1.2' fill='%23C9AE76'/%3E%3Ccircle cx='171' cy='57' r='1.7' fill='%23FFF3D2'/%3E%3Ccircle cx='38' cy='63' r='1.2' fill='%23C9AE76'/%3E%3Ccircle cx='118' cy='78' r='1.5' fill='%23FFF3D2'/%3E%3Ccircle cx='76' cy='95' r='1.3' fill='%23C9AE76'/%3E%3Ccircle cx='20' cy='104' r='1.3' fill='%23FFF3D2'/%3E%3Ccircle cx='155' cy='101' r='1.5' fill='%23C9AE76'/%3E%3C/svg%3E"),linear-gradient(#EBD7A6,#DCC38C);color:#0E2F5A;font-weight:700;padding:28px 0;position:relative;z-index:6;margin-top:-1px}footer a:hover{text-decoration-thickness:3px}footer .in{display:flex;flex-wrap:wrap;gap:8px 28px;align-items:center}footer nav{display:flex;flex-wrap:wrap;gap:4px 20px;margin-left:auto}footer a{padding:10px 0}
@keyframes souffle{0%,100%{transform:scale(.8);opacity:.78}45%{transform:scale(1.12);opacity:1}}
@keyframes flot{50%{transform:translate(-50%,-14px) rotate(2deg)}}
@keyframes houle{from{transform:translateX(0)}to{transform:translateX(-25%)}}
.pet [hidden]{display:none}.pet .fx{max-width:none}.jaillit{translate:0 var(--h,-15%)}.jaillit.saute{animation:jaillit .9s cubic-bezier(.2,.8,.3,1)}@keyframes jaillit{from{translate:0 14%}55%{translate:0 calc(var(--h,-15%) - 5%)}}
.mac:has(.jaillit) .say{bottom:304px}.pet:has(.jaillit) .ic{right:-36px;top:-14px}
@keyframes pouf{from{transform:translateX(-50%) scale(.3);opacity:0}}
/* Curseur bulle et boutons élastiques : le pointeur du système reste toujours visible */
#bulle{position:fixed;left:0;top:0;z-index:30;width:46px;height:46px;margin:-23px 0 0 -23px;pointer-events:none;opacity:0;transition:opacity .25s}
#bulle.vue{opacity:1}
#bulle i{position:absolute;inset:0;border-radius:50%;overflow:hidden;border:2px solid #175E99;box-shadow:0 0 0 2px #fff,inset 0 0 0 2px #ffffffb3;transition:background .2s}
#bulle i::after{content:"";position:absolute;left:18%;top:14%;width:24%;height:15%;border-radius:50%;background:#fff;box-shadow:0 0 2px #175E99;rotate:-35deg}
#bulle img{position:absolute;left:50%;top:56%;width:112%;max-width:none;translate:-50% -50%;scale:0;transition:scale .35s cubic-bezier(.3,1.9,.5,1)}
#bulle.colle i{background:#CDEEFD}#bulle.colle i::after{opacity:0}#bulle.colle img{scale:1}
.goutte{position:fixed;z-index:30;left:0;top:0;border-radius:50% 50% 50% 0;background:#7FCDF4;border:2px solid #175E99;pointer-events:none}
.calm #bulle{display:none}
/* place pour la bulle accrochée au coin d'un bouton : elle ne couvre aucun texte */
.acts{gap:16px}.hero .acts,.fond .btn{margin-top:10px}
.pomme{gap:10px}.pomme svg{flex:none;margin:-3px 0 0 -4px}
.etoile{gap:9px}.etoile svg{flex:none;margin-left:-4px;transition:rotate .5s cubic-bezier(.3,1.9,.5,1)}.etoile:hover svg,.etoile:focus-visible svg{rotate:72deg}
.say{gap:26px}.say div{gap:14px}
@keyframes saute{40%{transform:translateY(-46px)}}
.dodo>div{animation:flot 7.4s ease-in-out infinite}
/* chaque vague a sa longueur, sa vitesse et son point de départ ; à l'arrêt, elles restent décalées */
.w1 svg{width:270%;transform:translateX(-4%);animation:houle 52s linear -8.3s infinite}.w2 svg{width:220%;transform:translateX(-15%);animation:houle 29s linear -17.4s infinite}.w3 svg{width:185%;transform:translateX(-21%);animation:houle 15s linear -12.6s infinite}
.fx.on{animation:pouf .5s ease-out}.saute{animation:saute .7s ease-in-out}
.calm *{animation:none!important;transition:none!important}.calm .cl img{animation:derive var(--d) linear var(--r) infinite paused!important}.calm{scroll-behavior:auto}
@media(max-width:820px){header nav{display:none}}
@media(max-width:400px){.regles li{grid-template-columns:64px 1fr;gap:14px}.regles li img{width:64px;height:64px}}
@media(max-width:700px){.demo .b,.calmos .b,.suivi .b{display:none}.doc{width:74%;height:200px;top:60px}.step{grid-template-columns:1fr}.step img{width:200px}.pet{width:200px;height:200px}.say{bottom:222px}.mac{height:570px}.mac:has(.jaillit) .say{bottom:262px}.pet:has(.jaillit) .ic{right:-22px;top:-6px}.say::after{right:84px}}
@media(max-width:1060px){#calme{width:44px;padding:0}#calme span{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}
@media(max-width:480px){header .in{gap:10px}}
@media(min-width:960px){
.duo{grid-template-columns:1fr 1fr;gap:60px}
.stage{display:block;position:sticky;top:64px;height:calc(100vh - 64px)}
.stage img{position:absolute;left:50%;top:50%;width:min(500px,92%);transform:translate(-50%,-50%) scale(.94);opacity:0;transition:opacity .35s,transform .45s}
.stage img.on{opacity:1;transform:translate(-50%,-50%)}
.stage img.ef{width:min(620px,118%);max-width:none;top:66%}
.stage img.pt{width:62px;left:80%;top:24%}
.stage img.co{width:90px;left:16%;top:26%}
.steps{gap:0;margin:0}.step{grid-template-columns:1fr;min-height:78vh}.step img{display:none}
.bub::before{content:"";position:absolute;left:-13px;top:50%;width:28px;height:28px;margin-top:-14px;background:#fff;transform:rotate(45deg);border-radius:4px}
}
@media(min-width:1140px){.suivi .in{grid-template-columns:4fr 9fr}}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
'''

T={
"skip":("Skip to content","Aller au contenu"),"haut":("Splash, back to top","Splash, haut de page"),"nav":("Main navigation","Navigation principale"),"pied":("Footer","Pied de page"),
"n1":("The reminder","Le rappel"),"n2":("Try it","Essayer"),"n3":("Quiet mode","Discrétion"),"n4":("Your week","Suivi"),"n5":("Questions","Questions"),
"lang":("Language","Langue"),"pause":("Pause animations","Arrêter les animations"),"play":("Play animations","Relancer les animations"),"son1":("Turn sound on","Activer le son"),"son0":("Turn sound off","Couper le son"),
"h1":("Splash reminds you to drink water","Splash vous rappelle de boire de l’eau"),
"lede":("A little unicorn whale settles on your Mac’s desktop. It waves when it is time for a glass, then goes back to floating in its corner.","Une petite baleine-licorne s’installe sur le bureau de votre Mac. Elle vous fait signe quand c’est l’heure d’un verre, puis retourne flotter dans son coin."),
"c1":("Try a reminder","Essayer un rappel"),"c2":("Meet Splash","Découvrir Splash"),
"note":("In the works, for macOS 14 or later","En préparation, pour macOS 14 et versions suivantes"),
"alt1":("Splash, a white unicorn whale with a golden horn and a rainbow belly, smiles at the surface of the water","Splash, une baleine-licorne blanche à la corne dorée et au ventre arc-en-ciel, sourit au ras de l’eau"),
"sh":("A reminder in four beats","Un rappel en quatre temps"),"sp":("Here is what happens between two tasks.","Voici ce qui se passe entre deux dossiers."),
"s0h":("The day flies by","La journée file"),"s0p":("You are deep in your work and your glass is still in the kitchen. On your desktop, Splash is getting a little thirsty.","Vous êtes sur votre dossier, le verre est resté dans la cuisine. Au bureau, Splash commence à avoir un peu soif."),
"s1h":("Splash gives you a wave","Splash vous fait signe"),"s1p":("Every 90 minutes, a bubble opens above its head: “Time for a glass of water”. Your cursor stays where it is and nothing blocks your work.","Toutes les 90 minutes, une bulle s’ouvre au-dessus d’elle : « C’est l’heure d’un verre d’eau ». Votre curseur reste où il est et rien ne bloque votre travail."),
"s2h":("You drink together","Vous buvez ensemble"),"s2p":("One click on “Add a glass” is all it takes. The keyboard shortcut works too, without leaving your app.","Un clic sur « Ajouter un verre » suffit. Le raccourci clavier fonctionne aussi, sans quitter votre application."),
"s3h":("The splash gets bigger","Le splash grandit"),"s3p":("The first glass makes a small spray. The last one makes the big dive, stars included.","Au premier verre, c’est une petite gerbe d’eau. Au dernier, le grand plongeon, avec des étoiles."),
"dh":("Try a reminder","Essayer un rappel"),"dp":("You have already had 2 glasses this morning. Answer Splash as you would on your Mac.","Vous avez déjà bu 2 verres ce matin. Répondez à Splash comme sur votre Mac."),
"ex":("Demo inside the page: times and glasses are examples.","Démonstration dans la page : les heures et les verres sont des exemples."),
"rh":("Splash also knows when to keep quiet","Elle sait aussi se faire oublier"),
"r0h":("On a call, it waits","En visio, elle attend"),"r0p":("The reminder holds until your call is over.","Le rappel patiente jusqu’à la fin de votre appel."),
"r1h":("In full screen, it steps aside","En plein écran, elle se retire"),"r1p":("Your presentations and films stay undisturbed.","Vos présentations et vos films restent tranquilles."),
"r2h":("One follow-\u2060up, no more","Une seule relance"),"r2p":("Without an answer, Splash comes back once, then rests.","Sans réponse, Splash revient une fois, puis se repose."),
"r3h":("Away from your Mac? It can wait","Quand vous êtes loin du Mac, elle patiente"),"r3p":("Reminders do not pile up while you are gone.","Les rappels ne s’accumulent pas pendant votre absence."),
"r4h":("Everything works from the keyboard","Tout se fait aussi au clavier"),"r4p":("Every action is in the menu bar, with descriptions for VoiceOver.","Chaque action est dans la barre des menus, avec des textes pour VoiceOver."),
"r5h":("Animations can stop","Les animations s’arrêtent"),"r5p":("One setting reduces them or turns them off, like the button at the top of this page.","Un réglage les réduit ou les coupe, comme le bouton en haut de cette page."),
"uh":("Your water, day after day","Votre eau, jour après jour"),"u1":("The Splash window shows today’s glasses, the time of the next reminder and your average for the week.","La fenêtre de Splash montre vos verres du jour, l’heure du prochain rappel et la moyenne de votre semaine."),
"u2":("A day off or a day without a glass does not change that average. Only your active days count.","Un congé ou une journée sans verre ne change rien à cette moyenne. Seuls vos jours actifs comptent."),
"u3":("Splash also offers breaks: 5 minutes away from the screen after 60 minutes in front of it. If a glass is due soon, a single reminder covers both.","Splash vous propose aussi des pauses : 5 minutes loin de l’écran, après 60 minutes devant. Si un verre est prévu bientôt, un seul rappel suffit pour les deux."),
"u4":("There are 12 badges to collect, for your days, your goals and your breaks. Once you earn a badge, it’s yours to keep.","12 badges sont à collectionner, pour vos jours, vos objectifs et vos pauses. Un badge obtenu reste à vous."),
"wh":("Today","Aujourd’hui"),"n_b":("My badges","Mes badges"),"n_r":("Settings","Réglages"),"n_a":("About","À propos"),
"w0":("Good afternoon","Bon après-midi"),"wd":("Wednesday, June 17","Mercredi 17 juin"),"w2":("Next reminder: 3:15 PM","Prochain rappel : 15 h 15"),
"wm":("5.5 glasses on average per active day","5,5 verres en moyenne par jour actif"),"wb":("Sunday no glasses, Monday 5 glasses, Tuesday 6, Wednesday 4 so far, Thursday to Saturday to come","Lundi 5\u00a0verres, mardi 6, mercredi 4 pour le moment, jeudi à dimanche à venir"),
"j0":("Sun","dim."),"j1":("Mon","lun."),"j2":("Tue","mar."),"j3":("Wed","mer."),"j4":("Thu","jeu."),"j5":("Fri","ven."),"j6":("Sat","sam."),
"wg":("Today’s glasses","Vos verres du jour"),"b_p":("Breaks","Pauses"),"b_d":("3 breaks, 21 min","3 pauses, 21 min"),"b_a":("Add a glass","Ajouter un verre"),"b_u":("Undo last glass","Annuler le dernier verre"),"g0":("9:15 AM","9 h 15"),"g1":("10:45 AM","10 h 45"),"g2":("12:20 PM","12 h 20"),"g3":("1:45 PM","13 h 45"),"g4":("To come","À venir"),
"wx":("The Splash window, with example figures. The app is still in the works.","La fenêtre de Splash, avec des chiffres d’exemple. L’application est encore en préparation."),
"qh":("Your questions","Vos questions"),
"q0":("When can I install Splash?","Quand pourrai-je installer Splash ?"),"q0r":("The app is in the works, and a first prototype already runs on Mac. There is no release date yet.","L’application est en préparation, avec un premier prototype qui tourne déjà sur Mac. La date de sortie n’est pas encore fixée."),
"q1":("Do I really have to drink 6 glasses?","Faut-il vraiment boire 6 verres ?"),"q1r":("The starting goal is 6 glasses of 25 cl (about 8 fl oz). You can change it or do without one. If your doctor has told you to limit how much you drink, follow their advice.","L’objectif de départ est de 6 verres de 25 cl. Vous pouvez le modifier ou vous en passer. Si votre médecin vous a conseillé de limiter les boissons, suivez son avis."),
"q2":("Do tea and coffee count?","Le thé et le café comptent-ils ?"),"q2r":("Yes, every drink helps you stay hydrated. You add a glass whenever you like.","Oui, toutes les boissons participent à l’hydratation. Vous ajoutez un verre quand vous le souhaitez."),
"q3":("Where does my data go?","Où vont mes données ?"),"q3r":("It stays on your Mac. There is no account to create.","Elles restent sur votre Mac. Il n’y a pas de compte à créer."),
"q4":("What if I forget a day?","Que se passe-t-il si j’oublie une journée ?"),"q4r":("Nothing at all. Splash shows your average and does not count days in a row.","Rien du tout. Splash affiche votre moyenne et ne compte pas les jours d’affilée."),
"q5":("Can I hide Splash?","Puis-je masquer Splash ?"),"q5r":("Yes, from the drop in the menu bar. You can then get your reminders as notifications.","Oui, depuis la goutte de la barre des menus. Vous pouvez alors recevoir vos rappels en notification."),
"fh":("6 PM, Splash falls asleep","18 h, Splash s’endort"),"fp":("Its day ends with yours. See you tomorrow for the first glass!","Sa journée finit avec la vôtre. À demain pour le premier verre !"),"fb":("Back to the surface","Remonter à la surface"),"g1":("Star Splash on GitHub","Mettre une étoile sur GitHub"),
"alt2":("Splash sleeps at the bottom of the sea, eyes closed","Splash dort au fond de l’eau, les yeux fermés"),"foot":("© 2026 Splash, your hydration companion on Mac","© 2026 Splash, votre compagnon d’hydratation sur Mac"),"nouv":("Changelog","Nouveautés"),"legal":("Legal notice","Mentions légales"),
"titre":("Splash for Mac","Splash pour Mac"),"desc":("Splash is a little unicorn whale that lives on your Mac’s desktop and reminds you to drink water.","Splash est une petite baleine-licorne qui vit sur le bureau de votre Mac et vous rappelle de boire de l’eau."),
"m0":("A little water break?","Une petite pause fraîcheur ?"),"m1":("How about a glass of water?","Et si vous buviez un verre d’eau ?"),"m2":("Time for a glass of water","C’est l’heure d’un verre d’eau"),
"mt":("Got it, I will be back in 15 min","C’est noté, je reviens dans 15 min"),"mm":("Thanks, that feels good! {n} of 6 glasses","Merci, ça fait du bien ! {v} sur 6"),"mf":("Well done, all 6 glasses are in!","Bravo, vos 6 verres sont bus !"),
"b1":("Add a glass","Ajouter un verre"),"b2":("Remind me in 15 min","Rappeler dans 15 min"),"b3":("Skip ahead 15 min","Avancer de 15 min"),"b4":("Start the day again","Recommencer la journée"),"b5":("Go to the next reminder","Passer au rappel suivant"),"b6":("Undo the last glass","Annuler le dernier verre")}
import json,re
def nbsp(t):
    t=t.replace("macOS 14","macOS\u00a014");t=re.sub(r" ([!?:;»])","\u00a0\\1",t).replace("« ","«\u00a0")
    return re.sub(r"(\d) (h|cl|verres?|minutes|min|PM)\b","\\1\u00a0\\2",t)
T={k:(nbsp(a),nbsp(b)) for k,(a,b) in T.items()}
def t(k): return f' data-t="{k}">{T[k][0]}'
def lab(k): return f' data-t-label="{k}" aria-label="{T[k][0]}"'
def alt(k): return f' data-t-alt="{k}" alt="{T[k][0]}"'
# Version de sortie : SPLASH_SORTIE="1.0.0 | 14" (version | poids du fichier en Mo). Sans cette variable, la page reste « en préparation ».
import os
SORTIE=(os.environ.get("SPLASH_SORTIE") or (open("/mnt/project-files/site/sortie.txt").read() if os.path.exists("/mnt/project-files/site/sortie.txt") else None))
if SORTIE:
    ver,mo=[x.strip() for x in SORTIE.split("|")];FICHIER=f"/telecharger/Splash-{ver}.dmg"
    T.update({
    "c0":("Download for Mac","Télécharger pour Mac"),
    "note":(f"Free. Version {ver}, macOS 14 or later, DMG file, {mo}\u00a0MB",f"Gratuit. Version {ver}, macOS 14 et versions suivantes, fichier DMG, {mo.replace(".",",")}\u00a0Mo"),
    "wx":("The Splash window, with example figures","La fenêtre de Splash, avec des chiffres d’exemple"),
    "q0":("How do I install Splash?","Comment installer Splash ?"),
    "q0r":("Open the downloaded file, then drag Splash into the Applications folder. Splash needs macOS 14 or later.","Ouvrez le fichier téléchargé, puis faites glisser Splash dans le dossier Applications. Il faut macOS 14 ou une version suivante."),
    "q3r":("It stays on your Mac. There is no account to create. If you agree, Splash reads the latest version number on this site once a week.","Elles restent sur votre Mac. Il n’y a pas de compte à créer. Avec votre accord, Splash lit une fois par semaine le numéro de la dernière version sur ce site."),
    "q6":("Will I keep my history after an update?","Vais-je garder mon historique après une mise à jour ?"),"q6r":("Yes. Your glasses, breaks, badges and settings stay on your Mac when you replace Splash with a newer version.","Oui. Vos verres, vos pauses, vos badges et vos réglages restent sur votre Mac quand vous remplacez Splash par une version plus récente."),
    })
P=["soif","alerte","boire","saut"];V=[0,5,6,4,None,None,None]  # dimanche en premier ; en français le CSS le place à la fin, à venir
DEPOT="https://github.com/Sarah-Lafeuil-LaPoste-BGPN/rainbowsplash"
H=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{T["titre"][0]}</title>
<meta name="claude:search" content="Landing page for Splash, a Mac app: a little unicorn whale that reminds you to drink water. You scroll from the surface to the bottom of the sea with a parallax effect, and try a reminder in a demo. In English and French, with a language button. Site vitrine, page de présentation.">
<meta name="description" content="{T["desc"][0]}">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700&family=Nunito:wght@500;700;800&display=swap">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#contenu"{t("skip")}</a>
<header><div class="in"><a class="logo" href="#haut"{lab("haut")}><img src="logo.webp" width="160" height="160" alt=""><span>Splash</span></a>
<nav{lab("nav")}><a href="#rappel"{t("n1")}</a><a href="#essai"{t("n2")}</a><a href="#discretion"{t("n3")}</a><a href="#suivi"{t("n4")}</a><a href="#questions"{t("n5")}</a></nav>
<div class="langs" id="langs"><button type="button" class="pill" id="lang-button" aria-expanded="false" aria-controls="lang-list"><svg width="16" height="16" viewBox="0 0 20 20" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><circle cx="10" cy="10" r="8"/><path d="M2 10h16M10 2c5 5 5 11 0 16M10 2c-5 5-5 11 0 16"/></svg><span id="lang-code">EN</span><span class="sr">, <span{t("lang")}</span> <span id="lang-name">English</span></span><svg class="chevron" width="10" height="10" viewBox="0 0 12 12" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M2 4l4 4 4-4"/></svg></button>
<ul id="lang-list" hidden><li><button type="button" lang="en" data-code="EN">English</button></li><li><button type="button" lang="fr" data-code="FR">Français</button></li></ul></div>
<button id="calme" class="sec" type="button"><svg class="ipause" width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path fill="currentColor" d="M2 1h3.500v12H2zM8.500 1H12v12H8.500z"/></svg><svg class="iplay" width="14" height="14" viewBox="0 0 14 14" aria-hidden="true"><path fill="currentColor" d="M2.500 1 13 7 2.500 13z"/></svg><span id="calme-mot">{T["pause"][0]}</span></button></div></header>
<main id="contenu">
<section class="hero" id="haut">
<div class="soleil" aria-hidden="true"><i></i></div>
<div class="cl" data-p=".3" style="top:17%;width:min(330px,46vw);opacity:.64;--d:240s;--r:-52s" aria-hidden="true"><img src="img/nuage_1.webp" alt=""></div>
<div class="cl" data-p=".5" style="top:11%;width:min(230px,34vw);opacity:.55;--d:390s;--r:-320s" aria-hidden="true"><img src="img/nuage_2.webp" alt=""></div>
<div class="cl" data-p=".4" style="top:45%;width:min(270px,40vw);opacity:.6;--d:310s;--r:-227s" aria-hidden="true"><img src="img/nuage_3.webp" alt=""></div>
<div class="cl" data-p=".62" style="top:2%;width:min(130px,22vw);opacity:.42;--d:680s;--r:-231s" aria-hidden="true"><img src="img/nuage_2.webp" alt=""></div>
<div class="cl" data-p=".45" style="top:49%;width:min(165px,26vw);opacity:.48;--d:540s;--r:-97s" aria-hidden="true"><img src="img/nuage_1.webp" alt=""></div>
<div class="in"><h1{t("h1")}</h1><p{t("lede")}</p>
<div class="acts">{f'<a class="btn pri pomme" href="{FICHIER}" download><svg width="20" height="20" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M12.152 6.896c-.948 0-2.415-1.078-3.960-1.040-2.040.027-3.910 1.183-4.961 3.014-2.117 3.675-.546 9.103 1.519 12.090 1.013 1.454 2.208 3.090 3.792 3.039 1.520-.065 2.090-.987 3.935-.987 1.831 0 2.350.987 3.960.948 1.637-.026 2.676-1.480 3.676-2.948 1.156-1.688 1.636-3.325 1.662-3.415-.039-.013-3.182-1.221-3.220-4.857-.026-3.040 2.480-4.494 2.597-4.559-1.429-2.090-3.623-2.324-4.390-2.376-2-.156-3.675 1.090-4.610 1.090zM15.530 3.830c.843-1.012 1.400-2.427 1.245-3.830-1.207.052-2.662.805-3.532 1.818-.780.896-1.454 2.338-1.273 3.714 1.338.104 2.715-.688 3.559-1.701"/></svg><span{t("c0")}</span></a><a class="btn sec etoile" href="{DEPOT}"><svg width="21" height="21" viewBox="0 0 20 20" aria-hidden="true"><path fill="#FFD25E" stroke="#0E2F5A" stroke-width="1.700" stroke-linejoin="round" d="M10 1.800l2.500 5.200 5.700.8-4.100 4 1 5.700-5.100-2.700-5.100 2.700 1-5.700-4.100-4 5.700-.8z"/></svg><span{t("g1")}</span></a>' if SORTIE else f'<a class="btn pri" href="#essai"{t("c1")}</a><a class="btn sec" href="#rappel"{t("c2")}</a>'}</div><p class="note"{t("note")}</p></div>
{wave("#A5DDF8",46,240,"w1",".34")}
{wave("#7FCDF4",40,180,"w2",".2")}
<div class="star" id="nage" data-p=".3"><div><div class="embruns" id="embruns" aria-hidden="true"></div><div class="nageur" id="corps"><img src="img/face.webp" width="760" height="760"{alt("alt1")}><img class="bond" src="img/saut.webp" width="760" height="760" alt=""></div></div></div>
{wave("#5DBFF0",34,130,"w3","0")}
</section>
<section class="story" id="rappel">{bulles(18,["-.12","-.25",".15"],False,17)}
<div class="in"><div class="tete"><h2{t("sh")}</h2><p{t("sp")}</p></div>
<div class="duo"><div class="stage" aria-hidden="true"><img class="ef" data-s="3" src="img/eclaboussure_5_arriere.webp" alt="">{"".join(f'<img data-s="{i}" src="img/{p}.webp" alt="">' for i,p in enumerate(P))}<img class="ef" data-s="3" src="img/eclaboussure_5_avant.webp" alt=""><img class="pt" data-s="1" src="img/exclamation.webp" alt=""><img class="co" data-s="3" src="img/coeur_l.webp" alt=""></div>
<div class="steps">{"".join(f'<div class="step" data-i="{i}"><img src="img/{p}.webp" alt="" loading="lazy" width="760" height="760"><div class="bub"><h3{t(f"s{i}h")}</h3><p{t(f"s{i}p")}</p></div></div>' for i,p in enumerate(P))}</div></div></div></section>
<section class="demo" id="essai">{bulles(8,["-.15",".12"])}
<div class="in"><div class="txt"><h2{t("dh")}</h2><p{t("dp")}</p><button id="son" class="btn sec" type="button"><svg width="20" height="18" viewBox="0 0 20 18" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path fill="currentColor" d="M2 6.500h3L9.500 3v12L5 11.500H2z"/><path class="ondes" d="M13 6.200a4 4 0 0 1 0 5.600M15.600 3.600a7.600 7.600 0 0 1 0 10.800"/><path class="muet" d="M13.500 6.500l5 5M18.500 6.500l-5 5"/></svg><span id="son-mot">{T["son1"][0]}</span></button></div>
<div class="mac"><div class="bar"><span><svg viewBox="0 0 16 20" aria-hidden="true"><path d="M8 0C5 5 1 9 1 13a7 7 0 0 0 14 0C15 9 11 5 8 0z" fill="#1B6FB3"/></svg><span id="compte">2/6</span></span><span aria-hidden="true" id="heure">11:40</span></div>
<div class="doc" aria-hidden="true"><i style="width:60%"></i><i></i><i style="width:92%"></i><i style="width:97%"></i><i style="width:48%"></i><i style="width:88%"></i><i style="width:70%"></i></div>
<div class="say"><p id="mot" role="status">{T["m2"][0]}</p><div id="rep"></div></div>
<div class="pet"><img class="fx" id="fx" src="img/splash_xs.webp" alt="" hidden><img id="pose" src="img/alerte.webp" alt=""><img class="fx fxa" id="fxa" src="img/eclaboussure_5_avant.webp" alt="" hidden><img class="ic" id="ic" src="img/exclamation.webp" alt="" style="width:24px"></div></div>
<p><small{t("ex")}</small></p></div></section>
<section class="calmos" id="discretion">{bulles(9,["-.2",".18"])}
<div class="in"><h2{t("rh")}</h2><ul class="regles">{"".join(f'<li><img src="img/o_regle{i}.webp" alt="" loading="lazy" width="112" height="112"><div><h3{t(f"r{i}h")}</h3><p{t(f"r{i}p")}</p></div></li>' for i in range(6))}</ul></div></section>
<section class="suivi" id="suivi">{bulles(9,["-.22",".14"])}
<div class="in"><div class="txt"><h2{t("uh")}</h2><p{t("u1")}</p><p{t("u2")}</p><p{t("u3")}</p><p{t("u4")}</p></div>
<figure class="fig"><div class="win"><div class="cote" aria-hidden="true"><div class="feux"><i></i><i></i><i></i></div>{"".join(f'<div class="nav"><img src="img/{o}.webp" alt=""><span{t(k)}</span></div>' for o,k in (("o_soleil","wh"),("o_couronne","n_b"),("o_reveil","n_r"),("o_question","n_a")))}<div class="eau"><img src="img/neutre.webp" alt="" loading="lazy"><div class="onde"><svg viewBox="0 0 200 20" preserveAspectRatio="none"><path fill="#1B6FB3" d="M0 9q25-12 50 0t50 0 50 0 50 0v11H0z"/></svg><b></b></div></div></div>
<div class="corps"><div class="tete"><div><h3{t("w0")}</h3><p{t("wd")}</p></div><img src="img/o_arc.webp" alt="" loading="lazy"></div>
<div class="card obj"><div class="ann"><svg viewBox="0 0 100 100" aria-hidden="true"><circle cx="50" cy="50" r="43" fill="none" stroke="#DCEBF7" stroke-width="10"/><circle cx="50" cy="50" r="43" fill="none" stroke="#1B6FB3" stroke-width="10" stroke-linecap="round" stroke-dasharray="180 271" transform="rotate(-90 50 50)"/></svg><img src="img/o_gourde.webp" alt="" loading="lazy"></div><div><b class="nb">4/6</b><p{t("w2")}</p></div></div>
<div class="card"><h4{t("wm")}</h4><div class="sem" role="img"{lab("wb")}>{"".join(f'<div><i class="{"pl" if v else "vi" if v==0 else "av"}">{"" if v is None else f'<img src="img/o_{"plein" if v else "vide"}.webp" alt="">'}</i><span{t(f"j{i}")}</span><b>{v or "&nbsp;"}</b></div>' for i,v in enumerate(V))}</div></div>
<div class="card large"><h4{t("wg")}</h4><ul class="ver">{"".join(f'<li><i class="pl"><img src="img/o_plein.webp" alt=""></i><span{t(f"g{i}")}</span></li>' for i in range(4))}<li><i class="vi"><img src="img/o_vide.webp" alt=""></i><span{t("g4")}</span></li><li><i class="vi"><img src="img/o_vide.webp" alt=""></i><span{t("g4")}</span></li></ul></div><div class="large gestes" aria-hidden="true"><span{t("b_a")}</span><span{t("b_u")}</span></div><div class="card large pau"><img src="img/o_tasse.webp" alt="" loading="lazy"><div><h4{t("b_p")}</h4><p{t("b_d")}</p></div></div></div></div><figcaption{t("wx")}</figcaption></figure></div></section>
<section class="faq" id="questions"><div class="in"><h2{t("qh")}</h2><div>{"".join(f'<details{" open" if i==0 else ""}><summary{t(f"q{i}")}</summary><p{t(f"q{i}r")}</p></details>' for i in ([0,1,2,3,6,4,5] if SORTIE else range(6)))}</div></div></section>
<section class="fond">{bulles(14,["-.1",".08"],False,42)}
<div class="in"><h2{t("fh")}</h2><p{t("fp")}</p><a class="btn sec" href="#haut"{t("fb")}</a></div>
<div class="sol s1" data-p="-.12" aria-hidden="true"><svg viewBox="0 0 1440 300" preserveAspectRatio="none"><path fill="#174A80" d="M0 170Q200 40 420 130T860 110T1440 60V300H0Z"/></svg></div>
<div class="sol s2" data-p="-.06" aria-hidden="true"><svg viewBox="0 0 1440 190" preserveAspectRatio="none"><path fill="#1F619C" d="M0 70Q300 0 640 80T1440 50V190H0Z"/></svg></div>
<div class="dodo" data-p="-.04"><div><img src="img/neutre.webp" width="760" height="760" loading="lazy"{alt("alt2")}></div><span class="z" aria-hidden="true"><img src="img/z_1.webp" alt="" loading="lazy" style="left:0.0%;top:0.0%;width:39.5%"><img src="img/z_2.webp" alt="" loading="lazy" style="left:41.3%;top:42.2%;width:30.2%"><img src="img/z_3.webp" alt="" loading="lazy" style="left:74.2%;top:21.5%;width:25.8%"></span></div>
<div class="sol s3" aria-hidden="true"><svg viewBox="0 0 1440 110" preserveAspectRatio="none"><path fill="#EBD7A6" d="M0 50Q360 0 760 46T1440 30V110H0Z"/><path fill="none" stroke="#FFF3D2" stroke-width="5" d="M0 52Q360 2 760 48T1440 32"/><path fill="none" stroke="#D3BA82" stroke-width="3" stroke-linecap="round" d="M250 58Q400 38 560 56M330 78Q470 62 640 80M900 82Q1040 92 1190 76"/></svg></div>
<img class="mer" src="img/etoile_l.webp" alt="" style="left:11%;bottom:34px;width:96px;rotate:-14deg"><img class="mer" src="img/etoile_s.webp" alt="" style="right:13%;bottom:42px;width:62px;rotate:18deg"></section>
</main>
<footer><div class="in"><span{t("foot")}</span><nav{lab("pied")}><a href="#essai"{t("c1")}</a><a href="#discretion"{t("n3")}</a><a href="#suivi"{t("n4")}</a><a href="#questions"{t("n5")}</a><a href="{DEPOT}">GitHub</a><a href="https://rainbowsplash.app/changelog"{t("nouv")}</a><a href="https://rainbowsplash.app/legal"{t("legal")}</a></nav></div></footer>
<div id="bulle" aria-hidden="true"><i><img src="img/face.webp" width="760" height="760" alt=""></i></div>
'''
JS='''<script>{
const TEXTS=__T__;let langue='en';const mots=k=>TEXTS[langue][k];
const $=i=>document.getElementById(i),R=document.documentElement,mq=matchMedia('(prefers-reduced-motion: reduce)');
let calm=mq.matches;try{const s=localStorage.getItem('splash-calme');if(s)calm=s==='1'}catch(e){}
const couches=[...document.querySelectorAll('[data-p]')].map(e=>({e,p:+e.dataset.p,s:e.closest('section')}));
let prevu=false;
const place=()=>{prevu=false;const h=innerHeight,m=new Map();
for(const c of couches){let r=m.get(c.s);if(!r)m.set(c.s,r=c.s.getBoundingClientRect());c.v=r.bottom>-200&&r.top<h+200;c.y=c.s.className==='hero'?Math.max(0,-r.top+64)*c.p:c.s.className==='fond'?-Math.max(0,r.bottom-h)*c.p:(h/2-(r.top+r.height/2))*c.p}
for(const c of couches)if(c.v||calm)c.e.style.transform=calm?'':`translate3d(0,${c.y.toFixed(1)}px,0)`};
const demande=()=>{if(!prevu&&!calm){prevu=true;requestAnimationFrame(place)}};
const regle=()=>{R.classList.toggle('calm',calm);$('calme-mot').textContent=mots(calm?'play':'pause');place();nageur();if(calm)repose()};
$('calme').addEventListener('click',()=>{calm=!calm;try{localStorage.setItem('splash-calme',calm?'1':'0')}catch(e){}regle()});
addEventListener('scroll',demande,{passive:true});addEventListener('resize',demande);
/* Splash nage dans les vagues : il plonge, ressort la tête ailleurs, bondit, replonge */
const nage=$('nage'),notule=document.querySelector('.hero .note'),corps=$('corps'),embruns=$('embruns');let tour=0,enVue=true;
const nageur=()=>{const moi=++tour;corps.getAnimations().forEach(a=>a.cancel());embruns.replaceChildren();nage.classList.remove('saute-la');nage.style.setProperty('--x','50%');nage.style.setProperty('--k','1');
if(calm||!enVue)return;const Y=y=>`translateY(${y}%)`,fin=()=>{if(moi!==tour)throw 0},petit=innerWidth<700;let y=18;
const attend=ms=>corps.animate([{transform:Y(y)},{transform:Y(y)}],{duration:ms,fill:'forwards'}).finished.then(fin);
const va=(v,ms,e)=>{const a=corps.animate([{transform:Y(y)},{transform:Y(v)}],{duration:ms,easing:e,fill:'forwards'});y=v;return a.finished.then(fin)};
const flotte=n=>corps.animate([{transform:Y(y)},{transform:Y(y-3)+' rotate(-1.5deg)',offset:.3},{transform:Y(y+3)+' rotate(1.5deg)',offset:.75},{transform:Y(y)}],{duration:3400,iterations:n,easing:'ease-in-out',fill:'forwards'}).finished.then(fin);
/* chaque goutte part de la surface, retombe derrière la vague, pointe à l'opposé de sa course */
const gicle=(force,nb)=>{const N=nage.offsetWidth,g=3.6*N;for(let i=0;i<nb;i++){const c=(i+.5)/nb*2-1+(Math.random()-.5)*.25,v=force*N*(2.4-.5*c*c)*(.78+Math.random()*.25),vx=c*force*N*1.45,d=2*v/g*1.12,t=N*(.016+Math.random()**2*.05)*(force<.8?.8:1),pas=[];
for(let q=0;q<=10;q++){const u=d*q/10,vy=-v+g*u;pas.push({transform:`translate(${(c*N*.2+vx*u).toFixed(1)}px,${(N*.03-v*u+g*u*u/2).toFixed(1)}px) rotate(${(Math.atan2(vy,vx)*57.3-90).toFixed(1)}deg)`,opacity:1})}
embruns.insertAdjacentHTML('beforeend',`<svg width="${(t*2).toFixed(1)}" height="${(t*3).toFixed(1)}" viewBox="-10 -18 20 30" style="margin:${(-t*1.8).toFixed(1)}px 0 0 ${(-t).toFixed(1)}px;transform-origin:50% 60%"><path fill="${['#5DBFF0','#7FCDF4','#A5DDF8','#5DBFF0'][i%4]}" d="M0-18C2-9 10-4 10 3A10 9.500 0 0 1-10 3C-10-4-2-9 0-18Z"/></svg>`);
const e=embruns.lastChild;e.animate(pas,{duration:d*1000,delay:Math.random()*90,easing:'linear'}).finished.then(()=>e.remove()).catch(()=>{})}};
const place2=(x,k)=>{nage.style.setProperty('--x',x+'%');nage.style.setProperty('--k',k)};
const plonge=async()=>{await va(y-6,320,'ease-out');setTimeout(()=>moi===tour&&gicle(.68,14),260);await va(104,620,'cubic-bezier(.5,0,.8,.5)')};
const guette=async(x,k)=>{await attend(1450);place2(x,k);await attend(120);await va(30,750,'cubic-bezier(.2,.9,.3,1.2)');await flotte(.6);y=30;await va(104,560,'ease-in')};
const bondit=async(x,k)=>{await attend(1450);place2(x,k);await attend(120);nage.classList.add('saute-la');setTimeout(()=>moi===tour&&gicle(.98,30),140);
const N=nage.offsetWidth,place3=nage.offsetTop+nage.offsetHeight-notule.offsetTop-notule.offsetHeight-16,haut=Math.max(-.2,Math.min(.24,place3/(N*k)-.92))*100; // jamais sur le texte

await corps.animate([{transform:'translate(-10%,104%) rotate(-10deg)',easing:'cubic-bezier(.15,.7,.4,1)'},{transform:`translate(0,${-haut}%) rotate(0deg)`,offset:.42,easing:'cubic-bezier(.6,0,.85,.5)'},{transform:'translate(12%,104%) rotate(26deg)'}],{duration:1900,fill:'forwards'}).finished.then(fin);
nage.classList.remove('saute-la');gicle(.78,18);y=104};
(async()=>{await flotte(1);for(;;){await plonge();await guette(petit?25:21,petit?.62:.7);await bondit(petit?66:74,petit?.72:.82);await guette(petit?72:36,petit?.55:.6);place2(50,1);await attend(900);gicle(.72,14);await va(18,900,'cubic-bezier(.2,.9,.3,1.15)');await flotte(2)}})().catch(()=>{})};
new IntersectionObserver(l=>{const v=l[0].isIntersecting;if(v!==enVue||!tour){enVue=v;nageur()}}).observe($('haut'));
const scene=[...document.querySelectorAll('.stage img')],montre=i=>scene.forEach(e=>e.classList.toggle('on',e.dataset.s===i));montre('0');
const vue=new IntersectionObserver(l=>l.forEach(x=>x.isIntersecting&&montre(x.target.dataset.i)),{rootMargin:'-45% 0px -45% 0px'});
document.querySelectorAll('.step').forEach(e=>vue.observe(e));
// Sons de la démonstration : coupés au départ, chargés seulement après « Activer le son », joués seulement après un clic. Tous durent moins de 3 s.
let sonne=false,audio=null,suite=0,voix=[];const pistes={};try{sonne=localStorage.getItem('splash-son')==='1'}catch(e){}
const silence=()=>{suite++;for(const v of voix){v.g.gain.setTargetAtTime(0,audio.currentTime,.03);v.s.stop(audio.currentTime+.2)}voix=[]};
const piste=k=>pistes[k]??=fetch(`son/${k}.mp3`).then(r=>{if(!r.ok)throw 0;return r.arrayBuffer()}).then(b=>audio.decodeAudioData(b)).catch(()=>{delete pistes[k]});
const joue=(...l)=>{if(!sonne)return;audio??=new (window.AudioContext||window.webkitAudioContext)();silence();const moi=suite;audio.resume();
Promise.all(l.map(([k])=>piste(k))).then(b=>{if(moi!==suite)return;const t=audio.currentTime+.02;b.forEach((x,i)=>{if(!x)return;const s=audio.createBufferSource(),g=audio.createGain();s.buffer=x;s.connect(g).connect(audio.destination);s.start(t+l[i][1]);voix.push({s,g})})})};
const regleSon=()=>{R.classList.toggle('sonne',sonne);$('son-mot').textContent=mots(sonne?'son0':'son1')};
$('son').addEventListener('click',()=>{sonne=!sonne;try{localStorage.setItem('splash-son',sonne?'1':'0')}catch(e){}regleSon();if(sonne)joue(['rappel',0]);else if(audio)silence()});
let n=2,attente=0;const jet=[2,2,2,3,4,5],larg=['112%','112%','122%','134%','146%','160%'],bas=['-22px','-22px','-24px','-42px','-48px','-26px'],haut=['-6%','-6%','-7%','-10%','-12%','-15%'],heures=[[9,30],[10,10],[11,40],[13,10],[14,40],[16,10],[17,40]];let etat=()=>{};
const pose=(p,ic)=>{$('fxa').hidden=true;$('pose').classList.remove('jaillit');$('pose').src=`img/${p}.webp`;$('ic').hidden=!ic;if(ic){$('ic').src=`img/${ic}.webp`;$('ic').style.width=ic==='exclamation'?'24px':'64px'}};
const dit=t=>{$('mot').textContent=t};
const boutons=(l,foc)=>{const z=$('rep');z.replaceChildren(...l.map(([t,c,f])=>{const b=document.createElement('button');b.type='button';b.className=c;b.textContent=t;b.addEventListener('click',f);return b}));if(foc)z.firstChild.focus({preventScroll:true})};
const maj=()=>{$('compte').textContent=n+'/6';$('heure').textContent=new Date(2026,0,1,...heures[n]).toLocaleTimeString(langue==='fr'?'fr-FR':'en-US',{hour:'numeric',minute:'2-digit'})};
const rappel=foc=>{etat=()=>rappel(false);$('fx').hidden=true;maj();pose('alerte','exclamation');dit(mots('m'+(n%3)));if(foc)joue(['rappel',0]);boutons([[mots('b1'),'pri',ajoute],[mots('b2'),'sec',tard]],foc)};
const tard=(e,foc=true)=>{etat=()=>tard(null,false);pose('neutre','reveil');dit(mots('mt'));if(foc)joue(['clic',0]);boutons([[mots('b3'),'sec',()=>rappel(true)]],foc)};
const annule=()=>{clearTimeout(attente);n--;rappel(true)};
const fete=()=>{const f=$('fx'),a=$('fxa'),k=n-1;pose('saut',n===6?'etoile_l':'coeur_l');
for(const [x,q] of [[f,'arriere'],[a,'avant']]){x.src=`img/eclaboussure_${jet[k]}_${q}.webp`;x.style.width=larg[k];x.style.bottom=bas[k];x.hidden=false;x.classList.remove('on');void x.offsetWidth;x.classList.add('on')}
const z=$('pose');z.style.setProperty('--h',haut[k]);z.classList.remove('saute');z.classList.add('jaillit');void z.offsetWidth;z.classList.add('saute')};
const ajoute=()=>{n++;maj();$('fx').hidden=true;pose('boire');reponse(true);joue(['boire',0],[n===6?'objectif':'fete-'+['xs','s','m','m','l'][n-1],1.25]);clearTimeout(attente);attente=setTimeout(fete,calm?0:sonne?1250:900)};
const reponse=foc=>{etat=()=>{maj();reponse(false)};const fin=n===6;
dit(fin?mots('mf'):mots('mm').replace('{n}',n).replace('{v}',n+(n>1?'\\u00a0verres':'\\u00a0verre')));
boutons([fin?[mots('b4'),'pri',()=>{clearTimeout(attente);n=0;rappel(true)}]:[mots('b5'),'pri',()=>{clearTimeout(attente);rappel(true)}],[mots('b6'),'sec',annule]],foc)};
// Boutons élastiques et curseur bulle. Rien ne tourne quand les animations sont arrêtées ou que tout est au repos.
const bul=$('bulle'),peau=bul.firstElementChild,tete=peau.firstElementChild,souris={x:0,y:0,la:false,t:0},etats=new Map();
const res=(k,f)=>({k,f,x:0,v:0,c:0}),bx=res(.16,.68),by=res(.16,.68),bt=res(.2,.7);bt.x=bt.c=.75;
const pas=r=>{r.v=(r.v+(r.c-r.x)*r.k)*r.f;r.x+=r.v;return Math.abs(r.v)+Math.abs(r.c-r.x)>.004||(r.x=r.c,r.v=0,false)};
const elastique=b=>{let e=etats.get(b);if(!e)etats.set(b,e={x:res(.14,.76),y:res(.14,.76),s:res(.2,.8)});return e};
const boing=(b,f)=>{if(calm||!b)return;elastique(b).s.v+=f;tourne()};
let colle=null,appui=null,boucle=0,avant=0,eteint=0;
const cible=()=>{ // le bouton le plus proche, attiré un peu avant le contact et retenu un peu après
let m=null,d=1e9;for(const b of document.querySelectorAll('.btn,#rep button,#calme,#lang-button')){const r=b.getBoundingClientRect();if(!r.width)continue;const e=etats.get(b),ox=e?e.x.x:0,oy=e?e.y.x:0,
q=Math.hypot(Math.max(r.left-ox-souris.x,0,souris.x-r.right+ox),Math.max(r.top-oy-souris.y,0,souris.y-r.bottom+oy));if(q<(b===colle?22:10)&&q<d){d=q;m=b}}return m};
const image=t=>{const n=Math.min(3,Math.max(1,Math.round((t-avant)/16.7)));avant=t;let bouge=false;
if(colle&&!colle.isConnected)colle=null;
const c=souris.la?cible():null;if(c!==colle){if(colle)elastique(colle).s.v-=.05;if(c)elastique(c).s.v+=.065;colle=c}
for(const [b,e] of etats){if(!b.isConnected){etats.delete(b);continue}
const petit=b.offsetHeight<40;e.x.c=e.y.c=0;e.s.c=b===appui?.07:0;
if(b===colle){const r=b.getBoundingClientRect(),l=petit?4:8,h=petit?3:5;e.x.c=Math.max(-l,Math.min(l,(souris.x-(r.left+r.width/2-e.x.x))/r.width*2*l));e.y.c=Math.max(-h,Math.min(h,(souris.y-(r.top+r.height/2-e.y.x))/r.height*2*h))}
let v=false;for(let i=0;i<n;i++)v=[pas(e.x),pas(e.y),pas(e.s)].some(Boolean);
b.style.translate=`${e.x.x.toFixed(2)}px ${e.y.x.toFixed(2)}px`;b.style.scale=`${(1+e.s.x).toFixed(4)} ${(1-e.s.x*1.3).toFixed(4)}`;
if(!v&&b!==colle&&b!==appui){b.style.translate=b.style.scale='';etats.delete(b)}else if(v)bouge=true}
const grand=colle&&colle.offsetHeight>=40;bul.classList.toggle('colle',!!grand);
if(grand){const r=colle.getBoundingClientRect();bx.c=r.right+4;by.c=r.top+3;bt.c=colle.offsetHeight<46?.8:1;tete.style.rotate=Math.max(-24,Math.min(24,(souris.x-r.left-r.width/2)/r.width*40)).toFixed(1)+'deg'}
else{bx.c=souris.x;by.c=souris.y;bt.c=colle?0:.75}
for(let i=0;i<n;i++)if([pas(bx),pas(by),pas(bt)].some(Boolean))bouge=true;
const vit=Math.min(.35,Math.hypot(bx.v,by.v)/60),a=Math.atan2(by.v,bx.v);
bul.style.transform=`translate(${bx.x.toFixed(1)}px,${by.x.toFixed(1)}px)`;peau.style.transform=grand?`scale(${bt.x.toFixed(3)})`:`rotate(${a}rad) scale(${(bt.x*(1+vit)).toFixed(3)},${(bt.x*(1-vit)).toFixed(3)}) rotate(${-a}rad)`;
boucle=bouge?requestAnimationFrame(image):0};
const tourne=()=>{if(!boucle&&!calm){avant=performance.now();boucle=requestAnimationFrame(image)}};
const repose=()=>{cancelAnimationFrame(boucle);boucle=0;colle=appui=null;souris.la=false;for(const b of etats.keys())b.style.translate=b.style.scale='';etats.clear();bul.classList.remove('vue','colle');all('.goutte').forEach(g=>g.remove())};
const cache=()=>{souris.la=false;bul.classList.remove('vue');tourne()};
const eclabousse=(x,y)=>{for(let i=0;i<8;i++){const g=document.createElement('span'),t=7+i%3*4,a=Math.PI*(1.08+i*.12),d=38+i%3*16;g.className='goutte';g.style.width=g.style.height=t+'px';document.body.append(g);
const X=x+Math.cos(a)*d,Y=y+Math.sin(a)*d;g.animate([{transform:`translate(${x}px,${y}px) scale(.4)`},{transform:`translate(${X}px,${Y}px) rotate(120deg)`,opacity:1,offset:.45,easing:'ease-in'},{transform:`translate(${x+(X-x)*1.35}px,${Y+64}px) rotate(200deg) scale(.6)`,opacity:0}],{duration:620,easing:'ease-out'}).finished.then(()=>g.remove(),()=>g.remove())}};
addEventListener('pointermove',e=>{if(calm||e.pointerType!=='mouse')return;if(!souris.la&&!bul.classList.contains('vue')){bx.x=e.clientX;by.x=e.clientY;bx.v=by.v=0}
souris.x=e.clientX;souris.y=e.clientY;souris.la=true;bul.classList.add('vue');clearTimeout(eteint);eteint=setTimeout(()=>{if(!colle)bul.classList.remove('vue')},1400);tourne()},{passive:true});
document.documentElement.addEventListener('pointerleave',cache);addEventListener('blur',cache);
addEventListener('scroll',()=>{if(souris.la)tourne()},{passive:true});
const bouton=e=>e.target.closest&&e.target.closest('.btn,button');
addEventListener('pointerdown',e=>{appui=calm?null:bouton(e);if(appui){elastique(appui);tourne()}});
for(const n of ['pointerup','pointercancel'])addEventListener(n,()=>{if(appui){const b=appui;appui=null;boing(b,.12)}});
addEventListener('click',e=>{const b=bouton(e);if(calm||!b)return;if(!e.detail)boing(b,.12);
if(b.matches('.btn,#rep button')){const r=b.getBoundingClientRect();if(e.detail)eclabousse(e.clientX,e.clientY);else eclabousse(r.left+r.width/2,r.top)}},true);
const all=q=>[...document.querySelectorAll(q)],garde=(k,v)=>{try{if(v===undefined)return localStorage.getItem(k);localStorage.setItem(k,v)}catch(e){return null}};
const parle=l=>{langue=l;R.lang=l;document.title=mots('titre');document.querySelector('meta[name=description]').content=mots('desc');
all('[data-t]').forEach(e=>e.textContent=mots(e.dataset.t));all('[data-t-label]').forEach(e=>e.setAttribute('aria-label',mots(e.dataset.tLabel)));all('[data-t-alt]').forEach(e=>e.alt=mots(e.dataset.tAlt));
all('#lang-list button').forEach(b=>{if(b.lang===l){b.setAttribute('aria-current','true');$('lang-code').textContent=b.dataset.code;$('lang-name').textContent=b.textContent;$('lang-name').lang=l}else b.removeAttribute('aria-current')});regle();regleSon();etat()};
const menu=$('langs'),bl=$('lang-button'),liste=$('lang-list'),choix=all('#lang-list button'),ouvre=o=>{bl.setAttribute('aria-expanded',o);liste.hidden=!o};
bl.addEventListener('click',()=>ouvre(liste.hidden));
choix.forEach(b=>b.addEventListener('click',()=>{garde('splash-langue',b.lang);parle(b.lang);ouvre(false);bl.focus()}));
menu.addEventListener('keydown',e=>{if(e.key==='Escape'&&!liste.hidden){ouvre(false);bl.focus()}
if(e.key!=='ArrowDown'&&e.key!=='ArrowUp')return;e.preventDefault();if(liste.hidden)ouvre(true);const i=choix.indexOf(document.activeElement),d=e.key==='ArrowDown'?1:-1;choix[i<0?(d>0?0:choix.length-1):(i+d+choix.length)%choix.length].focus()});
menu.addEventListener('focusout',e=>{if(e.relatedTarget&&!menu.contains(e.relatedTarget))ouvre(false)});
document.addEventListener('pointerdown',e=>{if(!menu.contains(e.target))ouvre(false)});
etat=()=>rappel(false);const voulue=garde('splash-langue')||navigator.language.slice(0,2);parle(TEXTS[voulue]?voulue:'en');
}</script>
</body>
</html>
'''
JS=JS.replace("__T__",json.dumps({"en":{k:v[0] for k,v in T.items()},"fr":{k:v[1] for k,v in T.items()}},ensure_ascii=False))
open("/mnt/project-files/site/index.html","w").write(H+JS)
print(len(H+JS), "—" in H+JS)
