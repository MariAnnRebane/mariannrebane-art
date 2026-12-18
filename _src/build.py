import re, json, os, shutil, hashlib, subprocess, sys, html
SITE_URL  = os.environ.get('SITE_URL',  'https://mariannrebane.github.io/mariannrebane-art')
SITE_PATH = os.environ.get('SITE_PATH', '/mariannrebane-art/')
OUT='out'
t=open('src/stripped.html',encoding='utf8').read()
t=t.replace('misc:"Misc"','misc:"Other projects"').replace('misc:"Varia"','misc:"Muud projektid"')
t=t.replace('<a href="#sketchbook" data-i="sketchbook"></a>','').replace('var WORKS = ["paintings", "prints", "sketchbook", "misc"];','var WORKS = ["paintings", "prints", "misc"];')
assert 'sketchbook"></a>' not in t
items=json.load(open('src/works.json'))
NAME='Mari Ann Rebane'

# ---------- split the old single file ----------
css=t[t.index('<style>')+7:t.index('</style>')]
body=t[t.index('<body>')+6:t.index('<script>\n// Sparkle')]
sp0=t.index('<script>\n// Sparkle')+len('<script>\n'); sparkle=t[sp0:t.index('</script>',sp0)]
ap0=t.index('<script>\n// ---- EDIT HERE')+len('<script>\n'); app=t[ap0:t.index('</script>',ap0)]

# ---------- CSS ----------
css=css.replace('(hover:hover) and (pointer:fine)','(min-width:761px)').replace('(any-hover:hover) and (any-pointer:fine)','(min-width:761px)')
css=css.replace('@@2@@','fox.png')
for n,f in ((3,'quicksand'),(4,'imfell'),(5,'emily-austin')): css=css.replace('@@%d@@'%n,'fonts/%s.woff'%f)
assert '@@' not in css, re.findall(r'.{30}@@\d+@@',css)
# ---------- JS ----------
def sub1(a,b,txt):
    assert txt.count(a)==1,(txt.count(a),a[:70]); return txt.replace(a,b)
s=app.index('// ---- EDIT HERE'); e=app.index('var EXH = {'); app=app[:s]+app[e:]
app=sub1('facts.appendChild(el("dt", "", tr(r[0])));','facts.appendChild(el("dt", "", (r[0] === "medium" && p.loc) ? (LANG === "et" ? "Tehnika, asukoht" : "Technique, location") : tr(r[0])));',app)
app=sub1('    var idx = ITEMS.findIndex(function (p) { return p.id === h; });','    if (h === "signup") { setTimeout(function () { var s = $("signup"); if (s) s.scrollIntoView({ behavior: "smooth", block: "center" }); }, 500); }\n    var idx = ITEMS.findIndex(function (p) { return p.id === h; });',app)
def promo(cls): return '<a class="promo '+cls+'" href="#"><span class="pe">'+'🤍 Pühadeaja erihinnad käsitsi tehtud trükistele – kingi maagiat <b>✦</b> 🪽 Originaalmaalid uue hinnaga, küsi pakkumist <b>✦</b> '*6+'</span><span class="pn">'+'🤍 Holiday special offers on handmade prints – gift a little magic <b>✦</b> 🪽 Original paintings have new pricing, write for more info <b>✦</b> '*6+'</span></a>'
assert body.count('<section><h2 data-i="feat"></h2>')==1 and body.count('  <nav>')==1
body=body.replace('<section><h2 data-i="feat"></h2>','<section>'+promo('promo-in')+'<h2 data-i="feat"></h2>').replace('  <nav>',promo('promo-top')+'\n  <nav>',1)
app=sub1('    $("lang").textContent = LANG === "en"','    document.querySelectorAll(".promo").forEach(function (a) { a.href = hrefP("prints"); });\n    $("lang").textContent = LANG === "en"',app)
app=sub1('$("d-note").textContent = nt;','var parts = nt.split("\\n\\n"), mainp = parts.filter(function (x) { return x.charAt(0) !== "\u00a7"; }), xtra = parts.filter(function (x) { return x.charAt(0) === "\u00a7"; }); $("d-note").textContent = mainp.join("\\n\\n"); var dx = $("d-extra"); dx.innerHTML = ""; xtra.forEach(function (x, k) { var q = el("p", k === 0 && x.indexOf("\u00a7\u00a7") === 0 ? "bundle" : ""); q.textContent = x.replace(/^\u00a7+/, ""); dx.appendChild(q); }); dx.style.display = xtra.length ? "" : "none"; nt = mainp.join("");',app)
body=body.replace('<p id="d-note"></p>','<p id="d-note"></p><div id="d-extra" class="note-x" style="display:none"></div>')
app=sub1('var LANG = "en", NAME = "Mari Ann Rebane";','var P = window.PAGE || { page: "home", lang: "en", base: "" }, LANG = P.lang, NAME = "Mari Ann Rebane", BASE = P.base || "";',app)
app=sub1('  function $(id) { return document.getElementById(id); }','''  function $(id) { return document.getElementById(id); }
  function pre(l) { return l === "et" ? "et/" : ""; }
  function hrefP(pg, l) { return (BASE + pre(l || LANG) + (pg === "home" ? "" : pg + "/")) || "./"; }
  function hrefI(id, l) { return BASE + pre(l || LANG) + "work/" + id + "/"; }
  function imgU(f, big) { return BASE + "assets/img/" + f + (big ? "" : "-s") + ".jpg"; }
  var REDIR = false;
  (function () { var hs = location.hash.replace("#", "").split("?")[0]; if (P.page === "home" && hs && hs !== "subscribed" && hs !== "subscribe-error") { var tgt = ITEMS.some(function (p) { return p.id === hs; }) ? hrefI(hs) : (PAGES.indexOf(hs) > 0 ? hrefP(hs) : null); if (tgt) { REDIR = true; location.replace(tgt); } } })();''',app)
