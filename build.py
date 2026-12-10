# -*- coding: utf-8 -*-
import json, os, html
ROOT = os.path.dirname(os.path.abspath(__file__))
E = "info@treehouseweb.com"
CATS = ["Pletené", "Svrchní oděvy", "Košile a halenky", "Kalhoty a sukně", "Šaty", "Doplňky"]
CS = ["XS", "S", "M", "L", "XL"]
P = [
 dict(id="svetr-oblo", name="Svetr Oblo", cat="Pletené", price=6990, color="Krémová", sizes=CS,
  img=["p01-main","p01-det"], lead="Klasický svetr s kulatým výstřihem z jemné kašmírové příze. Volný střih, který padne na první pohled a hodí se ke všemu.",
  desc="Měkký svetr střední hmotnosti s úzkým žebrovaným lemem u krku, rukávů i spodního okraje. Volnější střih ve tvaru písmene A, kdy se rukávy lehce zužují k zápěstí. Nosí se na tričko i samostatně.",
  mat="100 % kašmír", care=["Jemné praní v ruce nebo šetrný program na 30 °C","Sušit vleže, netřít a nežmoulat","Žehlit z rubu na nejnižší stupeň"], cut="Volný střih. Modelka nosí velikost S."),
 dict(id="kabat-mlha", name="Kabát Mlha", cat="Svrchní oděvy", price=12900, color="Velbloudí", sizes=CS,
  img=["p02-main","p02-det"], lead="Dlouhý jednořadý kabát z hustě tkané vlny. Čisté linie, měkké ramenní švy a lehce zaoblený límec.",
  desc="Zimní kabát po lýtka s jednou velkou knoflíkovou dírkou a skrytými kapsami ve švech. Hladká vlněná příze s příměsí kašmíru dodává látce hebkost a krásně se vlní při chůzi. Podšívka z viskózy.",
  mat="80 % vlna, 20 % kašmír. Podšívka 100 % viskóza", care=["Pouze chemické čištění","Skladovat na širokém ramínku","Vlnu občas pročesat kartáčem na oblečení"], cut="Oversize střih. Modelka nosí velikost S."),
 dict(id="kosile-len", name="Košile Len", cat="Košile a halenky", price=3490, color="Přírodní", sizes=CS,
  img=["p03-main","p03-det"], lead="Volná košile z prané lněné tkaniny. S každým praním je měkčí a příjemnější.",
  desc="Oversize košile s měkkým límcem, jednou náprsní kapsou a rukávy, které se dají vyhrnout. Len je předpraný, takže se nesráží a od prvního nošení má přirozeně pomačkaný vzhled.",
  mat="100 % len", care=["Praní na 40 °C","Sušit na vzduchu, žehlit ještě vlhké","Mačkání patří k charakteru lnu"], cut="Oversize střih. Modelka nosí velikost S."),
 dict(id="kalhoty-linie", name="Kalhoty Linie", cat="Kalhoty a sukně", price=4990, color="Černá", sizes=CS,
  img=["p04-main","p04-det"], lead="Široké kalhoty s vysokým pasem a předním záševkem z těžší vlněné tkaniny.",
  desc="Kalhoty inspirované pánským střihem s ostrou puky, skrytým zapínáním a kapsami ve švech. Padnou ve struku, široké nohavice se krásně lámou na botě. Bavlněná podšívka v pasu.",
  mat="97 % vlna, 3 % elastan", care=["Chemické čištění nebo šetrné praní","Žehlit přes vlhkou utěrku","Větrat, praní jen když je třeba"], cut="Vysoký pas, široká nohavice. Modelka nosí velikost S."),
 dict(id="saty-soumrak", name="Šaty Soumrak", cat="Šaty", price=7490, color="Šampaňská", sizes=CS,
  img=["p05-main","p05-det"], lead="Hedvábné midi šaty na tenká ramínka. Šikmý střih, který se lehce lne k postavě.",
  desc="Šaty ze saténového hedvábí střižené našikmo, takže látka krásně splývá. Nastavitelná ramínka, bez zipu a bez zbytečných detailů. Přes den s kardiganem, večer samostatně.",
  mat="100 % hedvábí", care=["Jemné praní v ruce na 30 °C","Nemačkat, sušit ve stínu","Žehlit z rubu na nejnižší stupeň"], cut="Šikmý střih. Modelka nosí velikost S."),
 dict(id="kabelka-oblouk", name="Kabelka Oblouk", cat="Doplňky", price=9900, color="Černá", sizes=["Jedna velikost"],
  img=["p06-main","p06-det"], lead="Strukturovaná kabelka z hladké kůže s jedním držadlem. Pojme A4 i notebook.",
  desc="Pevný tvar, hladká kůže bez loga, jednoduchá výbava a prostorná vnitřní kapsa na zip. Nosí se v ruce nebo na předloktí.",
  mat="Hovězí useň, bavlněná podšívka", care=["Otírat měkkým suchým hadříkem","Chránit před deštěm a přímým sluncem","Skladovat v plátěném sáčku"], cut="Rozměry: [doplnit]"),
 dict(id="kardigan-dym", name="Kardigan Dým", cat="Pletené", price=4590, color="Ovesná", sizes=CS,
  img=["p07-main","p07-det"], lead="Dlouhý otevřený kardigan z hřejivé merino vlny. Přehodíte přes cokoli.",
  desc="Hrubší žebrovaná pleteň, bez zapínání, s hlubokými kapsami. Delší délka do půli stehen. Merino nekouše a dobře hřeje i při nízkých teplotách.",
  mat="100 % merino vlna", care=["Praní vlny na 30 °C","Sušit vleže","Žmolky odstranit hřebínkem na vlnu"], cut="Volný, delší střih. Modelka nosí velikost S."),
 dict(id="halenka-opal", name="Halenka Opál", cat="Košile a halenky", price=4290, color="Slonovinová", sizes=CS,
  img=["p08-main","p08-det"], lead="Hedvábná halenka s měkce splývavým výstřihem. K džínám i ke kalhotám s vysokým pasem.",
  desc="Hladká hedvábná halenka s širším výstřihem, který se jemně vlní. Perleťové knoflíky na manžetách, mírně prodloužená záda.",
  mat="100 % hedvábí", care=["Jemné praní v ruce na 30 °C","Sušit ve stínu","Žehlit z rubu na nejnižší stupeň"], cut="Volný střih. Modelka nosí velikost S."),
 dict(id="sal-duna", name="Šál Duna", cat="Doplňky", price=3990, color="Písková", sizes=["Jedna velikost"],
  img=["p09-main","p09-det"], lead="Velký šál z hebkého kašmíru. Dá se nosit jako šátek, přehoz i přikrývka na cesty.",
  desc="Měkce česaná příze, třásňový okraj. Rozměr 70 × 200 cm dává dost látky na dvojité obtočení.",
  mat="100 % kašmír", care=["Jemné praní v ruce na 30 °C","Sušit vleže","Skladovat složený, ne na ramínku"], cut="Rozměr 70 × 200 cm"),
 dict(id="sukne-rano", name="Sukně Ráno", cat="Kalhoty a sukně", price=3290, color="Kamenná", sizes=CS,
  img=["p10-main","p10-det"], lead="Splývavá midi sukně z lněné tkaniny s vysokým pasem a skrytými kapsami.",
  desc="Rozšířená sukně v délce do půli lýtek, se širším pasem a skrytým zipem na boku. Len s příměsí viskózy se méně mačká a lépe padne.",
  mat="70 % len, 30 % viskóza", care=["Praní na 30 °C","Sušit na vzduchu","Žehlit ještě vlhké"], cut="Vysoký pas, délka midi. Modelka nosí velikost S."),
]
def kc(n): return "{:,}".format(n).replace(",", "\u00a0") + "\u00a0Kč"
def esc(s): return html.escape(s, quote=True)
def wm(h=26):
    return '<svg viewBox="0 0 150 40" role="img" aria-label="TIŠA" xmlns="http://www.w3.org/2000/svg"><text x="75" y="31" text-anchor="middle" font-size="34" letter-spacing="9">TIŠA</text></svg>'
