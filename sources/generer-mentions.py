# Produit legal.html (mentions légales, anglais et français). À lancer après generer-page.py, avant pub.py.
import re,json,os
SORTIE=(os.environ.get("SPLASH_SORTIE") or (open("/mnt/project-files/site/sortie.txt").read() if os.path.exists("/mnt/project-files/site/sortie.txt") else None))
S="/mnt/project-files/site/"
h=open(S+"index.html").read()
langs=re.search(r'<div class="langs" id="langs">.*?</ul></div>',h,re.S)[0]
def css(debut,fin): return re.search(re.escape(debut)+r".*?(?="+re.escape(fin)+")",h,re.S)[0]
CSS=css("*{box-sizing","header nav{display:flex")+css(".sr{position","section{position")+css("footer{background","@keyframes flot")
CSS+='''body{background:#EAF6FE}main{padding:56px 0 80px}main .in{max-width:760px;display:grid;gap:36px}
main section{display:grid;gap:10px;overflow:visible}h1{font-size:clamp(34px,5vw,50px)}h2{font-size:26px}main a{color:#175E99;font-weight:700}main a:hover{text-decoration-thickness:3px}
footer{position:relative;margin-top:44px}footer::before{content:"";position:absolute;left:0;bottom:calc(100% - 1px);width:100%;height:44px;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 1440 44' preserveAspectRatio='none'%3E%3Cpath fill='%23EBD7A6' d='M0 26Q360 -12 760 24T1440 12V44H0Z'/%3E%3C/svg%3E") center/100% 100%}@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}}
'''
# clé : (anglais, français). [texte](adresse) devient un lien.
T={
"titre":("Legal notice, Splash for Mac","Mentions légales, Splash pour Mac"),"skip":("Skip to content","Aller au contenu"),"accueil":("Splash, home","Splash, accueil"),"lang":("Language:","Langue :"),"pied":("Footer","Pied de page"),
"h1":("Legal notice","Mentions légales"),"maj":("Updated January 1, 2027","Mise à jour : 1er janvier 2027"),
"a0":("Publisher","Éditeur"),
"a1":("Theleaf (Happy Fruit Studio) publishes this site on a personal, non-professional basis.","Theleaf (Happy Fruit Studio) publie ce site à titre personnel et non professionnel."),
"a2":("French law (article 1-1, II of law no. 2004-575 of June 21, 2004) lets the publisher keep their civil name private. The host has their contact details.","L’article 1-1, II de la loi n° 2004-575 du 21 juin 2004 permet de ne pas indiquer de nom civil. L’hébergeur connaît les coordonnées de l’éditeur."),
"b0":("Host","Hébergeur"),
"b1":("Vercel Inc., 440 N Barranca Avenue #4133, Covina, CA 91723, United States. Website: [vercel.com](https://vercel.com)","Vercel Inc., 440 N Barranca Avenue #4133, Covina, CA 91723, États-Unis. Site : [vercel.com](https://vercel.com)"),
"c0":("Copyright","Droits d’auteur"),
"c1":("© 2026 Splash. Mascot: Happy Fruit. All rights reserved for the mascot, the pictures and the text on this site. Please ask for permission before you reuse them.","© 2026 Splash. Mascotte : Happy Fruit. Tous droits réservés sur la mascotte, les images et les textes de ce site. Leur réutilisation demande une autorisation."),
"c2":("The Baloo 2 and Nunito fonts belong to their authors. They are used under the [SIL Open Font License](https://openfontlicense.org).","Les polices Baloo 2 et Nunito appartiennent à leurs autrices et auteurs. Elles sont utilisées sous [licence SIL Open Font](https://openfontlicense.org)."),
"c3":("Mac and macOS are trademarks of Apple Inc. Splash is not affiliated with Apple.","Mac et macOS sont des marques d’Apple Inc. Splash n’a aucun lien avec Apple."),
"d0":("Your data","Vos données"),
"d1":("This site sets no cookies and does not measure your visit. Your language and your choice to pause the animations are saved in your browser only.","Ce site ne dépose aucun cookie et ne mesure pas votre visite. La langue et l’arrêt des animations sont enregistrés dans votre navigateur uniquement."),
"d2":("To display the page, Vercel receives your IP address and technical details about your browser, in the United States. [Read the Vercel privacy notice](https://vercel.com/legal/privacy-notice)","Pour afficher la page, Vercel reçoit votre adresse IP et des informations techniques sur votre navigateur, aux États-Unis. [Lire la politique de confidentialité de Vercel (en anglais)](https://vercel.com/legal/privacy-notice)"),
"e0":("The Splash app","L’application Splash"),
"e1":("Your glasses, breaks, badges and settings are saved on your Mac only. You can erase them in the app settings.","Vos verres, vos pauses, vos badges et vos réglages sont enregistrés sur votre Mac uniquement. Vous pouvez les effacer dans les réglages de l’application."),
"e2":("If you agree, Splash reads the latest version number on this site once a week. Vercel then receives your IP address, as it does for a web page. You can turn this off in the settings.","Avec votre accord, Splash lit une fois par semaine le numéro de la dernière version sur ce site. Vercel reçoit alors votre adresse IP, comme pour une page web. Vous pouvez arrêter cette vérification dans les réglages."),
"retour":("Back to Splash","Retour à l’accueil"),"foot":("© 2026 Splash","© 2026 Splash")}
def nb(t): return re.sub(r" ([!?:;»])","\u00a0\\1",t).replace("n° ","n°\u00a0").replace("© ","©\u00a0")
def html(t): return re.sub(r"\[([^]]+)\]\(([^)]+)\)",r'<a href="\2">\1</a>',nb(t))
T={k:(html(a),html(b)) for k,(a,b) in T.items() if SORTIE or k[0]!="e" or len(k)>2}
def t(k): return f' data-t="{k}">{T[k][0]}'
corps="".join(f'<section><h2{t(l+"0")}</h2>'+"".join(f'<p{t(l+str(i))}</p>' for i in range(1,n+1))+"</section>\n" for l,n in(("a",2),("b",1),("c",3),("d",2))+((("e",2),) if SORTIE else ()))
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>{T["titre"][0]}</title>
<meta name="description" content="Publisher, host, copyright and data for the Splash website.">
<meta name="viewport" content="width=device-width,initial-scale=1">
<link rel="icon" href="favicon.png" type="image/png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Baloo+2:wght@700&family=Nunito:wght@500;700;800&display=swap">
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#contenu"{t("skip")}</a>
<header><div class="in"><a class="logo" href="/" data-t-label="accueil" aria-label="{T["accueil"][0]}"><img src="logo.webp" width="160" height="160" alt=""><span>Splash</span></a>
{langs}</div></header>
<main id="contenu"><div class="in"><div><h1{t("h1")}</h1><p{t("maj")}</p></div>
{corps}<p><a href="/"{t("retour")}</a></p></div></main>
<footer><div class="in"><span{t("foot")}</span></div></footer>
<script>{{
const TEXTS={json.dumps({"en":{k:v[0] for k,v in T.items()},"fr":{k:v[1] for k,v in T.items()}},ensure_ascii=False)};
const $=i=>document.getElementById(i),all=q=>[...document.querySelectorAll(q)];
const parle=l=>{{document.documentElement.lang=l;document.title=TEXTS[l].titre;
all('[data-t]').forEach(e=>e.innerHTML=TEXTS[l][e.dataset.t]);all('[data-t-label]').forEach(e=>e.setAttribute('aria-label',TEXTS[l][e.dataset.tLabel]));
all('#lang-list button').forEach(b=>{{if(b.lang===l){{b.setAttribute('aria-current','true');$('lang-code').textContent=b.dataset.code;$('lang-name').textContent=b.textContent;$('lang-name').lang=l}}else b.removeAttribute('aria-current')}})}};
const menu=$('langs'),bl=$('lang-button'),liste=$('lang-list'),choix=all('#lang-list button'),ouvre=o=>{{bl.setAttribute('aria-expanded',o);liste.hidden=!o}};
bl.addEventListener('click',()=>ouvre(liste.hidden));
choix.forEach(b=>b.addEventListener('click',()=>{{try{{localStorage.setItem('splash-langue',b.lang)}}catch(e){{}}parle(b.lang);ouvre(false);bl.focus()}}));
menu.addEventListener('keydown',e=>{{if(e.key==='Escape'&&!liste.hidden){{ouvre(false);bl.focus()}}
if(e.key!=='ArrowDown'&&e.key!=='ArrowUp')return;e.preventDefault();if(liste.hidden)ouvre(true);const i=choix.indexOf(document.activeElement),d=e.key==='ArrowDown'?1:-1;choix[i<0?(d>0?0:choix.length-1):(i+d+choix.length)%choix.length].focus()}});
menu.addEventListener('focusout',e=>{{if(e.relatedTarget&&!menu.contains(e.relatedTarget))ouvre(false)}});
document.addEventListener('pointerdown',e=>{{if(!menu.contains(e.target))ouvre(false)}});
let v=null;try{{v=localStorage.getItem('splash-langue')}}catch(e){{}}v=v||navigator.language.slice(0,2);parle(TEXTS[v]?v:'en');
}}</script>
</body>
</html>
'''
open(S+"legal.html","w").write(page);print(len(page),"\u2014" in page)