app=sub1('var t = el("div", "thumb " + it.cls); picture(t, it, 0); realShape(t, it);','var t = el("div", "thumb " + it.cls); picture(t, it, 0); if (it.cat !== "paintings") t.classList.add("paper"); realShape(t, it);',app)
app=sub1('var P = window.PAGE || { page: "home", lang: "en", base: "" }, LANG = P.lang,','var P = window.PAGE || { page: "home", lang: "en", base: "" }, LANG = P.lang,',app)
app=sub1('BASE = P.base || "";','BASE = P.base || "";\n  ITEMS.forEach(function (i) { if (i.textimg && i.textimg[LANG]) i.imgs = i.imgs.concat(i.textimg[LANG]); });',app)
app=sub1('if (tgt) { REDIR = true; location.replace(tgt); } } })();','''if (tgt) { REDIR = true; location.replace(tgt); } } })();
  // First visit: Estonians (browser language or Estonian time zone) get the Estonian site, everyone else English
  (function () {
    if (REDIR || P.lang !== "en") return;
    var pref = null; try { pref = localStorage.getItem("lang"); } catch (_) {}
    if (pref) return;
    var tz = ""; try { tz = Intl.DateTimeFormat().resolvedOptions().timeZone || ""; } catch (_) {}
    var ls = ((navigator.languages && navigator.languages.length) ? navigator.languages.join(",") : (navigator.language || "")).toLowerCase();
    if (tz === "Europe/Tallinn" || /(^|,)et(-|,|$)/.test(ls)) { REDIR = true; location.replace((P.page === "work" ? hrefI(P.id, "et") : hrefP(P.page, "et")) + location.hash); }
  })();''',app)

app=sub1('function picture(box, it, n) {','function picture(box, it, n, big) {',app)
app=sub1('im.src = it.imgs[n]; im.alt = L(it, "title")','im.src = imgU(it.imgs[n], big); if (!big) im.loading = "lazy"; im.alt = L(it, "title")',app)
app=sub1('picture(m, p, n);','picture(m, p, n, true);',app)
app=sub1('picture(m, p, n, true);','picture(m, p, n, true);\n        var cp = $("d-cap"); if (!cp) { cp = el("p", "cap"); cp.id = "d-cap"; $("d-thumbs").parentNode.appendChild(cp); }\n        var cc = p.caps && p.caps[p.imgs[n]]; cp.textContent = cc ? (cc[LANG] || "") : ""; cp.hidden = !cc;',app)
app=sub1('im.src = p.imgs[n]; im.alt = "";','im.src = imgU(p.imgs[n]); im.alt = "";',app)
app=sub1('a.href = "#" + it.id;','a.href = hrefI(it.id);',app)
app=sub1('var meta = [L(it, "medium"), it.size && it.size.replace(/ /g, "\\u00a0"), L(it, "price")]','var meta = [L(it, "mshort") || L(it, "medium"), L(it, "size") && L(it, "size").replace(/ /g, "\\u00a0"), L(it, "price")]',app)
app=sub1('var m = (it.size || "").match(/(\\d+(?:[.,]\\d+)?)\\s*[×xX]\\s*(\\d+(?:[.,]\\d+)?)/); return m ? [parseFloat(m[1].replace(",", ".")), parseFloat(m[2].replace(",", "."))] : null;',
 'var sz = it.size || "", m = sz.match(/(\\d+(?:[.,]\\d+)?)\\s*[×xX]\\s*(\\d+(?:[.,]\\d+)?)/); if (m) return [parseFloat(m[1].replace(",", ".")), parseFloat(m[2].replace(",", "."))]; var o = sz.match(/Ø\\s*(\\d+(?:[.,]\\d+)?)/); return o ? [parseFloat(o[1].replace(",", ".")), parseFloat(o[1].replace(",", "."))] : null;',app)