NAV = [("katalog.html","Kolekce"),("o-znacce.html","O značce"),("kontakt.html","Kontakt")]
def page(fname, title, desc, body, active="", pre=""):
    nav_d = "".join('<a href="%s"%s>%s</a>' % (h, ' class="on"' if h == active else "", t) for h, t in NAV)
    nav_m = "".join('<a href="%s">%s</a>' % (h, t) for h, t in [("katalog.html","Kolekce"),("o-znacce.html","O značce"),("kontakt.html","Kontakt"),("kosik.html","Košík")])
    out = '''<!DOCTYPE html>
<html lang="cs">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<meta name="robots" content="noindex">
<title>%s</title>
<meta name="description" content="%s">
<meta name="theme-color" content="#f6f2ea">
<meta property="og:title" content="%s"><meta property="og:type" content="website"><meta property="og:locale" content="cs_CZ">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,300;0,400;0,500;1,300;1,400&family=Inter:wght@300;400;500&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
%s
</head>
<body>
<div class="bar">Ukázkový náhled e-shopu. Prodej se spouští brzy. <a href="kontakt.html">Kontakt</a></div>
<header class="hdr"><div class="wrap hdr-in">
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i></button>
<nav class="nav-d" aria-label="Hlavní">%s</nav>
<a class="logo" href="index.html" aria-label="TIŠA, úvodní stránka">%s</a>
<div class="hdr-r"><a class="cartlink" href="kosik.html" aria-label="Košík"><span>Košík</span><b class="cartcount">0</b></a></div>
</div></header>
<div class="menu" aria-label="Menu"><nav>%s</nav><small>Ukázkový náhled. Zboží zatím nelze objednat.</small></div>
<main>
%s
</main>
<footer class="ftr"><div class="wrap">
<a class="logo-b" href="index.html" aria-label="TIŠA">%s</a>
<div class="ftr-g">
<div><h4>Značka</h4><p style="max-width:34ch">Tiché oblečení z přírodních materiálů. Málo kusů, které vydrží.</p></div>
<div><h4>Nakupovat</h4><ul>%s</ul></div>
<div><h4>Informace</h4><ul><li><a href="o-znacce.html">O značce</a></li><li><a href="obchodni-podminky.html">Obchodní podmínky</a></li><li><a href="reklamace.html">Reklamace a vrácení</a></li><li><a href="kontakt.html">Kontakt</a></li></ul></div>
<div><h4>Napište nám</h4><ul><li><a href="mailto:%s">%s</a></li></ul></div>
</div>
<small>Ukázkový náhled e-shopu připravený agenturou Tree House Web. Zobrazené zboží zatím nelze objednat, produkty a parametry jsou ukázkové. © 2026 TIŠA</small>
</div></footer>
<div class="toast" id="toast" role="status" aria-live="polite"></div>
<script src="js/config.js"></script>
<script src="js/products.js"></script>
<script src="js/app.js" defer></script>
</body></html>''' % (esc(title), esc(desc), esc(title), pre, nav_d, wm(), nav_m, body, wm(),
        "".join('<li><a href="katalog.html#%s">%s</a></li>' % (esc(c), c) for c in CATS[:5]), E, E)
    open(os.path.join(ROOT, fname), "w", encoding="utf-8").write(out)

