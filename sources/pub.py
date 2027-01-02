import re,base64,shutil,os,json
S="/mnt/project-files/site/";O="/mnt/project-files/site-en-ligne/"
# Polices et icône : recréées seulement si leurs sources sont là, sinon on garde les fichiers déjà présents
if os.path.exists("/tmp/w/f.css"):
  f=open("/tmp/w/f.css").read();b=re.findall(r"base64,([^)]*)\)",f)
  for n,d in zip(("baloo2-700","nunito"),b): open(O+f"fonts/{n}.woff2","wb").write(base64.b64decode(d))
h=open(S+"index.html").read()
h=re.sub(r'<meta name="claude:search".*?>\n','',h)
h=re.sub(r'<link rel="preconnect".*?<link rel="stylesheet"[^>]*>','''<link rel="preload" href="/fonts/nunito.woff2" as="font" type="font/woff2" crossorigin>
<style>@font-face{font-family:"Baloo 2";font-weight:700;font-display:swap;src:url(/fonts/baloo2-700.woff2) format("woff2")}@font-face{font-family:Nunito;font-weight:200 1000;font-display:swap;src:url(/fonts/nunito.woff2) format("woff2")}</style>''',h,flags=re.S)
d=re.search(r'<meta name="description" content="([^"]*)"',h)[1]
h=h.replace('<meta name="viewport"',f'''<link rel="canonical" href="https://rainbowsplash.app/">
<meta property="og:type" content="website"><meta property="og:url" content="https://rainbowsplash.app/"><meta property="og:title" content="Splash for Mac"><meta property="og:description" content="{d}"><meta property="og:image" content="https://rainbowsplash.app/partage.png"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="Splash, a unicorn whale with a rainbow belly, jumps out of the water"><meta name="twitter:card" content="summary_large_image">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="viewport"''',1)
import hashlib
# version dans l'adresse : une image modifiée est rechargée tout de suite
h=re.sub(r'src="img/((?:nuage_|o_)\w+\.webp)"',lambda m:f'src="img/{m[1]}?v={hashlib.md5(open(S+"img/"+m[1],"rb").read()).hexdigest()[:8]}"',h)
open(O+"index.html","w").write(h.replace("https://rainbowsplash.app/legal","/legal").replace("https://rainbowsplash.app/changelog","/changelog"))
polices=re.search(r'<link rel="preload" href="/fonts.*?</style>',h,re.S)[0]
for page in("legal","changelog"):
  m=re.sub(r'<link rel="preconnect".*?<link rel="stylesheet"[^>]*>',lambda _:polices,open(S+page+".html").read(),flags=re.S)
  open(O+page+".html","w").write(m.replace('<meta name="viewport"',f'<link rel="canonical" href="https://rainbowsplash.app/{page}">\n<meta name="viewport"',1))
if os.path.exists(O+"img"): shutil.rmtree(O+"img")
used=set(re.findall(r"img/([\w]+\.webp)",h));os.makedirs(O+"img")
dyn=[x for x in os.listdir(S+"img")]
for x in dyn: shutil.copyfile(S+"img/"+x,O+"img/"+x)
# sons de la démonstration
shutil.copytree(S+"son",O+"son",dirs_exist_ok=True)
for x in("logo.webp","favicon.png"): shutil.copyfile(S+x,O+x)
if os.path.exists("/tmp/w/iS.png"):
  from PIL import Image
  Image.open("/tmp/w/iS.png").resize((180,180),3).convert("RGBA").save(O+"apple-touch-icon.png")
open(O+"vercel.json","w").write(json.dumps({"$schema":"https://openapi.vercel.sh/vercel.json","framework":None,"buildCommand":None,"cleanUrls":True,"headers":[{"source":"/(.*)","headers":[{"key":"X-Content-Type-Options","value":"nosniff"},{"key":"Referrer-Policy","value":"strict-origin-when-cross-origin"},{"key":"X-Frame-Options","value":"DENY"}]},{"source":"/(img/.*|logo.webp|favicon.png|apple-touch-icon.png|partage.png)","headers":[{"key":"Cache-Control","value":"public, max-age=0, must-revalidate"}]},{"source":"/version.json","headers":[{"key":"Cache-Control","value":"public, max-age=3600"}]},{"source":"/fonts/(.*)","headers":[{"key":"Cache-Control","value":"public, max-age=31536000, immutable"}]}]},indent=2)+"\n")
open(O+"robots.txt","w").write("User-agent: *\nAllow: /\n")
open(O+"404.html","w").write('''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Page not found, Splash</title><meta name="viewport" content="width=device-width,initial-scale=1"><link rel="icon" href="/favicon.png"><style>@font-face{font-family:Nunito;font-weight:200 1000;src:url(/fonts/nunito.woff2)}body{margin:0;min-height:100vh;display:grid;place-content:center;justify-items:center;gap:12px;padding:24px;box-sizing:border-box;text-align:center;background:#EAF6FE;color:#0E2F5A;font:18px/1.5 Nunito,sans-serif}img{width:220px;height:auto}h1{margin:0}p{margin:0}a{margin-top:12px;padding:12px 24px;border-radius:99px;background:#175E99;color:#fff;font-weight:800;text-decoration:none}a:focus-visible{outline:3px solid #0E2F5A;outline-offset:3px}</style></head><body><img src="/img/soif.webp" width="760" height="760" alt=""><h1>This page has dried up</h1><p>The address may have changed. <span lang="fr">Cette page n’existe pas ou a changé d’adresse.</span></p><a href="/">Back to Splash</a></body></html>''')
# lu par l'application, une fois par semaine et avec accord, pour savoir si une version plus récente existe
SORTIE=(os.environ.get("SPLASH_SORTIE") or (open("/mnt/project-files/site/sortie.txt").read() if os.path.exists("/mnt/project-files/site/sortie.txt") else None))
if SORTIE: open(O+"version.json","w").write(json.dumps({"version":SORTIE.split("|")[0].strip(),"macos":"14.0","page":"https://rainbowsplash.app","notes_fr":"","notes_en":""}))
elif os.path.exists(O+"version.json"): os.remove(O+"version.json")