app=sub1('''    var h = location.hash.replace("#", "").split("?")[0];
    if (h === "subscribed" || h === "subscribe-error") {
      var sk = h === "subscribed" ? "sub_ok" : "sub_err";
      history.replaceState(null, "", location.pathname + location.search);
      h = "";''','''    var h = P.page === "work" ? P.id : P.page, hs = location.hash.replace("#", "").split("?")[0];
    if (hs === "subscribed" || hs === "subscribe-error") {
      var sk = hs === "subscribed" ? "sub_ok" : "sub_err";
      history.replaceState(null, "", location.pathname + location.search);''',app)
app=sub1('a.href = "#" + c;','a.href = hrefP(c);',app)
app=sub1('pv.href = "#" + prev.id;','pv.href = hrefI(prev.id); $("d-back").href = hrefP(p.cat); document.querySelector(".pager a[data-i=all]").href = hrefP(p.cat);',app)
app=sub1('nx.href = "#" + next.id;','nx.href = hrefI(next.id);',app)
app=sub1('["size", p.size], ["price"','["size", L(p, "size")], ["edition", L(p, "edition")], ["price"',app)
app=sub1('[L(pp, "medium"), pp.size, pp.year]','[L(pp, "medium"), L(pp, "size"), pp.year]',app)
app=sub1('size:"Size",','size:"Size", edition:"Edition",',app)
app=sub1('size:"Mõõdud",','size:"Mõõdud", edition:"Tiraaž",',app)
app=sub1('$("lang").onclick = function () { LANG = LANG === "en" ? "et" : "en"; applyLang(); };','$("lang").onclick = function () { var o = LANG === "en" ? "et" : "en"; try { localStorage.setItem("lang", o); } catch (_) {} location.href = P.page === "work" ? hrefI(P.id, o) : hrefP(P.page, o); };',app)
g0=app.index('\n  function go() {\n    var m = document.querySelector("main")')+1; g1=app.index('  applyLang();\n  requestAnimationFrame')
app=app[:g0]+'''  $("d-back").addEventListener("click", function (e) {
    try { var r = document.referrer; if (r && r.indexOf(location.origin) === 0 && history.length > 1 && !/\\/work\\//.test(r)) { e.preventDefault(); history.back(); } } catch (_) {}
  });
'''+app[g1:]
app=sub1('  applyLang();\n  requestAnimationFrame','  if (!REDIR) applyLang();\n  requestAnimationFrame',app)