def card(p, i, rv=True):
    return ('<a class="card%s" href="produkt-%s.html" data-cat="%s" data-price="%d" data-i="%d">'
            '<div class="ph"><img src="img/%s.webp" alt="%s, %s" width="432" height="576" loading="lazy" decoding="async"><img src="img/%s.webp" alt="" width="432" height="576" loading="lazy" decoding="async"></div>'
            '<h3>%s</h3><div class="cat">%s</div><div class="pr">%s</div></a>') % (
            " rv" if rv else "", p["id"], esc(p["cat"]), p["price"], i, p["img"][0], esc(p["name"]), esc(p["color"].lower()), p["img"][1], esc(p["name"]), esc(p["cat"]), kc(p["price"]))
byid = {p["id"]: p for p in P}

# JS data
js = [dict(id=p["id"], name=p["name"], price=p["price"], img=p["img"]) for p in P]
open(os.path.join(ROOT, "js/products.js"), "w", encoding="utf-8").write("window.PRODUCTS=" + json.dumps(js, ensure_ascii=False) + ";\n")

# INDEX
feat = ["svetr-oblo", "kabat-mlha", "kosile-len", "kabelka-oblouk"]
home = '''
<section class="hero" style="padding:0">
<picture><source media="(max-width:759px)" srcset="img/hero-m.webp"><img src="img/hero.webp" alt="Modelka v dlouhém velbloudím kabátě v minimalistickém prostoru" width="1280" height="720" fetchpriority="high"></picture>
<div class="hero-t"><div class="wrap"><span class="eyebrow">Kolekce zima 2026</span><h1>Tiché <em>oblečení</em> na každý den</h1><a class="btn" href="katalog.html">Prohlédnout kolekci</a></div></div>
</section>
<section class="intro"><div class="wrap rv"><span class="eyebrow">Naše filozofie</span><p>Méně kousků, lepší materiály a střihy, které nepodléhají módě.</p></div></section>
<section style="padding-top:20px"><div class="wrap">
<div class="sec-h rv"><h2>Kolekce</h2><a class="link" href="katalog.html">Vše</a></div>
<div class="cols">
<a class="col rv" href="katalog.html#Pletené"><img src="img/coll-knit.webp" alt="Složené pletené svetry" width="432" height="576" loading="lazy"><span>Pletené<small>2 kusy</small></span></a>
<a class="col rv" href="katalog.html#Košile a halenky"><img src="img/coll-linen.webp" alt="Lněné oblečení na ramínku" width="432" height="576" loading="lazy"><span>Len a hedvábí<small>2 kusy</small></span></a>
<a class="col rv" href="katalog.html#Doplňky"><img src="img/coll-acc.webp" alt="Kabelka a šál" width="432" height="576" loading="lazy"><span>Doplňky<small>2 kusy</small></span></a>
</div></div></section>
<section style="padding-top:0"><div class="wrap">
<div class="sec-h rv"><h2>Vybrané kousky</h2><a class="link" href="katalog.html">Zobrazit vše</a></div>
<div class="grid g4">%s</div></div></section>
<div class="full"><img src="img/about.webp" alt="Světlý minimalistický interiér s lněným oblečením na židli" width="1280" height="720" loading="lazy"><div class="cap"><div class="wrap"><h2>Klid začíná u&nbsp;toho, co nosíme</h2></div></div></div>
<section class="story"><div class="wrap story-g">
<img class="rv" src="img/story.webp" alt="Ruce krejčího stříhající krémovou vlněnou látku" width="576" height="432" loading="lazy">
<div class="rv"><span class="eyebrow">Příběh značky</span><h2>Ušito pro dlouhé nošení</h2>
<p>TIŠA vznikla z touhy po oblečení, které nekřičí. Vybíráme přírodní materiály, kašmír, vlnu, len a hedvábí, a střihy držíme jednoduché, aby se daly kombinovat navždy.</p>
<p>Věříme, že šatník má být malý a dobrý. Každý kus navrhujeme tak, aby vydržel víc než jednu sezónu.</p>
<p style="margin-top:26px"><a class="link" href="o-znacce.html">Celý příběh</a></p></div></div></section>
<section><div class="wrap"><div class="vals">
<div class="rv"><h3>Přírodní materiály</h3><p>Kašmír, merino, len a hedvábí. Žádné zbytečné příměsi.</p></div>
<div class="rv"><h3>Nadčasové střihy</h3><p>Čisté linie bez loga. Nosíte oblečení, ne nápis.</p></div>
<div class="rv"><h3>Péče, která vydrží</h3><p>U každého kousku najdete jasný návod, jak o něj pečovat.</p></div>
</div></div></section>
<section class="nl"><div class="wrap rv"><span class="eyebrow">Newsletter</span><h2>Buďte u začátku prodeje</h2>
<p>Dejte nám vědět, že vás zajímáme. Prodej se spouští brzy.</p>
<form id="nl-form"><label class="sr" for="nl-e">E-mail</label><input id="nl-e" type="email" required placeholder="Váš e-mail" autocomplete="email"><button class="btn btn-d" type="submit">Mám zájem</button></form>
<div class="msg" id="nl-msg" role="status"></div></div></section>
''' % "".join(card(byid[i], n) for n, i in enumerate(feat))
page("index.html", "TIŠA | Tiché oblečení z přírodních materiálů", "TIŠA je ukázková značka quiet luxury: kašmír, vlna, len a hedvábí v nadčasových střizích. Náhled e-shopu.", home,
     pre='<link rel="preload" as="image" href="img/hero.webp" media="(min-width:760px)"><link rel="preload" as="image" href="img/hero-m.webp" media="(max-width:759px)">')

