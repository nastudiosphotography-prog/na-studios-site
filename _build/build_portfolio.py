#!/usr/bin/env python3
"""Builds NA Studios /portfolio/ page.
Usage: python3 build_portfolio.py <site_dir>
Images: <site>/portfolio/img/NNN-<slug>.webp (+ -800.webp), dims in _build/portfolio_dims.json
Order, categories and alt text: _build/portfolio_data.py
"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_blog import head, header, footer, esc, DOMAIN
from portfolio_data import IMAGES

SITE = sys.argv[1]
URL = f"{DOMAIN}/portfolio/"
DIMS = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "portfolio_dims.json")))

def slugify(s, n=6):
    w = re.sub(r"[^a-z0-9 ]", "", s.lower()).split()
    stop = {"a","an","the","and","of","in","on","at","as","by","with","his","her","their","from","to","into","is","its"}
    return "-".join([x for x in w if x not in stop][:n])

CATS = [("all", "All"), ("portraits", "Portraits"), ("ceremony", "Ceremonies"), ("celebration", "Celebrations"), ("details", "Details &amp; getting ready")]

CSS = """
.pf-hero{background:var(--ink);color:var(--paper);padding:10rem 0 3.2rem}
.pf-hero h1{font-size:clamp(2.8rem,6vw,5rem);margin:.4rem 0 1.2rem}
.pf-hero p{max-width:62ch;opacity:.85}
.pf-hero .crumbs{color:var(--paper)}
.pf{padding:clamp(2rem,4vw,3rem) 0 clamp(4rem,8vw,6rem)}
.filters{display:flex;flex-wrap:wrap;gap:.5rem;margin:0 0 1.8rem}
.filters button{font:600 .68rem/1 var(--sans);letter-spacing:.18em;text-transform:uppercase;background:none;border:1px solid var(--line);color:var(--ink);padding:.85rem 1.1rem;cursor:pointer;transition:background .2s,color .2s,border-color .2s}
.filters button:hover{border-color:var(--ink)}
.filters button[aria-pressed=true]{background:var(--ink);color:var(--paper);border-color:var(--ink)}
.grid{columns:3 340px;column-gap:12px}
.grid figure{margin:0 0 12px;break-inside:avoid;position:relative;background:var(--paper-2)}
.grid figure[hidden]{display:none}
.grid button{display:block;width:100%;padding:0;border:0;background:none;cursor:zoom-in}
.grid img{width:100%;height:auto;transition:opacity .3s}
.grid button:hover img{opacity:.9}
.grid button:focus-visible{outline:2px solid var(--gold-deep);outline-offset:2px}
.pf-intro{max-width:70ch;color:#3b342e;margin-bottom:2rem}
.pf-intro a,.stories a{color:var(--gold-deep);text-underline-offset:3px}
.stories{background:var(--paper-2);padding:clamp(3.5rem,7vw,5.5rem) 0}
.lb{border:0;padding:0;margin:0;width:100vw;height:100vh;max-width:none;max-height:none;background:rgba(13,11,10,.96);color:var(--paper)}
.lb::backdrop{background:rgba(13,11,10,.96)}
.lb[open]{display:grid;grid-template-rows:1fr auto;place-items:center}
.lb img{max-width:min(94vw,1600px);max-height:calc(100vh - 7rem);width:auto;height:auto;object-fit:contain}
.lb p{font-size:.85rem;opacity:.75;margin:.8rem 1rem 1.2rem;text-align:center;max-width:70ch}
.lb .x,.lb .pv,.lb .nx{position:fixed;background:none;border:0;color:var(--paper);font:300 2.4rem/1 var(--sans);cursor:pointer;padding:1rem;opacity:.8}
.lb .x{top:.4rem;right:.6rem}.lb .pv{left:.2rem;top:50%;transform:translateY(-50%)}.lb .nx{right:.2rem;top:50%;transform:translateY(-50%)}
.lb button:hover{opacity:1}
@media(max-width:560px){.filters button{padding:.75rem .8rem;letter-spacing:.12em}.lb .pv,.lb .nx{top:auto;bottom:.2rem;transform:none}}
"""

def build():
    items = []
    for i, (key, cat, alt) in enumerate(IMAGES, 1):
        d = DIMS[key]
        name = f"{i:03d}-{slugify(alt)}"
        items.append(dict(key=key, cat=cat, alt=alt, name=name, w=d["w"], h=d["h"]))
    hero = items[0]

    figs = []
    for i, m in enumerate(items):
        lazy = 'fetchpriority="high"' if i < 3 else 'loading="lazy"'
        figs.append(
            f'<figure data-cat="{m["cat"]}"><button type="button" data-i="{i}" aria-label="View larger: {esc(m["alt"])}">'
            f'<img src="img/{m["name"]}-800.webp" srcset="img/{m["name"]}-800.webp 800w, img/{m["name"]}.webp {m["w"]}w" '
            f'sizes="(max-width:700px) 100vw, (max-width:1100px) 50vw, 410px" width="{m["w"]}" height="{m["h"]}" {lazy} decoding="async" '
            f'alt="{esc(m["alt"])}"></button></figure>')
    filters = "".join(f'<button type="button" data-f="{c}" aria-pressed="{"true" if c == "all" else "false"}">{label}</button>' for c, label in CATS)
    lb_data = json.dumps([[f"img/{m['name']}.webp", m["alt"]] for m in items], ensure_ascii=False)

    title = "Wedding Photography Portfolio | Burlington, Oakville &amp; GTA | NA Studios".replace("&amp;", "&")
    desc = "The NA Studios wedding photography portfolio: portraits, ceremonies, receptions and details from real weddings in Burlington, Oakville, Niagara and the GTA."
    schema = {"@context": "https://schema.org", "@graph": [
        {"@type": ["CollectionPage", "ImageGallery"], "@id": URL, "url": URL, "name": "NA Studios Wedding Photography Portfolio",
         "description": desc, "inLanguage": "en-CA", "isPartOf": {"@id": DOMAIN + "/#website"},
         "about": {"@id": DOMAIN + "/#business"}, "primaryImageOfPage": {"@id": URL + "#img1"},
         "associatedMedia": [{"@type": "ImageObject", "@id": f"{URL}#img{i+1}", "contentUrl": f"{URL}img/{m['name']}.webp",
                              "thumbnailUrl": f"{URL}img/{m['name']}-800.webp", "caption": m["alt"], "width": m["w"], "height": m["h"],
                              "creator": {"@type": "Organization", "name": "NA Studios"}, "copyrightHolder": {"@type": "Organization", "name": "NA Studios"},
                              "creditText": "NA Studios"} for i, m in enumerate(items)]},
        {"@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
            {"@type": "ListItem", "position": 2, "name": "Portfolio", "item": URL}]}]}

    page = head(title, desc, URL, f"{URL}img/{hero['name']}.webp", schema, CSS).replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">') + f"""
<body>
<a class="skip" href="#main">Skip to content</a>
{header()}
<main id="main">
<section class="pf-hero" aria-labelledby="page-title">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Portfolio</li></ol></nav>
    <p class="eyebrow" style="color:#b0916a">Selected work · NA Studios</p>
    <h1 id="page-title">Wedding photography <em>portfolio</em></h1>
    <p>A collection of favourite frames from real weddings we’ve photographed across Burlington, Oakville, Niagara, Mississauga, Toronto and the GTA. Vineyard ceremonies, lakefront portraits, packed dance floors and the quiet moments in between.</p>
  </div>
</section>

<section class="pf" aria-label="Portfolio gallery">
  <div class="wrap">
    <p class="pf-intro">Every image here was taken at a real wedding, not a styled shoot. Use the filters to browse by part of the day, or tap any photo to see it larger. For full galleries from start to finish, see our <a href="/featured-weddings/">featured weddings</a>.</p>
    <div class="filters" role="group" aria-label="Filter photos">{filters}</div>
    <div class="grid" id="grid">
{chr(10).join(figs)}
    </div>
  </div>
</section>

<section class="stories" aria-labelledby="stories-title">
  <div class="read">
    <p class="eyebrow">See the whole day</p>
    <h2 id="stories-title">Full wedding <em>stories</em></h2>
    <p>A portfolio shows the highlights. Our featured weddings show how a whole day comes together, from getting ready to the last dance, with photo tips for each venue:</p>
    <ul>
      <li><a href="/featured-weddings/vieni-estates-wedding-niagara-claire-raf/">Claire &amp; Raf at Vieni Estates, Niagara</a></li>
      <li><a href="/featured-weddings/credit-valley-golf-club-wedding-mississauga-tomson-caitlin/">Tomson &amp; Caitlin at Credit Valley Golf Club, Mississauga</a></li>
      <li><a href="/featured-weddings/paletta-mansion-wedding-burlington-shady-christine/">Shady &amp; Christine at Paletta Mansion, Burlington</a></li>
    </ul>
  </div>
</section>

<section class="cta" aria-labelledby="cta-title">
  <img src="img/{items[17]['name']}-800.webp" alt="" width="800" loading="lazy">
  <div class="wrap">
    <p class="eyebrow" style="color:#b0916a">Now booking 2026 · 2027</p>
    <h2 id="cta-title">Like what you <em>see</em>?</h2>
    <p>Tell us your date and venue and we’ll reply with availability and a full collections guide.</p>
    <a class="btn btn-light" href="/#contact">Check your date &rarr;</a>
  </div>
</section>

<nav class="related wrap" aria-label="More">
  <p class="eyebrow">Keep exploring</p>
  <ul>
    <li><a href="/featured-weddings/">Featured weddings</a></li>
    <li><a href="/burlington-wedding-photographer/">Burlington wedding photographer</a></li>
    <li><a href="/oakville-wedding-photographer/">Oakville wedding photographer</a></li>
    <li><a href="/niagara-wedding-photographer/">Niagara wedding photographer</a></li>
    <li><a href="/mississauga-wedding-photographer/">Mississauga wedding photographer</a></li>
    <li><a href="/toronto-wedding-photographer/">Toronto wedding photographer</a></li>
  </ul>
</nav>
</main>
{footer()}
<dialog class="lb" id="lb" aria-label="Photo viewer">
  <img id="lbimg" alt="">
  <p id="lbcap"></p>
  <button type="button" class="x" aria-label="Close">&times;</button>
  <button type="button" class="pv" aria-label="Previous photo">&lsaquo;</button>
  <button type="button" class="nx" aria-label="Next photo">&rsaquo;</button>
</dialog>
<script>
(function(){{
  var P={lb_data};
  var grid=document.getElementById('grid'),figs=[].slice.call(grid.querySelectorAll('figure'));
  var btns=[].slice.call(document.querySelectorAll('.filters button'));
  btns.forEach(function(b){{b.addEventListener('click',function(){{
    var f=b.getAttribute('data-f');
    btns.forEach(function(x){{x.setAttribute('aria-pressed',x===b?'true':'false')}});
    figs.forEach(function(fg){{fg.hidden=!(f==='all'||fg.getAttribute('data-cat')===f)}});
  }})}});
  var lb=document.getElementById('lb'),im=document.getElementById('lbimg'),cap=document.getElementById('lbcap'),cur=0;
  if(!lb.showModal){{return}}
  function vis(){{return figs.filter(function(f){{return !f.hidden}}).map(function(f){{return +f.querySelector('button').getAttribute('data-i')}})}}
  function show(i){{cur=i;im.src=P[i][0];im.alt=P[i][1];cap.textContent=P[i][1]}}
  function step(d){{var v=vis(),k=v.indexOf(cur);show(v[(k+d+v.length)%v.length])}}
  grid.addEventListener('click',function(e){{var b=e.target.closest('button[data-i]');if(!b)return;show(+b.getAttribute('data-i'));lb.showModal()}});
  lb.querySelector('.x').addEventListener('click',function(){{lb.close()}});
  lb.querySelector('.pv').addEventListener('click',function(){{step(-1)}});
  lb.querySelector('.nx').addEventListener('click',function(){{step(1)}});
  lb.addEventListener('click',function(e){{if(e.target===lb)lb.close()}});
  lb.addEventListener('keydown',function(e){{if(e.key==='ArrowLeft')step(-1);if(e.key==='ArrowRight')step(1)}});
  var sx=null;lb.addEventListener('touchstart',function(e){{sx=e.touches[0].clientX}},{{passive:true}});
  lb.addEventListener('touchend',function(e){{if(sx===null)return;var dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>50)step(dx<0?1:-1);sx=null}});
}})();
</script>
</body>
</html>
"""
    d = os.path.join(SITE, "portfolio")
    os.makedirs(os.path.join(d, "img"), exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(page)
    return items

if __name__ == "__main__":
    items = build()
    json.dump([[m["key"], m["name"]] for m in items], open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "portfolio_files.json"), "w"), indent=0)
    print("built portfolio:", len(items), "images")