app=sub1('fill("more-grid", same.filter(function (i) { return i !== p; }).slice(0, 4));','fill("more-grid", same.filter(function (i) { return i !== p; }).concat(ITEMS.filter(function (i) { return i.cat !== p.cat && i.cat !== "misc"; })).slice(0, 4));',app)
app=sub1('function bigSide() { if (BIG === null) { BIG = 0; ITEMS.forEach(function (p) { var d = dims(p); if (d) BIG = Math.max(BIG, d[0], d[1]); }); } return BIG; }','function bigSide(cat) { if (BIG === null) BIG = {}; if (BIG[cat] === undefined) { var m = 0; ITEMS.forEach(function (p) { var d = dims(p); if (d && p.cat === cat) m = Math.max(m, d[0], d[1]); }); BIG[cat] = m; } return BIG[cat]; }',app)
app=sub1('if (fw < 0.3) { fw = 0.3;','if (fw < (it.cat === "paintings" ? 0.3 : 0.55)) { fw = it.cat === "paintings" ? 0.3 : 0.55;',app)
app=sub1('big = bigSide(),','big = bigSide(it.cat),',app)
app=app.replace('var BIG = null;','var BIG = null;')
css+='''
@media (min-width:761px){#feat-grid{margin-top:0}section:has(>#feat-grid)>h2{text-align:center}}
section:has(>#feat-grid)>h2{text-align:center}

.work .thumb img.ghost{display:none}
@media (min-width:761px){
.work .thumb img{transition:none!important}
.work:hover{position:relative;z-index:20}
.work:hover .thumb.has-ghost{overflow:visible!important}
.work .thumb img:not(.ghost){border:0!important}
.work:hover .thumb img:not(.ghost){width:100%!important;height:100%!important;border-radius:0!important}
.work:hover .thumb.paper{background:transparent!important}
.work .thumb img.ghost{display:block;position:absolute;left:50%;top:50%;width:calc(var(--gw,1)*100%)!important;height:calc(var(--gh,1)*100%)!important;transform:translate(-50%,-50%);object-fit:fill!important;border:0!important;pointer-events:none;z-index:6;opacity:0;border-radius:.45rem!important;box-shadow:0 0 0 2px var(--line),0 12px 32px rgba(40,10,70,.28);transition:opacity .8s ease!important}
.work:hover .thumb img.ghost{opacity:1}
}

.soldtag{display:table!important;margin:.45rem auto 0!important;white-space:nowrap}
.hero .m1{left:-5%!important;top:8%!important}.hero .m2{left:16%!important;top:-14%!important}.hero .m3{left:50%!important;top:-16%!important}.hero .m4{left:82%!important;top:-8%!important}.hero .m5{left:104%!important;top:28%!important}.hero .m6{left:98%!important;top:76%!important}
.detail > *{min-width:0}
.thumbs{display:flex!important;flex-wrap:wrap!important;gap:.5rem!important}
.cap{font-size:.92rem;color:var(--muted);margin:.6rem 0 0;font-style:italic}
.work .thumb.paper{background:#f4f1ec}
.work:hover .thumb.paper{background:transparent!important;border-color:transparent!important}
.view > section:first-child{padding-top:.4rem!important}
.work .thumb.paper img{object-fit:contain!important;background:#f4f1ec}
@media (min-width:761px){
.hero{align-items:flex-start!important;min-height:min(100svh,820px)!important;padding-top:calc(6rem + clamp(1.5rem,6svh,4rem))!important;padding-bottom:calc(3.5rem + 2cm)!important}
.hero .copy{max-width:min(40rem,calc(52vw - 2rem))!important}
.hero h1{font-size:clamp(2.2rem,min(5.4vw,10svh),4.6rem)!important;margin-bottom:.8rem!important}
.hero h1 .shine{font-size:1.6em!important}
.hero .copy p{font-size:clamp(1rem,2.7svh,1.2rem)!important}
}}
/* home heading: sit higher, tighter lines */
.hero h1{line-height:.98!important}
.hero h1 .shine{line-height:1.05!important;display:inline-block;padding:.04em .2em .34em!important;margin:0 -.1em -.34em!important}
'''
# ---------- strings for page meta (T, DESC) ----------
ti=t.index('var T = {'); te=t.index('\n};',ti)+3
open('src/T.js','w').write(t[ti:te]+'\nvar DESC='+re.search(r'var DESC = (\{.*?\});\n',t,re.S).group(1)+';\nconsole.log(JSON.stringify({T:T,DESC:DESC}))')
M=json.loads(subprocess.check_output(['node','src/T.js']))
T_,DESC=M['T'],M['DESC']