# KATALOG
chips = '<button class="chip on" data-cat="all">Vše</button>' + "".join('<button class="chip" data-cat="%s">%s</button>' % (esc(c), c) for c in CATS if any(p["cat"] == c for p in P))
cat = '''
<div class="wrap"><div class="page-h"><span class="eyebrow">Kolekce zima 2026</span><h1>Kolekce</h1></div>
<div class="chips" role="group" aria-label="Kategorie">%s</div>
<div class="tools"><span id="cnt">%d produktů</span><label class="sr" for="sort">Řazení</label><select id="sort"><option value="def">Doporučené</option><option value="asc">Cena: od nejnižší</option><option value="desc">Cena: od nejvyšší</option></select></div>
<div class="grid g4" style="padding-bottom:110px">%s</div></div>
''' % (chips, len(P), "".join(card(p, n, rv=False) for n, p in enumerate(P)))
page("katalog.html", "Kolekce | TIŠA", "Kašmírové svetry, vlněné kabáty, lněné košile, kalhoty, šaty a doplňky. Ukázková kolekce TIŠA.", cat, active="katalog.html")

# PRODUKT
for n, p in enumerate(P):
    rel = [q for q in P if q["id"] != p["id"] and q["cat"] != p["cat"]]
    rel = (rel[n % len(rel):] + rel[:n % len(rel)])[:4]
    sz = "".join('<button type="button" data-s="%s">%s</button>' % (esc(s), s) for s in p["sizes"])
    imgs = "".join('<img src="img/%s.webp" alt="%s, %s" width="864" height="1152"%s>' % (im, esc(p["name"]), "celkový pohled" if k == 0 else "detail materiálu", ' fetchpriority="high"' if k == 0 else ' loading="lazy"') for k, im in enumerate(p["img"]))
    care = "".join("<li>%s</li>" % c for c in p["care"])
    body = '''
<div class="wrap"><div class="crumb"><a href="index.html">Úvod</a> / <a href="katalog.html#%s">%s</a> / %s</div>
<div class="pd" id="pd" data-id="%s">
<div><div class="gal">%s</div><div class="dots" aria-hidden="true"><i class="on"></i><i></i></div></div>
<div class="pi"><span class="eyebrow">%s · %s</span><h1>%s</h1><div class="price">%s</div><div class="tax">Cena včetně DPH. Doprava se počítá při objednávce.</div>
<p class="lead">%s</p>
<div class="sz-h"><span>Velikost</span></div>
<div class="sizes" role="group" aria-label="Velikost">%s</div><div class="hint" id="hint" role="alert"></div>
<button class="btn btn-d btn-w" id="add" type="button" style="margin-top:6px">Do košíku</button>
<div class="note">Ukázkový produkt. Prodej se spouští brzy, objednávky zatím nepřijímáme.</div>
<div class="acc">
<details open><summary>Popis</summary><div class="b"><p>%s</p><p style="margin-top:10px">%s</p></div></details>
<details><summary>Materiál a péče</summary><div class="b"><p><b style="font-weight:500">Složení:</b> %s</p><ul style="margin-top:10px">%s</ul></div></details>
<details><summary>Doprava a vrácení</summary><div class="b"><p>Podmínky dopravy a platby doplníme podle skutečného prodejce. Spotřebitel má právo odstoupit od smlouvy do 14 dnů od převzetí zboží. Více v <a href="obchodni-podminky.html" style="text-decoration:underline">obchodních podmínkách</a> a <a href="reklamace.html" style="text-decoration:underline">reklamačním řádu</a>.</p></div></details>
</div></div></div></div>
<section class="rel"><div class="wrap"><div class="sec-h rv"><h2>Doplňte outfit</h2></div><div class="grid g4">%s</div></div></section>
''' % (esc(p["cat"]), p["cat"], p["name"], p["id"], imgs, p["cat"], p["color"], p["name"], kc(p["price"]), p["lead"], sz, p["desc"], p["cut"], p["mat"], care, "".join(card(q, k) for k, q in enumerate(rel)))
    page("produkt-%s.html" % p["id"], "%s | TIŠA" % p["name"], p["lead"], body, active="katalog.html")

