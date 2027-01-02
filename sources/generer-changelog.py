# Produit changelog.html (nouveautés de chaque version, anglais et français). À lancer après generer-mentions.py, avant pub.py :
#   python3 generer-changelog.py <dossier du dépôt>
# Les textes viennent de CHANGELOG.md et docs/CHANGELOG.fr.md du dépôt : pour annoncer une version, modifier ces deux fichiers seulement.
# Une version plus récente que celle de sortie.txt n'est pas affichée.
import re,json,sys,html as H
S="/mnt/project-files/site/";D=sys.argv[1].rstrip("/")+"/"
num=lambda v:tuple(map(int,v.split(".")))
SORTIE=num(open(S+"sortie.txt").read().split("|")[0].strip())
MOIS={m:i%12+1 for i,m in enumerate("January February March April May June July August September October November December janvier février mars avril mai juin juillet août septembre octobre novembre décembre".split())}
MOTS={"en":("Latest version","Version"),"fr":("Dernière version","Version")}
def nb(t): return re.sub(r" ([!?:;»%])","\u00a0\\1",t).replace("« ","«\u00a0")
def lien(m):
    u=m[2].replace("https://rainbowsplash.app/","/")
    # un lien qui lance un téléchargement l'annonce dans son intitulé
    return f'<a href="{u}" download>{m[1]} (.dmg)</a>' if u.endswith(".dmg") else f'<a href="{u}">{m[1]}</a>'
def ligne(t): return re.sub(r"\[([^]]+)\]\(([^)]+)\)",lien,H.escape(nb(t),quote=False))
def versions(f):
    l=[]
    for v,date,c in re.findall(r"^## (\d+\.\d+\.\d+) \(([^)]+)\)\n(.*?)(?=^## |\Z)",open(D+f).read(),re.S|re.M):
        if num(v)<=SORTIE: l.append((v,date,c.strip()))
    return l
def corps(f,lg):
    o=[]
    for n,(v,date,c) in enumerate(versions(f)):
        j,m,a=re.match(r"(\d+)(?:er)? (\S+) (\d{4})$",date).groups()
        o.append(f'<section class="v" id="v{v}"><div class="tete"><h2>{MOTS[lg][1]} {v}</h2>'+(f'<span class="der">{MOTS[lg][0]}</span>' if n==0 else "")+f'<p><time datetime="{a}-{MOIS[m]:02}-{int(j):02}">{date}</time></p></div>')
        for b in re.split(r"\n\s*\n",c):
            if b.startswith("### "): o.append(f"<h3>{ligne(b[4:])}</h3>")
            elif b.startswith("- "): o.append("<ul>"+"".join(f"<li>{ligne(x)}</li>" for x in re.split(r"\n- ",b[2:]))+"</ul>")
            else: o.append(f"<p>{ligne(b)}</p>")
        o.append("</section>")
    return "".join(o)
A,B="CHANGELOG.md","docs/CHANGELOG.fr.md"
assert [v[0] for v in versions(A)]==[v[0] for v in versions(B)]!=[],"versions différentes entre les deux langues"
T={"titre":("Changelog, Splash for Mac","Nouveautés, Splash pour Mac"),"h1":("Changelog","Nouveautés"),
"intro":("What changes in Splash, version by version, latest first.","Ce qui change dans Splash, version après version, de la plus récente à la plus ancienne."),
"corps":(corps(A,"en"),corps(B,"fr"))}
CSS='''.haut{display:flex;align-items:center;justify-content:space-between;gap:24px}.haut>div{display:grid;gap:10px}.haut img{width:clamp(96px,20vw,170px);height:auto;flex:none}
.versions{display:grid;gap:28px}main .v{background:#fff;border:1px solid #A9D6F2;border-radius:28px;padding:28px 30px;gap:14px;scroll-margin-top:24px}
.tete{display:flex;flex-wrap:wrap;align-items:center;gap:4px 14px}.tete p{width:100%;color:#3F5F80}.der{background:#CDE9FB;color:#0E2F5A;font-weight:800;font-size:15px;padding:4px 13px;border-radius:99px}
.v h3{font:800 19px/1.3 Nunito,system-ui,sans-serif;margin:10px 0 0}.v ul{margin:0;padding-left:22px;display:grid;gap:8px}.v li::marker{color:#1B6FB3}
@media(max-width:480px){main .v{padding:22px 20px}}
'''
h=open(S+"legal.html").read()
def rempl(motif,neuf,t):
    t,n=re.subn(motif,lambda _:neuf,t,count=1,flags=re.S);assert n==1,motif;return t
ancien=json.loads(re.search(r"const TEXTS=(\{.*?\});\n",h,re.S)[1])
garde=("skip","accueil","lang","pied","retour","foot")
textes={lg:{**{k:ancien[lg][k] for k in garde},**{k:(v[i] if k=="corps" else nb(v[i])) for k,v in T.items()}} for i,lg in enumerate(("en","fr"))}
e=textes["en"]
h=rempl(r"<title>.*?</title>",f'<title>{e["titre"]}</title>',h)
h=rempl(r'<meta name="description" content="[^"]*">','<meta name="description" content="What is new in each version of Splash, the hydration companion for Mac.">',h)
h=rempl(r"</style>\n</head>",CSS+"</style>\n</head>",h)
h=rempl(r'<main id="contenu">.*?</main>',f'''<main id="contenu"><div class="in"><div class="haut"><div><h1 data-t="h1">{e["h1"]}</h1><p data-t="intro">{e["intro"]}</p></div><img src="img/boire.webp" width="760" height="760" alt=""></div>
<div class="versions" data-t="corps">{e["corps"]}</div>
<p><a href="/" data-t="retour">{e["retour"]}</a></p></div></main>''',h)
h=rempl(r"const TEXTS=\{.*?\};\n","const TEXTS="+json.dumps(textes,ensure_ascii=False).replace("</","<\\/")+";\n",h)
open(S+"changelog.html","w").write(h);print(len(h),"\u2014" in h,[v[0] for v in versions(A)])