# ---------- assets ----------
os.makedirs(OUT+'/assets/fonts',exist_ok=True)
css+='''
.hero h1,.hero h1 .shine{font-family:"IM Fell English",Georgia,serif!important;font-style:normal!important;-webkit-text-stroke:0!important}
.hero h1{font-size:clamp(2.2rem,min(5vw,9svh),4.2rem)!important;line-height:1.12!important}
.hero h1 .shine{font-size:1em!important;line-height:inherit!important;padding:0 .05em!important;margin:0!important}
'''
css+='''
.works-intro{max-width:44rem;margin:0 0 2rem;font-size:1.1rem;line-height:1.7;font-style:italic;color:inherit;opacity:.9}
.promo{overflow:hidden;margin:0 calc(50% - 50vw) 2rem;background:linear-gradient(100deg,#ff2e9a,#c43cf0 35%,#7a4dff 65%,#ff2e9a);background-size:200% 100%;animation:pbg 9s linear infinite;color:#fff;white-space:nowrap;padding:.45rem 0;font-weight:700;font-size:clamp(.85rem,2.2vw,1.05rem);letter-spacing:.03em;display:block;text-decoration:none;border-top:1px solid #fff;border-bottom:1px solid #fff;box-shadow:0 0 16px 2px rgba(255,255,255,.85),0 0 60px rgba(255,255,255,.6);position:relative;z-index:2}
.promo span{display:inline-block;padding-right:2.2rem;animation:promo 34s linear infinite}
.promo b{color:#fff6c2;font-weight:400;padding:0 .9rem}
html.pg-home .promo-top{display:none}html.pg-home .promo-in{margin-top:-1.5rem;margin-bottom:3rem}html:not(.pg-home) .promo-in{display:none}html:not(.pg-home) .promo-top{margin-bottom:0}
.note-x{margin:1.2rem 0 1.6rem;padding:1rem 1.2rem;border-left:4px solid var(--accent);background:rgba(184,68,154,.1);border-radius:0 14px 14px 0;max-width:40rem}
.note-x p{margin:0 0 .7rem;font-style:italic;line-height:1.7;color:var(--ink,inherit)}.note-x p:last-child{margin-bottom:0}.note-x p.bundle{font-weight:700;font-style:normal}
html[lang=et] .promo .pn,html[lang=en] .promo .pe{display:none}
@keyframes promo{from{transform:translateX(0)}to{transform:translateX(-50%)}}@keyframes pbg{from{background-position:0 0}to{background-position:200% 0}}
@media (prefers-reduced-motion:reduce){.promo span,.promo{animation:none}.promo{white-space:normal;text-align:center;padding:1rem 1.2rem}}
'''
open(OUT+'/assets/site.css','w',encoding='utf8').write(css)
open(OUT+'/assets/sparkle.js','w',encoding='utf8').write(sparkle)
open(OUT+'/assets/app.js','w',encoding='utf8').write(app)
open(OUT+'/assets/data.js','w',encoding='utf8').write('var ITEMS = '+json.dumps(items,ensure_ascii=False,indent=1)+';\n')
for n,f in ((3,'quicksand'),(4,'imfell'),(5,'emily-austin')): shutil.copy('src/raw/%d.woff'%n,OUT+'/assets/fonts/%s.woff'%f)
shutil.copy('src/raw/2.png',OUT+'/assets/fox.png'); shutil.copy('src/raw/0.png',OUT+'/assets/favicon.png'); shutil.copy('src/raw/1.png',OUT+'/assets/apple-touch-icon.png')
def h8(*fs): return hashlib.md5(b''.join(open(OUT+'/assets/'+f,'rb').read() for f in fs)).hexdigest()[:8]
V=h8('site.css','sparkle.js','app.js','data.js')

# ---------- pages ----------
WORKS=['paintings','prints','misc']
STATIC=['home','statement','exhibitions','contact','privacy','terms']+WORKS
def esc(x): return html.escape(x,quote=True)
def L(p,k,lang): return (lang=='en' and p.get(k+'_en')) or p.get(k)
def path_of(page,lang,id=None):
    pre='et/' if lang=='et' else ''
    if page=='work': return pre+'work/%s/'%id
    return pre+('' if page=='home' else page+'/')
def base_of(page,lang,id=None):
    return '../'*len([x for x in path_of(page,lang,id).split('/') if x])
def meta_of(page,lang,id=None):
    T=T_[lang]
    if page=='work':
        p=next(i for i in items if i['id']==id); nn=L(p,'note',lang) or ''
        title=L(p,'title',lang)+' – '+NAME
        d=L(p,'title',lang)+' – '+', '.join(x for x in [L(p,'medium',lang),L(p,'size',lang),p.get('year')] if x)+'. '+((re.sub(r'\s+\S*$','',nn.split('\n')[0][:110])+'…') if nn else '')
        return title,d
    if page=='home': return NAME+(' – Maali- ja trükikunstnik' if lang=='et' else ' – Painter and printmaker'),DESC[lang]
    key={'statement':'nav_statement','exhibitions':'nav_exh','contact':'nav_contact','privacy':'priv_h','terms':'terms_h'}.get(page,page)
    return T[key]+' – '+NAME,DESC[lang]