# KOSIK
cart = '''
<div class="wrap"><div class="page-h"><span class="eyebrow">Váš výběr</span><h1>Košík</h1></div>
<div class="cart-l" id="cart-list"></div>
<div class="sum" id="cart-sum" style="display:none"><div class="t"><span>Celkem</span><b style="font-weight:400" id="total">0</b></div><p class="note" style="margin:0 0 20px">Doprava a platba se doplní při spuštění prodeje.</p><button class="btn btn-d btn-w" id="order" type="button">Objednat</button></div>
<div style="height:100px"></div></div>
<dialog id="preview-dlg"><h3>Tohle je zatím náhled</h3><p>Prodej se spouští brzy a objednávky zatím nepřijímáme. Nic se neodeslalo ani neúčtovalo. Dejte nám vědět, že vás zajímáme, a ozveme se, až bude možné nakoupit.</p>
<div class="acts"><a class="btn btn-d" href="mailto:%s?subject=%s">Napsat na %s</a><a class="btn" style="border-color:var(--ink)" href="index.html#nl-form" data-close>Newsletter</a><button class="btn" style="border-color:var(--ink)" data-close type="button">Zavřít</button></div></dialog>
''' % (E, "Zájem%20o%20TIŠA", E)
page("kosik.html", "Košík | TIŠA", "Váš košík v ukázkovém e-shopu TIŠA.", cart)