def render(page,lang,id=None):
    base=base_of(page,lang,id); title,desc=meta_of(page,lang,id)
    canon=SITE_URL+'/'+path_of(page,lang,id)
    alt={l:SITE_URL+'/'+path_of(page,l,id) for l in ('en','et')}
    img=SITE_URL+'/assets/img/hero.jpg'
    if page=='work':
        p=next(i for i in items if i['id']==id); img=SITE_URL+'/assets/img/%s.jpg'%p['imgs'][0]
    ld={"@context":"https://schema.org","@type":"Person","name":NAME,"jobTitle":"Painter and printmaker","description":DESC['en'],"nationality":"Estonian","url":SITE_URL+'/',"knowsLanguage":["et","en"],"sameAs":["https://www.instagram.com/mariannrebane.art","https://www.tiktok.com/@mariannrebane.art"]}
    lds=[ld]
    if page=='work':
        lds.append({"@context":"https://schema.org","@type":"VisualArtwork","name":L(p,'title',lang),"creator":{"@type":"Person","name":NAME},"artform":"Print" if p['cat']=='prints' else ("Mural" if p['id'] in ('puudutus','rohemu-seinamaal') else ("Bookmark" if p['id']=='bookmarks' else "Painting")),"dateCreated":p.get('year',''),"image":img,"url":canon,"description":(L(p,'note',lang) or '').split('\n')[0]})
    noindex = page in ('misc',) and not any(i['cat']==page for i in items)
    h='<!DOCTYPE html>\n<html lang="%s" class="pg-%s">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'%(lang,page)
    h+='<title>%s</title>\n<meta name="description" content="%s">\n<meta name="author" content="%s">\n'%(esc(title),esc(desc),NAME)
    if noindex: h+='<meta name="robots" content="noindex">\n'
    h+='<link rel="canonical" href="%s">\n<link rel="alternate" hreflang="en" href="%s"><link rel="alternate" hreflang="et" href="%s"><link rel="alternate" hreflang="x-default" href="%s">\n'%(canon,alt['en'],alt['et'],alt['en'])
    h+='<meta property="og:type" content="website"><meta property="og:site_name" content="%s">\n<meta property="og:title" content="%s"><meta property="og:description" content="%s"><meta property="og:url" content="%s"><meta property="og:image" content="%s">\n'%(NAME,esc(title),esc(desc),canon,img)
    h+='<meta property="og:locale" content="%s"><meta property="og:locale:alternate" content="%s">\n'%(('et_EE','en_GB') if lang=='et' else ('en_GB','et_EE'))
    h+='<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="%s"><meta name="twitter:description" content="%s"><meta name="twitter:image" content="%s">\n<meta name="theme-color" content="#2a1650">\n'%(esc(title),esc(desc),img)
    h+='<link rel="icon" type="image/png" href="%sassets/favicon.png"><link rel="apple-touch-icon" href="%sassets/apple-touch-icon.png">\n'%(base,base)
    for l_ in lds: h+='<script type="application/ld+json">%s</script>\n'%json.dumps(l_,ensure_ascii=False)
    h+='<script>document.documentElement.classList.add("js-loading");setTimeout(function(){document.documentElement.classList.remove("js-loading")},6000);</script>\n'
    h+='<link rel="stylesheet" href="%sassets/site.css?v=%s">\n</head>\n<body>'%(base,V)
    b=body
    def lk(m):
        pg=m.group(1); return 'href="%s"'%((base+('et/' if lang=='et' else '')+('' if pg=='home' else pg+'/')) or './')
    b=re.sub(r'href="#([a-z]+)"',lk,b)
    b=b.replace('@@6@@',base+'assets/img/hero.jpg').replace('@@7@@',base+'assets/img/statement.jpg')
    assert '@@' not in b
    b=b.replace('<html','<html')
    pg_js=json.dumps({"page":page,"lang":lang,"base":base,**({"id":id} if id else {})})
    h+=b+'<script>window.PAGE=%s;</script>\n<script src="%sassets/sparkle.js?v=%s"></script>\n<script src="%sassets/data.js?v=%s"></script>\n<script src="%sassets/app.js?v=%s"></script>\n</body>\n</html>\n'%(pg_js,base,V,base,V,base,V)
    return h