# O ZNACCE
about = '''
<div class="wrap"><div class="page-h"><span class="eyebrow">O značce</span><h1>Oblečení, které<br>dýchá s vámi</h1></div></div>
<div class="full" style="aspect-ratio:16/9"><img src="img/about.webp" alt="Světlý minimalistický interiér" width="1280" height="720"></div>
<section><div class="wrap story-g" style="align-items:start"><div class="rv"><h2>Proč TIŠA</h2></div>
<div class="rv"><p>TIŠA je značka pro lidi, kteří chtějí mít méně oblečení, ale lepšího. Nepotřebujeme sezónní trendy ani výrazná loga. Stačí dobrý střih, přírodní materiál a barvy, které jdou ke všemu.</p>
<p>Paleta je záměrně tlumená: krémová, písková, velbloudí a černá. Každý kus tak jde snadno spojit s ostatními, aby se šatník skládal sám.</p>
<p>Název TIŠA znamená ticho. Takové oblečení chceme dělat: bez křiku, s důrazem na kvalitu.</p></div></div></section>
<section class="story"><div class="wrap"><div class="vals">
<div class="rv"><h3>Materiály</h3><p>Používáme kašmír, merino, len a hedvábí. U každého produktu uvádíme přesné složení.</p></div>
<div class="rv"><h3>Střihy</h3><p>Jednoduché tvary s důrazem na proporce, které se nepřežijí.</p></div>
<div class="rv"><h3>Péče</h3><p>Ke každému kusu napíšeme, jak o něj pečovat, aby vydržel co nejdéle.</p></div>
</div><p class="note" style="margin-top:40px">TIŠA je zatím ukázková značka a tento web je náhled e-shopu. Produkty, ceny a parametry se před spuštěním prodeje upřesní podle skutečného sortimentu.</p></div></section>
'''
page("o-znacce.html", "O značce | TIŠA", "Příběh značky TIŠA: tiché oblečení z přírodních materiálů.", about, active="o-znacce.html")