TH={'en':dict(t="Thank you, you're on the list ✦",a="Thank you for joining. I'll let you know when new paintings and exhibitions are coming.",btn='Back to my website',ti='Thank you'),
 'et':dict(t='Aitäh, oled listis ✦',a="Aitäh, et liitusid. Annan sulle teada, kui tulemas on uusi maale ja näitusi.",btn='Tagasi veebilehele',ti='Aitäh')}
def render_thanks(lang):
    base=base_of('thanks',lang); X=TH[lang]; home=base+('et/' if lang=='et' else '')
    other=SITE_URL+'/'+path_of('thanks','et' if lang=='en' else 'en')
    h='<!DOCTYPE html>\n<html lang="%s">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<title>%s – %s</title>\n<meta name="robots" content="noindex">\n<meta name="theme-color" content="#2a1650">\n'%(lang,X['ti'],NAME)
    h+='<link rel="icon" type="image/png" href="%sassets/favicon.png">\n<link rel="stylesheet" href="%sassets/site.css?v=%s">\n<style>.thx{min-height:70vh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:3rem 0}.thx h1{font-size:clamp(2.8rem,9vw,5rem);margin:0 0 1rem}.thx p{max-width:30rem;margin:0 auto 2rem;font-size:1.2rem;line-height:1.6}.thx .btn{display:inline-block}</style>\n</head>\n<body>'%(base,base,V)
    h+='<canvas id="sparkle" aria-hidden="true"></canvas>\n<div class="wrap"><nav><a class="brand" href="%s"><span class="fox-s" aria-hidden="true"></span>Mari Ann Rebane</a></nav>\n<main><section class="thx"><h1 id="th">%s</h1><p id="tp">%s</p><a class="btn" href="%s">%s</a></section></main></div>\n'%(home,X['t'],X['a'],home,X['btn'])
    h+='<script src="%sassets/sparkle.js?v=%s"></script>\n</body>\n</html>\n'%(base,V)
    return h
for lang in ('en','et'):
    d=OUT+'/'+path_of('thanks',lang); os.makedirs(d,exist_ok=True); open(d+'index.html','w',encoding='utf8').write(render_thanks(lang))
for _l,_p in (('en','subscribe/'),('et','et/subscribe/')):
    _t=('../' if _l=='en' else '../../')+('' if _l=='en' else 'et/')
    _u=SITE_URL+'/'+('et/' if _l=='et' else '')+'#signup'
    os.makedirs(OUT+'/'+_p,exist_ok=True)
    open(OUT+'/'+_p+'index.html','w',encoding='utf8').write('<!DOCTYPE html><html lang="%s"><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Mari Ann Rebane</title><meta http-equiv="refresh" content="0;url=%s"><link rel="canonical" href="%s"><script>location.replace(%r)</script></head><body></body></html>'%(_l,_u,_u,_u))
pages=[]
for lang in ('en','et'):
    for pg in STATIC: pages.append((pg,lang,None))
    for it in items: pages.append(('work',lang,it['id']))
for pg,lang,id in pages:
    d=OUT+'/'+path_of(pg,lang,id); os.makedirs(d,exist_ok=True)
    open(d+'index.html','w',encoding='utf8').write(render(pg,lang,id))
# sitemap, robots, 404
urls=[]
for pg in STATIC+[('work',i['id']) for i in items]:
    if isinstance(pg,tuple): kind,id=pg
    else:
        kind,id=pg,None
        if pg in ('misc',) and not any(i['cat']==pg for i in items): continue
    e=SITE_URL+'/'+path_of(kind,'en',id); z=SITE_URL+'/'+path_of(kind,'et',id)
    for loc in (e,z): urls.append('<url><loc>%s</loc><xhtml:link rel="alternate" hreflang="en" href="%s"/><xhtml:link rel="alternate" hreflang="et" href="%s"/></url>'%(loc,e,z))
open(OUT+'/sitemap.xml','w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'+'\n'.join(urls)+'\n</urlset>\n')
open(OUT+'/robots.txt','w').write('User-agent: *\nAllow: /\n\nSitemap: %s/sitemap.xml\n'%SITE_URL)
open(OUT+'/.nojekyll','w').write('')
if SITE_PATH=='/': open(OUT+'/CNAME','w').write(SITE_URL.split('://',1)[1]+'\n')
f404=open('/home/claude/mariannrebane-art/404.html',encoding='utf8').read()
f404=f404.replace('/mariannrebane-art/',SITE_PATH)
open(OUT+'/404.html','w',encoding='utf8').write(f404)
print(len(pages),'pages; version',V)