# KONTAKT
contact = '''
<div class="wrap"><div class="page-h"><span class="eyebrow">Kontakt</span><h1>Ozvěte se nám</h1><p>Zajímá vás kolekce nebo spuštění prodeje? Napište nám.</p></div>
<div class="contact-g">
<form id="contact-form"><label class="sr" for="c1">Jméno</label><input id="c1" name="jmeno" required placeholder="Jméno" autocomplete="name"><label class="sr" for="c2">E-mail</label><input id="c2" name="email" type="email" required placeholder="E-mail" autocomplete="email"><label class="sr" for="c3">Zpráva</label><textarea id="c3" name="zprava" required placeholder="Vaše zpráva"></textarea><button class="btn btn-d" type="submit">Odeslat e-mailem</button>
<div class="msg" id="contact-msg" role="status"></div></form>
<dl><dt>E-mail</dt><dd><a href="mailto:%s" style="border-bottom:1px solid var(--ink)">%s</a></dd>
<dt>Prodejce</dt><dd><span class="ph-f">[doplnit]</span></dd>
<dt>IČO</dt><dd><span class="ph-f">[doplnit]</span></dd>
<dt>Sídlo</dt><dd><span class="ph-f">[doplnit]</span></dd>
<dt>Telefon</dt><dd><span class="ph-f">[doplnit]</span></dd></dl>
</div></div>
''' % (E, E)
page("kontakt.html", "Kontakt | TIŠA", "Kontakt na TIŠA a údaje o prodejci.", contact, active="kontakt.html")

F = '<span class="ph-f">[doplnit]</span>'
terms = '''
<div class="wrap prose"><div class="page-h"><span class="eyebrow">Právní informace</span><h1>Obchodní podmínky</h1></div>
<div class="tpl"><b>Šablona.</b> Text je vzor pro e-shop s oblečením a slouží jako výchozí bod. Žlutá pole [doplnit] je nutné vyplnit údaji skutečného prodejce a celý text před spuštěním prodeje nechat zkontrolovat právníkem.</div>
<h2>1. Prodávající</h2>
<p>Prodávajícím je %(f)s, IČO: %(f)s, se sídlem %(f)s, zapsaný v %(f)s, e-mail: %(f)s, telefon: %(f)s (dále jen „prodávající“).</p>
<h2>2. Úvodní ustanovení</h2>
<p>Tyto obchodní podmínky upravují vztahy mezi prodávajícím a kupujícím při nákupu zboží přes internetový obchod %(f)s (dále jen „e-shop“) podle zákona č. 89/2012 Sb., občanský zákoník. Kupujícím je spotřebitel, tedy osoba, která mimo svou podnikatelskou činnost uzavírá smlouvu s prodávajícím.</p>
<h2>3. Objednávka a uzavření smlouvy</h2>
<p>Objednávku odešle kupující vyplněním objednávkového formuláře. Kupní smlouva vzniká potvrzením objednávky prodávajícím. Prodávající potvrzení zašle na e-mail kupujícího. Před odesláním objednávky může kupující kontrolovat a měnit zadané údaje.</p>
<h2>4. Ceny a platba</h2>
<p>Všechny ceny jsou uvedeny v českých korunách včetně DPH (%(f)s). Způsoby platby: %(f)s. Náklady na dopravu: %(f)s.</p>
<h2>5. Dodání</h2>
<p>Zboží je odesíláno dopravcem %(f)s. Předpokládaná doba dodání: %(f)s. Kupující je povinen zásilku při převzetí zkontrolovat a případné poškození oznámit dopravci a prodávajícímu.</p>
<h2>6. Odstoupení od smlouvy</h2>
<p>Spotřebitel má právo od smlouvy odstoupit bez udání důvodu do 14 dnů od převzetí zboží. K odstoupení lze použít formulář, který prodávající poskytne na požádání, nebo jiný jednoznačný projev vůle zaslaný na %(f)s. Zboží má být vráceno nepoškozené, nepoužité a v původním obalu na adresu %(f)s. Prodávající vrátí peníze do 14 dnů od odstoupení, nejdříve po obdržení zboží nebo doložení jeho odeslání. Náklady na vrácení zboží hradí %(f)s.</p>
<h2>7. Práva z vadného plnění</h2>
<p>Postup uplatnění reklamace je popsán v <a href="reklamace.html" style="text-decoration:underline">reklamačním řádu</a>.</p>
<h2>8. Ochrana osobních údajů</h2>
<p>Informace o zpracování osobních údajů podle nařízení GDPR: %(f)s. (Samostatný dokument „Zásady ochrany osobních údajů“ je potřeba doplnit.)</p>
<h2>9. Mimosoudní řešení sporů</h2>
<p>Subjektem mimosoudního řešení spotřebitelských sporů je Česká obchodní inspekce, Štěpánská 567/15, 120 00 Praha 2, www.coi.cz. Spotřebitel může využít také evropskou platformu pro řešení sporů online.</p>
<h2>10. Závěrečná ustanovení</h2>
<p>Smlouva se řídí právním řádem České republiky. Tyto obchodní podmínky nabývají účinnosti dnem %(f)s.</p></div>
''' % dict(f=F)
page("obchodni-podminky.html", "Obchodní podmínky | TIŠA", "Šablona obchodních podmínek e-shopu TIŠA.", terms)
compl = '''
<div class="wrap prose"><div class="page-h"><span class="eyebrow">Právní informace</span><h1>Reklamace a vrácení</h1></div>
<div class="tpl"><b>Šablona.</b> Text je vzor reklamačního řádu. Pole [doplnit] je nutné vyplnit údaji skutečného prodejce a text nechat zkontrolovat právníkem.</div>
<h2>1. Odpovědnost za vady</h2>
<p>Prodávající odpovídá kupujícímu, že zboží při převzetí nemá vady. Zejména odpovídá za to, že zboží odpovídá popisu, je vhodné k účelu, ke kterému se obvykle používá, a že je v odpovídajícím množství, jakosti a provedení. Záruční doba pro spotřebitele je 24 měsíců od převzetí zboží.</p>
<h2>2. Jak reklamaci uplatnit</h2>
<ol><li>Napište nám na %(f)s nebo zašlete zboží na adresu %(f)s.</li><li>Uveďte číslo objednávky, popis vady a požadovaný způsob vyřízení (oprava, výměna, sleva, vrácení peněz).</li><li>Přiložte fotografie vady, pokud je to možné.</li></ol>
<p>Prodávající potvrdí přijetí reklamace a reklamaci vyřídí do 30 dnů od jejího uplatnění, pokud se nedohodnou jinak.</p>
<h2>3. Co reklamace nepokrývá</h2>
<p>Záruka se nevztahuje na běžné opotřebení, poškození nesprávnou údržbou (např. praní v rozporu s pokyny na štítku) a mechanické poškození způsobené kupujícím.</p>
<h2>4. Vrácení zboží do 14 dnů</h2>
<p>Zboží lze vrátit do 14 dnů od převzetí bez udání důvodu. Zboží musí být nenošené, s původními štítky a v původním obalu. Adresa pro vrácení: %(f)s. Peníze vracíme stejným způsobem, jakým byla platba přijata: %(f)s.</p>
<h2>5. Kontakt pro reklamace</h2>
<p>E-mail: %(f)s, telefon: %(f)s.</p></div>
''' % dict(f=F)
page("reklamace.html", "Reklamace a vrácení | TIŠA", "Šablona reklamačního řádu e-shopu TIŠA.", compl)

# 404
page("404.html", "Stránka nenalezena | TIŠA", "Stránka nenalezena.", '<div class="wrap empty" style="padding:120px var(--pad)"><span class="eyebrow">404</span><h1 style="margin:14px 0 22px">Tuto stránku jsme nenašli</h1><a class="btn btn-d" href="index.html">Zpět na úvod</a></div>')

open(os.path.join(ROOT, "favicon.svg"), "w", encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#161412"/><text x="32" y="44" text-anchor="middle" font-family="Georgia,serif" font-size="38" fill="#f6f2ea">T</text></svg>')
open(os.path.join(ROOT, "logo.svg"), "w", encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 150 40"><text x="75" y="31" text-anchor="middle" font-family="Cormorant Garamond,Georgia,serif" font-size="34" letter-spacing="9" fill="#161412">TIŠA</text></svg>')
print("ok", len(P))
