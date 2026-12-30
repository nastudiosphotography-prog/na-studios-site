#!/usr/bin/env python3
"""Builds NA Studios 'Featured Weddings' blog: index + one page per post.
Usage: python3 build_blog.py <site_dir>
Posts live in POSTS below (newest can go anywhere; index sorts by "published").
Each post needs its images in <site>/featured-weddings/<slug>/img/ (WebP, NAME.webp + NAME-800.webp)
and a meta JSON next to this script: [{"n":orig#, "file":NAME, "w":W, "h":H, "orient":"l"|"p"}, ...] in display order.
Captions list must match meta order. Chapters reference images by 1-based position.
"""
import json, os, sys, html

SITE = sys.argv[1]
DOMAIN = "https://www.nastudiosphotography.ca"
GTAG = """<!-- Google tag (Google Analytics) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-T9QTSDNK"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){dataLayer.push(arguments);}
  gtag('js', new Date());
</script>"""

BLOG_CSS = """
.post-hero{min-height:88svh}
.meta-strip{display:flex;flex-wrap:wrap;gap:.4rem 1.6rem;font:500 .74rem/1.4 var(--sans);letter-spacing:.14em;text-transform:uppercase;opacity:.85;margin-top:1.4rem}
.facts{background:var(--paper-2);padding:clamp(2.2rem,4vw,3.2rem) 0}
.facts dl{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:1.4rem;margin:0 auto}
.facts dt{font:600 .64rem/1.4 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--gold-deep);margin-bottom:.4rem}
.facts dd{margin:0;font:400 1.3rem/1.2 var(--serif)}
.story{padding:clamp(3.5rem,8vw,6rem) 0}
.story .read p{font-size:1.08rem}
.chapter{margin-top:clamp(3.5rem,7vw,5.5rem)}
.chapter:first-child{margin-top:0}
.gal{width:min(1240px,100% - 2rem);margin:2.4rem auto 0;display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.gal figure{margin:0}
.gal figure.wide{grid-column:1/-1}
.gal img{width:100%;height:auto;background:var(--paper-2)}
.gal figcaption{font-size:.82rem;color:var(--muted);padding:.55rem .1rem 0}
.toc{border:1px solid var(--line);padding:1.4rem 1.6rem;margin:2rem 0 0}
.toc p{font:600 .66rem/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--gold-deep);margin-bottom:.9rem}
.toc ol{margin:0;padding-left:1.2rem;display:grid;gap:.35rem}
.toc a{text-decoration:none;color:var(--ink)}
.toc a:hover{color:var(--gold-deep)}
.byline{display:flex;gap:1rem;align-items:center;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:1rem 0;margin:2.2rem 0 0;font-size:.9rem;color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(320px,1fr));gap:1.6rem}
.card{text-decoration:none;display:block;background:#fff0}
.card .ci{overflow:hidden;aspect-ratio:4/3;background:var(--paper-2)}
.card img{width:100%;height:100%;object-fit:cover;transition:transform 1s cubic-bezier(.2,.7,.2,1)}
.card:hover img{transform:scale(1.04)}
.card .k{font:600 .66rem/1.4 var(--sans);letter-spacing:.18em;text-transform:uppercase;color:var(--gold-deep);margin:1rem 0 .4rem}
.card h2{font-size:1.9rem;margin:0 0 .5rem}
.card p{color:var(--muted);font-size:.95rem;margin:0}
.idx-hero{background:var(--ink);color:var(--paper);padding:10rem 0 4rem}
.idx-hero h1{font-size:clamp(2.8rem,6vw,5rem);margin:.4rem 0 1.2rem}
.idx-hero p{max-width:60ch;opacity:.85}
@media(max-width:900px){.facts dl{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.gal{grid-template-columns:1fr}.facts dl{grid-template-columns:1fr}}
"""

def esc(s): return html.escape(s, quote=True)

def header():
    return """<header class="site-header">
  <nav class="wrap nav" aria-label="Main">
    <a class="logo" href="/" aria-label="NA Studios home"><span class="logo-mark">NA</span><span class="logo-sub">Studios</span></a>
    <ul>
      <li><a href="/portfolio/">Portfolio</a></li>
      <li><a href="/featured-weddings/">Featured Weddings</a></li>
      <li><a href="/#collections">Collections</a></li>
      <li><a href="/#faq">FAQ</a></li>
    </ul>
    <a class="btn btn-light" href="/#contact">Check your date</a>
  </nav>
</header>"""

def footer():
    return """<footer>
  <div class="wrap foot">
    <div>
      <a class="logo" href="/"><span class="logo-mark">NA</span><span class="logo-sub">Studios</span></a>
      <address>NA Studios · 114 Fair St, Hamilton, ON L9K 0A8<br><a href="mailto:amernabulsiphoto@gmail.com">amernabulsiphoto@gmail.com</a></address>
    </div>
    <p><a href="/portfolio/">Portfolio</a> · <a href="/featured-weddings/">Featured Weddings</a> · <a href="/burlington-wedding-photographer/">Burlington</a> · <a href="/oakville-wedding-photographer/">Oakville</a> · <a href="/niagara-wedding-photographer/">Niagara</a> · <a href="/toronto-wedding-photographer/">Toronto</a><br>&copy; 2026 NA Studios</p>
  </div>
</footer>"""

def head(title, desc, url, image, schema, extra_css=""):
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
{GTAG}
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#14110f">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="96x96" href="/favicon-96x96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/android-chrome-192x192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<meta property="og:type" content="article">
<meta property="og:site_name" content="NA Studios">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{image}">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Cormorant:ital,wght@0,400;0,500;1,400&family=Manrope:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<style>{BLOG_CSS}{extra_css}</style>
<script type="application/ld+json">
{json.dumps(schema, ensure_ascii=False, indent=1)}
</script>
</head>"""

# ---------------------------------------------------------------- POSTS
POSTS = [
{
 "slug": "paletta-mansion-wedding-burlington-shady-christine",
 "meta": "paletta_meta.json",
 "address": "4250 Lakeshore Rd, Burlington",
 "ceremony": "Outdoor, overlooking Lake Ontario",
 "intro": "Shady and Christine’s summer wedding at Paletta Mansion is everything we love about this Burlington landmark: a 1930s stone estate, gardens that feel miles from the city, and Lake Ontario stretching out past the ceremony lawn. Here is how the day unfolded, plus our photographer’s guide to getting the most out of a Paletta Mansion wedding.",
 "guide_toc": [("photo-guide", "Paletta Mansion wedding photo guide"), ("planning", "Planning a Paletta Mansion wedding")],
 "cta_img": 29,
 "keywords": "Paletta Mansion wedding, Paletta Mansion wedding photos, Burlington wedding photographer, Lake Ontario wedding, Burlington lakefront wedding",
 "title": "Paletta Mansion Wedding in Burlington | Shady & Christine | NA Studios",
 "h1": "Shady &amp; Christine’s <em>Paletta Mansion</em> wedding in Burlington",
 "desc": "A summer Paletta Mansion wedding on the Burlington lakefront: getting ready in the 1930s estate, a ceremony overlooking Lake Ontario, and a sunset sparkler exit.",
 "card": "A summer lakefront wedding at Burlington’s 1930s stone estate, from the bridal suite to a sparkler send-off.",
 "couple": "Shady & Christine",
 "venue": "Paletta Mansion",
 "city": "Burlington",
 "city_page": "/burlington-wedding-photographer/",
 "date_iso": "2024-07-20",
 "date_h": "July 20, 2024",
 "published": "2026-11-30",
 "season": "Summer",
 "hero": 1,  # index into images (1-based, by order of processing)
 "venue_place": {"@type": "Place", "name": "Paletta Mansion",
   "address": {"@type": "PostalAddress", "streetAddress": "4250 Lakeshore Rd", "addressLocality": "Burlington", "addressRegion": "ON", "postalCode": "L7L 1A6", "addressCountry": "CA"},
   "geo": {"@type": "GeoCoordinates", "latitude": 43.3538, "longitude": -79.7539}},
 # captions / alt text, in processing order
 "captions": [
  "Shady and Christine share a kiss after their ceremony with Lake Ontario behind them at Paletta Mansion",
  "The limestone façade and red front door of Paletta Mansion in Burlington on the wedding morning",
  "Christine’s lace wedding gown hanging in the window of the Paletta Mansion bridal suite",
  "Bridal details flat lay with gold heels, rings, perfume and the wedding invitation",
  "Bridesmaids in matching sage outfits celebrating in the pink Paletta Mansion bridal suite",
  "The bride’s lace mermaid gown and cathedral train spread across the bridal suite floor",
  "Bridal portrait in the window light of the Paletta Mansion bridal suite",
  "Groom portrait in a black tuxedo and gold bow tie inside the mansion’s wood-panelled room",
  "The groom and groomsmen laughing in the mansion’s wood-panelled library",
  "The bride stepping out of the front door of Paletta Mansion",
  "An emotional embrace during the couple’s first look in the Paletta Mansion gardens",
  "The groom’s reaction during the first look in the gardens",
  "Couple portrait at the stone balustrade on the Paletta Mansion terrace",
  "The full wedding party in emerald and black on the garden path at Paletta Mansion",
  "Bridesmaids in emerald satin gowns with white rose bouquets",
  "Couple portrait among the ferns in the wooded gardens of the estate",
  "Portrait on the stone staircase in the Paletta Mansion gardens",
  "Indoor portrait by the grand staircase inside Paletta Mansion",
  "Guests gathering on the mansion’s columned verandah before the ceremony",
  "The bride walking down the aisle toward the lakefront ceremony",
  "Outdoor wedding ceremony on the lawn overlooking Lake Ontario at Paletta Mansion",
  "Wide view of the ceremony with guests and the stone mansion behind the couple",
  "Laughter during the vows at the lakefront ceremony",
  "The newlyweds celebrating as they walk back up the aisle",
  "Reception room set for dinner inside Paletta Mansion",
  "Wedding menu and emerald napkin at the reception place setting",
  "Couple portrait framed by purple flowers in the estate gardens",
  "The couple raising a toast at their sweetheart table",
  "Sunset silhouette of the couple on the Lake Ontario shoreline at Paletta Lakefront Park",
  "First dance in the mansion’s reception room surrounded by guests",
  "A dramatic dip to end the first dance",
  "Sparkler send-off outside Paletta Mansion at the end of the night",
 ],
 # chapters: (id, heading, html body, [image numbers])
 "chapters": [
  ("venue", "Why couples choose Paletta Mansion",
   """<p>Paletta Mansion sits on 14 acres of lakefront parkland at 4250 Lakeshore Road in Burlington’s Shoreacres neighbourhood. The house was built around 1930 by Edythe Merriam MacKay, the daughter of Cyrus Birge, from local limestone, and it was saved from possible demolition and restored in 2000 with support from the Paletta family, whose name it now carries.</p>
<p>For a wedding, that history adds up to something rare in the GTA: an 11,000-square-foot stone estate with original hardwood floors and fireplaces, formal gardens, a wooded Carolinian ravine and an open lawn that runs straight down to Lake Ontario. You can get ready, get married, take portraits and celebrate without ever getting in a car. That is exactly what Shady and Christine did.</p>""",
   [2]),
  ("getting-ready", "Getting ready inside the mansion",
   """<p>The day started in the mansion’s bridal suite, a soft pink room with tall windows and gauzy curtains. That kind of light is a photographer’s dream: it wraps around the dress, the details and every face in the room. Christine’s lace mermaid gown hung in the window while her bridesmaids, in matching sage loungewear, celebrated around her.</p>
<p>Downstairs, Shady and his groomsmen got ready in one of the mansion’s dark, wood-panelled rooms. The contrast between the two spaces (bright and airy upstairs, moody and warm downstairs) gives the gallery a natural rhythm that we always plan for at Paletta.</p>""",
   [3, 4, 5, 6, 7, 8, 9]),
  ("first-look", "A first look in the gardens",
   """<p>Christine stepped out of the front door of the mansion and into the gardens for a private first look. Doing a first look at Paletta Mansion is one of our favourite recommendations: the paths around the house are quiet, shaded and close by, so you get honest emotion without an audience and still have time for family photos before the ceremony.</p>""",
   [10, 11, 12]),
  ("portraits", "Portraits around the estate",
   """<p>Paletta gives you several completely different looks within a few minutes’ walk. We moved from the stone balustrade on the terrace to the garden path for the wedding party, then into the ferns and stone steps of the wooded garden. The bridesmaids’ emerald satin and the groomsmen’s black tuxedos looked incredible against all that greenery.</p>
<p>We finished inside by the mansion’s staircase, which is the perfect backup if the weather turns, and the reason we always tell Paletta couples not to worry about rain.</p>""",
   [13, 14, 15, 16, 17, 18]),
  ("ceremony", "A lakefront ceremony overlooking Lake Ontario",
   """<p>Guests gathered on the columned verandah before the ceremony moved out to the lawn above the lake. With the water behind the couple and the stone mansion behind the guests, every angle of a Paletta ceremony tells you exactly where you are.</p>
<p>The vows were full of laughter, and the walk back up the aisle was pure celebration. Midsummer sun can be harsh by the water, so we positioned ourselves to keep faces evenly lit and used the lake as a bright, clean background.</p>""",
   [19, 20, 21, 22, 23, 1, 24]),
  ("reception", "An intimate reception inside the 1930s estate",
   """<p>Dinner was served inside the mansion, where the reception rooms keep things warm and close. Emerald napkins tied back to the wedding party’s colours. Between courses we slipped out to the gardens for a few more portraits among the flowers before toasts at the sweetheart table.</p>""",
   [25, 26, 27, 28]),
  ("sunset", "Sunset on the shoreline and a sparkler send-off",
   """<p>One of the biggest advantages of Paletta Mansion is that sunset happens right on the property. A short walk takes you down to the rocky shoreline of Lake Ontario, and we stepped away from the party for a few minutes to catch the couple in silhouette against the evening sky.</p>
<p>Back inside, the first dance ended with a dramatic dip, the dance floor filled up, and the night closed with a sparkler exit outside the mansion.</p>""",
   [29, 30, 31, 32]),
 ],
 "guide": """<h2 id="photo-guide">Paletta Mansion wedding photo guide</h2>
<p>These are the spots and timing we plan around when photographing a Paletta Mansion wedding:</p>
<ul class="ticks">
<li><strong>Front entrance:</strong> the limestone façade, arched window and red door. Best in the morning before the sun swings overhead.</li>
<li><strong>Bridal suite:</strong> soft window light for the dress, details and getting-ready moments.</li>
<li><strong>Terrace and balustrade:</strong> classic estate portraits with the lawn and lake behind you.</li>
<li><strong>Wooded garden and stone steps:</strong> shaded, green and private. Our go-to on bright midday summer dates.</li>
<li><strong>Lakefront lawn:</strong> where most outdoor ceremonies take place, with Lake Ontario as the backdrop.</li>
<li><strong>Shoreline:</strong> a short walk for sunset and silhouette portraits during the reception.</li>
<li><strong>Interior staircase:</strong> the best rain plan on the property.</li>
</ul>
<p>Timeline tip: in July the sun sets close to 9 p.m. in Burlington, so plan to step away from dinner for about 15 minutes for golden-hour and sunset photos by the water.</p>
<h2 id="planning">Planning a Paletta Mansion wedding</h2>
<p>Paletta suits small-to-mid-size weddings. Venue listings put reception capacity at around 130 guests, with fewer for a seated dinner, so it works best for couples who want an intimate, elegant day rather than a large banquet. Wedding packages typically include exclusive use of the mansion, preferred use of Paletta Lakefront Park during your event, and a bridal suite. Confirm current packages and capacity directly with the venue.</p>
<p>If you are planning a wedding here, see our <a href="/burlington-wedding-photographer/">Burlington wedding photography guide</a> for more photo locations and permit tips across the city, including Royal Botanical Gardens and Spencer Smith Park.</p>""",
 "faq": [
  ("Where is Paletta Mansion?",
   "Paletta Mansion is at 4250 Lakeshore Road in Burlington, Ontario, on a 14-acre lakefront property in the Shoreacres neighbourhood, overlooking Lake Ontario."),
  ("How many guests can Paletta Mansion hold for a wedding?",
   "Venue listings put Paletta Mansion's reception capacity at around 130 guests, with a smaller number for a seated dinner. Check current capacity with the venue when you book."),
  ("Can you have an outdoor wedding ceremony at Paletta Mansion?",
   "Yes. Many couples hold their ceremony outdoors on the lawn overlooking Lake Ontario, with the mansion's verandah and interior available as a rain plan."),
  ("What are the best photo spots at Paletta Mansion?",
   "The limestone front entrance, the bridal suite windows, the terrace balustrade, the wooded garden and stone steps, the lakefront lawn and the shoreline for sunset are the most popular spots."),
  ("When is the best time for wedding photos at Paletta Mansion?",
   "Morning light suits the front of the mansion, the wooded garden works well at midday, and the hour before sunset is best by the lake. In midsummer that is roughly 8 to 9 p.m."),
  ("Who photographed this Paletta Mansion wedding?",
   "This wedding was photographed by NA Studios, led by Amer Nabulsi, a wedding photographer serving Burlington, Oakville, Niagara and the GTA."),
 ],
},
{
 "slug": "vieni-estates-wedding-niagara-claire-raf",
 "meta": "vieni_meta.json",
 "address": "4553 Fly Rd, Beamsville (Lincoln)",
 "ceremony": "Outdoor, beside the pond",
 "intro": "Claire and Raf’s late-summer wedding at Vieni Estates had everything couples come to Niagara wine country for: vineyard rows on every side, a pondside ceremony under a wooden pergola, and a reception inside a restored post-and-beam barn. Here is how their day unfolded, plus our photographer’s guide to getting the most out of a Vieni Estates wedding in Beamsville.",
 "guide_toc": [("photo-guide", "Vieni Estates wedding photo guide"), ("planning", "Planning a Vieni Estates wedding")],
 "cta_img": 29,
 "keywords": "Vieni Estates wedding, Vieni Estates wedding photos, Legacy Hall Vieni Estates, Beamsville winery wedding, Niagara winery wedding photographer, Niagara vineyard wedding",
 "title": "Vieni Estates Wedding in Niagara | Claire & Raf | NA Studios",
 "h1": "Claire &amp; Raf’s <em>Vieni Estates</em> winery wedding in Niagara",
 "desc": "A late-summer Vieni Estates winery wedding in Beamsville: a pondside ceremony under a pergola, vineyard portraits and a reception in the restored Legacy Hall barn.",
 "card": "A Niagara winery wedding with a pondside ceremony, portraits in the vines and a party in a restored post-and-beam barn.",
 "couple": "Claire & Raf",
 "venue": "Vieni Estates",
 "city": "Beamsville",
 "city_page": "/niagara-wedding-photographer/",
 "date_iso": "2024-09-20",
 "date_h": "September 20, 2024",
 "published": "2026-12-02",
 "season": "Late summer",
 "hero": 1,
 "venue_place": {"@type": "Place", "name": "Vieni Estates",
   "address": {"@type": "PostalAddress", "streetAddress": "4553 Fly Road", "addressLocality": "Beamsville", "addressRegion": "ON", "addressCountry": "CA"}},
 "captions": [
  "Claire and Raf kiss under the wooden pergola beside the pond at their Vieni Estates wedding ceremony",
  "The driveway and white estate buildings at Vieni Estates in Beamsville on the wedding day",
  "The Vieni Wine & Spirits sign at the entrance to the Niagara estate",
  "The wood-panelled wine shop at Vieni Estates lined with bottles",
  "The wedding dress hanging beneath a skylight on the wedding morning",
  "Bridal details with the invitation, rings, heels and a dried-flower bouquet",
  "Bridesmaids in white robes raising a toast with their feet in the pool",
  "The bride in heart-shaped sunglasses enjoying a drink poolside",
  "Groom portrait in a navy suit adjusting his cufflinks against a barn-board wall",
  "The groom and groomsmen in navy suits and sunglasses",
  "Bridesmaids in green gowns helping the bride into her dress",
  "The lace train of the wedding gown spread across a hardwood floor",
  "The first look outside a grey barn-board building at Vieni Estates",
  "The groom’s smile as he turns around during the first look",
  "Black-and-white embrace after the first look",
  "The full wedding party in navy and green in front of the estate’s iron gates",
  "The wedding party laughing together at Vieni Estates",
  "Couple portrait between the vineyard rows at Vieni Estates",
  "The couple in front of red barn doors with white cross-bracing",
  "Playful portrait at the concrete tasting bar with Vieni wines on display",
  "A kiss in the barrel cellar lit in blue",
  "Wide view of the outdoor ceremony with guests on white chairs and vineyards beyond",
  "The bride being escorted down the grass aisle",
  "The couple and officiant under the pergola with the pond and wine barrels behind them",
  "The ring exchange during the pondside ceremony",
  "The newlyweds walking back up the aisle after the ceremony",
  "Round tables set for dinner under the timber trusses of the Legacy Hall",
  "Pillar candles glowing in the brick fireplace at the reception",
  "The couple on a pink velvet sofa in the vineyard",
  "Aerial view of the couple between the vineyard rows",
  "The couple’s grand entrance into the Legacy Hall",
  "A dip at the end of the first dance in black and white",
  "Guests gathered for a big group photo inside the barn",
  "The dance floor under coloured lights at the end of the night",
 ],
 "chapters": [
  ("venue", "Why couples choose Vieni Estates",
   """<p>Vieni Estates sits on a 240-acre property on the Vinemount Ridge, on the edge of the Niagara Escarpment at 4553 Fly Road in Beamsville, in the Town of Lincoln. The estate’s name means “come” in Italian, and the winery says it was named one of the top ten wineries in Canada at the 2024 National Wine Awards of Canada.</p>
<p>For weddings, the heart of the property is the Legacy Hall: according to the venue, a barn more than 170 years old that was relocated to the estate, then restored and modernized, with original wood, chandeliers and a concrete bar. Add vineyard rows, several ponds and both indoor and outdoor ceremony options, and you can get married, take portraits and celebrate without leaving the estate. That is exactly what Claire and Raf did.</p>""",
   [2, 3, 4]),
  ("getting-ready", "A relaxed, sunny morning",
   """<p>The morning started slowly, which is always a good sign. Claire’s dress hung under a skylight while her details waited on the table: the invitation, rings, heels and a dried-flower bouquet with pampas and wheat tones that set the palette for the whole day.</p>
<p>Before hair and gowns, the bridesmaids slipped into white robes and sat with their feet in the pool, drinks in hand, while Claire relaxed poolside in heart-shaped sunglasses. Raf and his groomsmen got ready in navy suits, and the barn-board walls made a clean, textured backdrop for his portraits.</p>
<p>Then it was time for the gown. The bridesmaids, in mismatched shades of green, helped Claire into her dress, and we finished with the lace train spread across the hardwood floor.</p>""",
   [5, 6, 7, 8, 9, 10, 11, 12]),
  ("first-look", "A first look before the ceremony",
   """<p>Claire and Raf chose a first look, and we set it up outside one of the estate’s grey barn-board buildings, where the light is soft and even and nobody walks through the frame. Raf’s reaction when he turned around says it all. A first look also frees up time before the ceremony, which matters at a winery where you will want time in the vines.</p>""",
   [13, 14, 15]),
  ("portraits", "Portraits in the vines, the barn and the cellar",
   """<p>Vieni gives you a remarkable range of looks within a few minutes’ walk. We started with the full wedding party in front of the iron gates, navy suits next to green gowns, then let everyone loosen up for the laughing shots that always end up being favourites.</p>
<p>From there we took Claire and Raf into the vineyard rows, past a set of red barn doors, and inside to the concrete tasting bar, where a playful portrait with the wine display behind them felt very much like the two of them. We finished in the barrel cellar, where the blue lighting turned a quick stop into one of the most dramatic frames of the day.</p>""",
   [16, 17, 18, 19, 20, 21]),
  ("ceremony", "A pondside ceremony under the pergola",
   """<p>The ceremony took place outdoors on the lawn, with guests seated on white chairs along a grass aisle that led to a wooden pergola beside one of the estate’s ponds. Wine barrels topped with pampas grass framed the platform, and vineyards stretched out behind the guests.</p>
<p>Claire was escorted down the aisle, the ring exchange was full of smiles, and the first kiss came with the pond as a backdrop. On an overcast late-summer afternoon the light was soft and flattering, which kept faces evenly lit from every angle.</p>""",
   [22, 23, 24, 25, 1, 26]),
  ("reception", "Dinner in the Legacy Hall",
   """<p>The reception moved inside the Legacy Hall, where round tables sat beneath the barn’s timber trusses and chandeliers. Pillar candles filled the brick fireplace, and dried florals tied the décor back to Claire’s bouquet.</p>
<p>Before the entrances we stepped back out for a few more portraits: a pink velvet sofa set up in the vineyard, and an aerial view of the couple between the vine rows. Back inside, Claire and Raf made a grand entrance and finished their first dance with a dip.</p>""",
   [27, 28, 29, 30, 31, 32]),
  ("party", "A packed dance floor",
   """<p>Before the party took over, we gathered everyone for a big group photo from above inside the barn. After that the lights changed colour, the dance floor filled, and the night belonged to Claire, Raf and their guests.</p>""",
   [33, 34]),
 ],
 "guide": """<h2 id="photo-guide">Vieni Estates wedding photo guide</h2>
<p>These are the spots and timing we plan around when photographing a wedding at Vieni Estates:</p>
<ul class="ticks">
<li><strong>Entrance and estate sign:</strong> the white buildings and the Vieni Wine &amp; Spirits sign give you an instant sense of place for the gallery.</li>
<li><strong>Barn-board walls:</strong> clean, neutral texture for groom portraits and a private first look.</li>
<li><strong>Iron gates:</strong> a strong, symmetrical backdrop for the full wedding party.</li>
<li><strong>Vineyard rows:</strong> the signature Niagara shot. Best in the last hour before sunset, when the light runs low along the rows.</li>
<li><strong>Red barn doors:</strong> a bold pop of colour for a quick couple portrait.</li>
<li><strong>Tasting bar and barrel cellar:</strong> indoor options with character, and the best plan if the weather turns.</li>
<li><strong>Pond and pergola:</strong> where outdoor ceremonies can look out over the water, with barrels and florals framing the couple.</li>
<li><strong>Legacy Hall fireplace and trusses:</strong> warm, candlelit reception photos and a great spot for the sweetheart table.</li>
</ul>
<p>Timeline tip: in late September the sun sets a little after 7 p.m. in Niagara, so plan to step away from dinner for 15 to 20 minutes for golden-hour portraits in the vines.</p>
<h2 id="planning">Planning a Vieni Estates wedding</h2>
<p>Vieni suits couples who want a true wine-country day in one place. Venue listings put guest counts at roughly 75 to 200, the estate offers both indoor and outdoor ceremony options, and catering and bar service are handled in-house according to wedding directories. There is also an on-site guest house with suites, which listings say includes a pool. Confirm current packages, capacity and pricing directly with the venue.</p>
<p>Beamsville is an easy drive from Burlington and Oakville, and because everything happens on one property, there is no travel time between getting ready, the ceremony and the reception. For more Niagara photo locations, winery photo-pass rules and planning tips, see our <a href="/niagara-wedding-photographer/">Niagara wine country wedding photography guide</a>.</p>""",
 "faq": [
  ("Where is Vieni Estates?",
   "Vieni Estates is at 4553 Fly Road in Beamsville, in the Town of Lincoln, Ontario. The 240-acre estate sits on the Vinemount Ridge on the edge of the Niagara Escarpment."),
  ("How many guests can Vieni Estates hold for a wedding?",
   "Wedding directory listings put Vieni Estates at roughly 75 to 200 guests. Check current capacity for your ceremony and reception with the venue when you book."),
  ("What is the Legacy Hall at Vieni Estates?",
   "The Legacy Hall is the estate's event space. According to the venue, it is a barn more than 170 years old that was relocated to the property, then restored and modernized, with original wood, chandeliers and a concrete bar."),
  ("Can you have an outdoor wedding ceremony at Vieni Estates?",
   "Yes. The venue offers indoor and outdoor ceremony options. Claire and Raf were married outdoors under a wooden pergola beside one of the estate's ponds."),
  ("What are the best photo spots at Vieni Estates?",
   "The vineyard rows, the pond and pergola, the iron gates, the red barn doors, the tasting bar, the barrel cellar and the Legacy Hall fireplace are our favourite spots on the property."),
  ("Who photographed this Vieni Estates wedding?",
   "This wedding was photographed by NA Studios, led by Amer Nabulsi, a wedding photographer serving Niagara wine country, Burlington, Oakville and the GTA."),
 ],
},
{
 "slug": "credit-valley-golf-club-wedding-mississauga-tomson-caitlin",
 "meta": "creditvalley_meta.json",
 "address": "2500 Old Carriage Rd, Mississauga",
 "ceremony": "Outdoor, overlooking the Credit River valley",
 "intro": "Tomson and Caitlin’s summer wedding at Credit Valley Golf and Country Club showed off one of the most surprising settings in Mississauga: a deep, tree-lined river valley minutes from the city, with fairways, willows and the Credit River spread out below the ceremony lawn. Here is how their day unfolded, plus our photographer’s guide to getting the most out of a Credit Valley Golf Club wedding.",
 "guide_toc": [("photo-guide", "Credit Valley Golf Club wedding photo guide"), ("planning", "Planning a Credit Valley Golf Club wedding")],
 "cta_img": 2,
 "keywords": "Credit Valley Golf Club wedding, Credit Valley Golf and Country Club wedding photos, Mississauga golf club wedding, Mississauga wedding photographer, Credit River valley wedding, Mississauga outdoor wedding ceremony",
 "title": "Credit Valley Golf Club Wedding, Mississauga | Tomson & Caitlin",
 "h1": "Tomson &amp; Caitlin’s <em>Credit Valley Golf Club</em> wedding in Mississauga",
 "desc": "A summer Credit Valley Golf and Country Club wedding in Mississauga: a ceremony above the Credit River valley, willow-tree portraits and a lively clubhouse reception.",
 "card": "A summer golf club wedding in Mississauga with a ceremony above the Credit River valley, portraits under the willows and a packed dance floor.",
 "couple": "Tomson & Caitlin",
 "venue": "Credit Valley Golf Club",
 "city": "Mississauga",
 "city_page": "/mississauga-wedding-photographer/",
 "date_iso": "2024-08-03",
 "date_h": "August 3, 2024",
 "published": "2026-12-02",
 "season": "Summer",
 "hero": 1,
 "venue_place": {"@type": "Place", "name": "Credit Valley Golf and Country Club",
   "address": {"@type": "PostalAddress", "streetAddress": "2500 Old Carriage Road", "addressLocality": "Mississauga", "addressRegion": "ON", "postalCode": "L5C 1Y7", "addressCountry": "CA"}},
 "captions": [
  "Tomson and Caitlin kiss under a floral arch above the Credit River valley at their Credit Valley Golf Club wedding ceremony",
  "View over the Credit River and the golf course from the top of the valley at Credit Valley Golf and Country Club",
  "Candle-style chandeliers hanging from the wood-panelled ceiling of the Credit Valley clubhouse",
  "The bride in a white robe beside her wedding dress hanging in a tall window, with her small white dog at her feet",
  "The bride laughing as she lifts her small white dog on the wedding morning",
  "The bridesmaids in matching pink robes raising a toast outside on the wedding morning",
  "Groom detail: fastening his watch with a pink tie and navy vest",
  "Groom portrait in a navy suit adjusting his pink tie by the window",
  "The bridesmaids in mauve and blue gowns reacting as they see the bride in her dress",
  "The bride in her lace gown and long train in the window light",
  "The bride at the top of the clubhouse stairs as the groom waits for the first look",
  "The groom’s smile as he turns to see the bride during the first look",
  "The wedding party in navy suits and mauve gowns along the tree line at Credit Valley",
  "The couple hand in hand on a path beside a stone wall in the wooded valley",
  "A black-and-white moment of the couple in a golf cart among the trees",
  "The couple walking in front of a curtain of willow branches on the golf course",
  "An embrace framed by willow leaves in the Credit River valley",
  "The bride seated on the lawn with her gown and pink bouquets spread around her",
  "The bride walking toward the outdoor ceremony along the brick path",
  "Wide view of the outdoor ceremony on the lawn with guests on white chairs and the valley beyond",
  "Exchanging vows under the floral arch with the valley and golf course behind them",
  "A dip in the aisle as the newlyweds walk back through their guests",
  "The bride raising her bouquet in celebration after the ceremony",
  "A pink wedding cake with a gold Mr & Mrs topper above a tiered dessert tower",
  "Guests filling the clubhouse reception room under the wood-beamed ceiling",
  "Red and yellow lion dancers performing in front of the newlyweds at the reception",
  "The newlyweds and guests posing with the two lion dancers and their red banners",
  "The groom giving a speech at the head table",
  "First dance in the clubhouse reception room",
  "The couple and their wedding party raising a toast at the head table",
  "The wedding party on the terrace above the Credit River valley in the evening",
  "Sunset silhouette of the couple against the evening sky at Credit Valley",
  "Evening portrait of the newlyweds back under the floral ceremony arch",
  "The newlyweds dancing with their guests at the end of the night",
 ],
 "chapters": [
  ("venue", "Why couples choose Credit Valley Golf and Country Club",
   """<p>Credit Valley Golf and Country Club sits at 2500 Old Carriage Road in Mississauga, tucked into the natural contours of the Credit River valley. According to the club, golf arrived here in 1930 with six holes at the summer residence of Ontario Lieutenant Governor W.D. Ross. Renowned Canadian architect Stanley Thompson later expanded it to nine, the course reached eighteen holes in 1954, and the layout played today was shaped by Robbie Robinson after the club bought the valley lands in 1969.</p>
<p>For a wedding, that history adds up to something you rarely find this close to the city: a private club with the Credit River winding through the property, mature trees framing every hole and big views from the top of the valley. You can hold the ceremony outdoors, take portraits across the grounds and move straight into the clubhouse for dinner. That is exactly what Tomson and Caitlin did.</p>""",
   [2]),
  ("getting-ready", "A bright, playful morning",
   """<p>The morning started in a bright room with tall patterned windows, where Caitlin’s gown hung in the light and her small white dog kept her company. There were laughs before there was any hair and makeup, and that set the tone for the whole day.</p>
<p>The bridesmaids, in matching pink robes, raised a toast outside before changing, while Tomson got ready in a navy suit and pink tie. Soft window light kept his portraits simple and clean. Then came one of our favourite moments of any wedding morning: the bridesmaids, now in mauve and blue gowns, seeing Caitlin in her dress for the first time.</p>""",
   [4, 5, 6, 7, 8, 9, 10]),
  ("first-look", "A first look outside the clubhouse",
   """<p>Tomson and Caitlin chose a first look at the club. Caitlin appeared at the top of the clubhouse stairs while Tomson waited below with his back turned, bouquet in hand. The garden paths and flagstone patio around the clubhouse are quiet before guests arrive, so the moment stayed private, and his smile when he turned around says everything.</p>""",
   [11, 12]),
  ("portraits", "Portraits in the valley and under the willows",
   """<p>The best part of photographing at Credit Valley is how quickly the scenery changes. We started with the wedding party along the tree line at the top of the valley, navy suits next to mauve gowns, then headed down into the greenery with Tomson and Caitlin.</p>
<p>A stone-walled path through the trees, a quick ride in a golf cart and a stand of weeping willows gave us three completely different looks in a short time. The willows were the highlight: the hanging branches act like a soft green curtain and make every frame feel private, even on a busy wedding day. We finished with Caitlin seated on the lawn, her gown and bouquets spread out across the grass.</p>""",
   [13, 14, 15, 16, 17, 18]),
  ("ceremony", "An outdoor ceremony above the Credit River valley",
   """<p>The ceremony took place on the lawn, with guests seated on white chairs along a grass aisle that led to a white floral arch. Behind the couple, the land dropped away into the valley, with fairways, trees and the river stretching into the distance. Caitlin made her way to the aisle along a brick path, and the vows under the arch were full of smiles.</p>
<p>The overcast sky was a gift: it kept the light soft and even, so faces stayed bright without harsh shadows. The first kiss under the arch, a dip in the aisle and Caitlin’s bouquet raised high on the way back up made for a joyful finish.</p>""",
   [19, 20, 21, 1, 22, 23]),
  ("reception", "A lively reception in the clubhouse",
   """<p>The reception moved into the clubhouse, where chandeliers hang from a warm wood-panelled ceiling and a wall of windows looks out over the trees. A pink cake with a gold Mr &amp; Mrs topper sat above a tiered dessert tower.</p>
<p>Then came one of the most energetic moments of the night: two lion dancers, one red and one yellow, performed in front of the newlyweds, with a heart of red rose petals laid out on the floor. Everyone wanted a photo with them afterwards. Speeches, the first dance and a toast from the head table followed, with plenty of laughter and a few happy tears.</p>""",
   [3, 25, 24, 26, 27, 28, 29, 30]),
  ("evening", "Evening light and a packed dance floor",
   """<p>As the evening came on, we stepped back outside with the wedding party for one more photo above the valley, then caught Tomson and Caitlin in silhouette against the sky after sunset. A final portrait back under the ceremony arch closed out the outdoor photos.</p>
<p>Inside, the lights changed colour, the dance floor filled up, and the night belonged to the newlyweds and their guests.</p>""",
   [31, 32, 33, 34]),
 ],
 "guide": """<h2 id="photo-guide">Credit Valley Golf Club wedding photo guide</h2>
<p>These are the spots and timing we plan around when photographing a wedding at Credit Valley Golf and Country Club:</p>
<ul class="ticks">
<li><strong>Clubhouse stairs and patio:</strong> a natural stage for a first look, with gardens on both sides.</li>
<li><strong>Top of the valley:</strong> the signature view over the fairways and the Credit River. Ideal for the full wedding party.</li>
<li><strong>Ceremony lawn:</strong> where outdoor ceremonies can look out over the valley, so every wide shot tells you exactly where you are.</li>
<li><strong>Willow trees:</strong> soft, private and green. Our go-to for romantic couple portraits.</li>
<li><strong>Wooded paths and stone walls:</strong> shaded options that work well in bright midday sun.</li>
<li><strong>Golf cart:</strong> a fun way to cover more of the course quickly, and a playful photo in itself.</li>
<li><strong>Clubhouse reception room:</strong> wood-panelled ceiling, chandeliers and big windows for warm reception photos.</li>
</ul>
<p>Timeline tip: in early August the sun sets around 8:30 p.m. in Mississauga, so plan to step away from the reception for 15 to 20 minutes for evening portraits and a sunset silhouette at the top of the valley. Because this is a working golf course, confirm with the club where and when you can take photos on the grounds.</p>
<h2 id="planning">Planning a Credit Valley Golf Club wedding</h2>
<p>Credit Valley suits couples who want a ceremony, portraits and reception in one place, with a natural setting that feels far from the city. Wedding directory listings put capacity at roughly 50 to 225 guests, with indoor and outdoor space, and the club has published wedding catering packages. Confirm current packages, capacity and pricing directly with the club.</p>
<p>The club sits in the heart of Mississauga, an easy drive from Oakville, Burlington and Toronto, and having everything on one property means no travel time between the ceremony and the reception. For more Mississauga photo locations, permit tips and planning advice, see our <a href="/mississauga-wedding-photographer/">Mississauga wedding photography guide</a>.</p>""",
 "faq": [
  ("Where is Credit Valley Golf and Country Club?",
   "Credit Valley Golf and Country Club is at 2500 Old Carriage Road in Mississauga, Ontario, set within the Credit River valley."),
  ("How many guests can Credit Valley Golf Club hold for a wedding?",
   "Wedding directory listings put Credit Valley Golf and Country Club at roughly 50 to 225 guests. Check current capacity for your ceremony and reception with the club when you book."),
  ("Can you have an outdoor wedding ceremony at Credit Valley Golf Club?",
   "Yes. Tomson and Caitlin were married outdoors on the lawn under a floral arch, with the Credit River valley and golf course behind them. Confirm current ceremony options and a rain plan with the club."),
  ("What is the history of Credit Valley Golf and Country Club?",
   "According to the club, golf began here in 1930 with six holes at the summer residence of Lieutenant Governor W.D. Ross. Stanley Thompson expanded it to nine holes, it reached eighteen in 1954, and the current layout was shaped by Robbie Robinson after the club bought the valley lands in 1969."),
  ("What are the best photo spots at Credit Valley Golf Club?",
   "The view from the top of the valley, the ceremony lawn, the weeping willows, the wooded paths and stone walls, the clubhouse stairs and the wood-panelled reception room are our favourite spots."),
  ("Who photographed this Credit Valley Golf Club wedding?",
   "This wedding was photographed by NA Studios, led by Amer Nabulsi, a wedding photographer serving Mississauga, Oakville, Burlington, Niagara and the GTA."),
 ],
},
{
 "slug": "mississauga-convention-centre-wedding-diana-azzam",
 "meta": "mississaugacc_meta.json",
 "address": "75 Derry Rd W, Mississauga",
 "ceremony": "Church ceremony",
 "intro": "Diana and Azzam’s June wedding ended at the Mississauga Convention Centre, in a ballroom dressed in black linens, white roses and orchids, with a white dance floor, cold sparks and low fog for their first dance. Before that came a bright morning at home, a church ceremony, a confetti exit and windswept portraits on the lakefront. Here is how their day unfolded, plus our photographer’s guide to getting great photos at a Mississauga Convention Centre wedding.",
 "guide_toc": [("photo-guide", "Mississauga Convention Centre wedding photo guide"), ("planning", "Planning a Mississauga Convention Centre wedding")],
 "cta_img": 31,
 "keywords": "Mississauga Convention Centre wedding, Mississauga Convention Centre wedding photos, Mississauga banquet hall wedding, Mississauga ballroom wedding, Mississauga wedding photographer, large wedding venue Mississauga",
 "title": "Mississauga Convention Centre Wedding | Diana & Azzam",
 "h1": "Diana &amp; Azzam’s <em>Mississauga Convention Centre</em> wedding",
 "desc": "A June Mississauga Convention Centre wedding: a black-and-white ballroom full of white florals, a church ceremony, lakefront portraits and a first dance in cold sparks.",
 "card": "A black-and-white ballroom wedding in Mississauga with white roses and orchids, lakefront portraits and a first dance in cold sparks and fog.",
 "couple": "Diana & Azzam",
 "venue": "Mississauga Convention Centre",
 "city": "Mississauga",
 "city_page": "/mississauga-wedding-photographer/",
 "date_iso": "2024-06-08",
 "date_h": "June 8, 2024",
 "published": "2026-12-09",
 "season": "Summer",
 "hero": 1,
 "venue_place": {"@type": "Place", "name": "Mississauga Convention Centre",
   "address": {"@type": "PostalAddress", "streetAddress": "75 Derry Road West", "addressLocality": "Mississauga", "addressRegion": "ON", "postalCode": "L5W 1G3", "addressCountry": "CA"}},
 "captions": [
  "Diana and Azzam’s first dance surrounded by cold sparks and low fog at their Mississauga Convention Centre wedding",
  "The newlyweds outside the columned entrance of the Mississauga Convention Centre beside a white Rolls-Royce",
  "The Mississauga Convention Centre ballroom set with black linens, white florals, crystal chandeliers and a white dance floor",
  "Bridal shoes resting on the veil, with Arabic calligraphy stitched into the tulle",
  "The bride’s cascading bouquet of white orchids and roses",
  "The bride stepping into her gown in soft window light on the wedding morning",
  "The bride at the window with her long cathedral train spread across the floor",
  "Bridal portrait with the sheer veil and the white orchid bouquet",
  "The bride on a staircase wrapped in white flowers and greenery",
  "Groom detail: straightening his black bow tie",
  "The groom and groomsmen stacking hands in a circle, photographed from below",
  "The groom and his groomsmen in black tuxedos lined up outside on the wedding morning",
  "The groomsmen spraying champagne in celebration before the ceremony",
  "A white Rolls-Royce waiting for the couple, shot in black and white",
  "The front steps and twin towers of the church where Diana and Azzam were married",
  "The bride walking down the aisle past pews lined with white flowers",
  "An emotional moment for the groom at the front of the church, in black and white",
  "The church aisle reflected in the polished floor beneath the crucifix",
  "The bride’s cathedral-length veil spread across the church floor, with the calligraphy visible in the tulle",
  "The couple holding hands at the altar during the ceremony",
  "The first kiss at the altar as the clergy look on",
  "The newlyweds leaving the church through a shower of confetti, in black and white",
  "A close lakefront portrait of the couple against the grey water",
  "The couple embracing at the end of a wide concrete pier on the lake",
  "The couple with members of their wedding party on the pier, with a red-and-white lighthouse behind them",
  "A dramatic portrait of the newlyweds beside a marina under a stormy sky",
  "A place setting with a silver charger, black napkin and a menu tied with a white ribbon",
  "A long table lined with low white roses and candles in the ballroom",
  "The groom kneeling to take the bride’s hand beside the tall white wedding cake",
  "The newlyweds’ grand entrance onto the white dance floor",
  "A dramatic first-dance dip in front of the white floral backdrop and cold sparks",
  "The newlyweds raising a toast at the head table",
  "A group photo of the couple with all of their guests on the dance floor",
  "The bride dancing with her guests under coloured party lights",
 ],
 "chapters": [
  ("venue", "Why couples choose the Mississauga Convention Centre",
   """<p>The Mississauga Convention Centre sits at 75 Derry Road West in Mississauga. Venue listings describe it as a family-owned and operated facility that opened in 1999, with roughly 30,000 square feet of pillar-free event space that can be divided into seven function rooms, from large ballroom combinations down to smaller salons.</p>
<p>That flexibility is the main reason it works so well for big weddings. Listings put seated capacity for the largest combined ballroom at roughly 2,200 to 2,300 guests, with complimentary on-site parking. For Diana and Azzam, the room was transformed with black linens, white roses and orchids, crystal chandeliers and a glossy white dance floor, and the columned entrance outside gave us a classic arrival portrait with their white Rolls-Royce.</p>""",
   [2, 3]),
  ("getting-ready", "A bright morning full of white flowers",
   """<p>The day began at home in soft, clean window light. Diana’s shoes rested on her veil, which had Arabic calligraphy stitched into the tulle, and her bouquet of white orchids and roses was waiting nearby. Those details set the colour palette for the whole day: white, ivory and black.</p>
<p>Her gown hung by the window before she stepped into it, and once she was dressed, the long cathedral train filled the floor. The staircase had been wrapped in white flowers and greenery, which gave us one of our favourite bridal portraits of the year.</p>""",
   [4, 5, 6, 7, 8, 9]),
  ("groom", "Black tuxedos, champagne and a Rolls-Royce",
   """<p>Azzam and his groomsmen got ready in classic black tuxedos and bow ties. After the quiet details, the energy picked up fast: hands stacked in a circle, a lineup outside, and a round of champagne sprayed into the air before anyone headed to the church.</p>
<p>A white Rolls-Royce was waiting out front. We photographed it in black and white to match the formal, monochrome feel the couple had chosen for the day.</p>""",
   [10, 11, 12, 13, 14]),
  ("ceremony", "A church ceremony",
   """<p>Diana and Azzam were married in a church with a wide flight of front steps and twin towers. Inside, pews lined with white flowers led to the altar, and the polished floor reflected the whole aisle, which makes a beautiful symmetrical frame from the back of the church.</p>
<p>Diana walked down the aisle with her train and veil trailing behind her, and Azzam had an emotional moment waiting at the front. They held hands at the altar, shared their first kiss as the clergy looked on, and left the church through a cloud of confetti thrown by their guests.</p>""",
   [15, 16, 17, 18, 19, 20, 21, 22]),
  ("portraits", "Lakefront portraits under a moody sky",
   """<p>Between the ceremony and reception, we headed to the lakefront for portraits. The sky was overcast and dramatic, which kept the light soft on faces and gave the water a calm, silvery tone.</p>
<p>A long concrete pier, a red-and-white lighthouse and a marina full of sailboats gave us several very different looks in a short time: close, tender portraits by the water, a wide embrace at the end of the pier, a few frames with the wedding party and one stormy, cinematic portrait beside the boats.</p>""",
   [23, 24, 25, 26]),
  ("reception", "A black-and-white ballroom reception",
   """<p>Back at the Mississauga Convention Centre, the ballroom was dressed in black and white. Each place setting had a silver charger, a black napkin and a menu tied with a white ribbon, and long tables were lined with low white roses and candles. A tall white cake stood in front of a wall of white florals, where Azzam knelt to take Diana’s hand.</p>
<p>The newlyweds made their grand entrance onto a glossy white dance floor, then moved straight into their first dance, surrounded by low fog and cold sparks. A dramatic dip in front of the floral backdrop and a toast at the head table followed.</p>""",
   [27, 28, 29, 30, 1, 31, 32]),
  ("party", "A packed dance floor",
   """<p>With a guest list this size, we made sure to fit in one big group photo with everyone on the dance floor, shot from a raised position so every face could be seen. Then the coloured lights came on and the party took over, with Diana in the middle of her guests for the rest of the night.</p>""",
   [33, 34]),
 ],
 "guide": """<h2 id="photo-guide">Mississauga Convention Centre wedding photo guide</h2>
<p>These are the spots and timing we plan around when photographing a wedding at the Mississauga Convention Centre:</p>
<ul class="ticks">
<li><strong>The columned main entrance:</strong> the venue name and tall columns make a classic arrival portrait, especially with a wedding car out front.</li>
<li><strong>The ballroom before guests arrive:</strong> ask for 10 to 15 minutes in the room once décor is finished to capture the tables, florals and chandeliers untouched.</li>
<li><strong>The dance floor and backdrop:</strong> a white dance floor in front of a floral wall reflects light beautifully and makes first-dance photos glow.</li>
<li><strong>Cold sparks and fog:</strong> if you plan effects for your entrance or first dance, tell your photographer the cue so we can be in position.</li>
<li><strong>A raised spot for the group photo:</strong> with a large guest list, one full-room photo from above is the easiest way to include everyone.</li>
<li><strong>Off-site portraits:</strong> with a church ceremony and a ballroom reception, a short stop at a park or the lakefront adds natural scenery to the gallery.</li>
</ul>
<p>Timeline tip: in early June the sun sets close to 9 p.m. in Mississauga, so there is plenty of daylight for portraits between the ceremony and reception. Build in travel time between the church, your portrait location and the venue, especially on a Saturday afternoon.</p>
<h2 id="planning">Planning a Mississauga Convention Centre wedding</h2>
<p>The Mississauga Convention Centre suits couples planning a large wedding who want one flexible room that can be fully transformed with their own décor. Venue listings put the space at about 30,000 square feet across seven divisible rooms, with seated capacity for the largest combination of roughly 2,200 to 2,300 guests and complimentary on-site parking. Listings also mention on-site ceremony options. Confirm current packages, room sizes, capacity and pricing directly with the venue.</p>
<p>Mississauga is central to the western GTA, so the venue is a practical choice when guests are coming from Oakville, Brampton, Milton and Toronto. For more Mississauga photo locations, permit tips and planning advice, see our <a href="/mississauga-wedding-photographer/">Mississauga wedding photography guide</a>.</p>""",
 "faq": [
  ("Where is the Mississauga Convention Centre?",
   "The Mississauga Convention Centre is at 75 Derry Road West, Mississauga, Ontario, L5W 1G3."),
  ("How many guests can the Mississauga Convention Centre hold for a wedding?",
   "Venue listings put seated capacity for the largest combined ballroom at roughly 2,200 to 2,300 guests, and the space can be divided into seven smaller rooms for more intimate weddings. Confirm current capacity with the venue when you book."),
  ("Can you have your wedding ceremony at the Mississauga Convention Centre?",
   "Wedding listings mention on-site ceremony options. Diana and Azzam chose a church ceremony first and held their reception at the Convention Centre, which is a common plan. Confirm current ceremony options and fees with the venue."),
  ("Is there parking at the Mississauga Convention Centre?",
   "Yes. Venue listings describe free on-site parking, including designated accessible parking."),
  ("What are the best photo spots at the Mississauga Convention Centre?",
   "The columned main entrance, the decorated ballroom before guests arrive, the dance floor in front of your floral backdrop and a raised spot for a full group photo are our favourites. Many couples also add off-site portraits at a park or the lakefront."),
  ("Who photographed this Mississauga Convention Centre wedding?",
   "This wedding was photographed by NA Studios, led by Amer Nabulsi, a wedding photographer serving Mississauga, Oakville, Burlington, Niagara and the GTA."),
 ],
},
{
 "slug": "laylak-wedding-oakville-alyassar-mustafa",
 "meta": "laylak_meta.json",
 "address": "1515 Rebecca St, Oakville",
 "ceremony": "Ring exchange at Laylak",
 "intro": "Alyassar and Mustafa’s May wedding started on a quiet residential street and ended inside Laylak, a modern Lebanese restaurant in South Oakville with white chairs, hanging greenery and a glowing neon sign. In between came a red sports car, a street full of bagpipes and drums, an exchange of rings, a cake, a first dance and a dance floor that never emptied. Here is how their day unfolded, plus our photographer’s guide to getting great photos at a Laylak Oakville wedding.",
 "guide_toc": [("photo-guide", "Laylak Oakville wedding photo guide"), ("planning", "Planning a restaurant wedding at Laylak")],
 "cta_img": 26,
 "keywords": "Laylak Oakville wedding, Laylak wedding photos, Oakville restaurant wedding, Oakville wedding photographer, intimate wedding Oakville, restaurant wedding reception Oakville",
 "title": "Laylak Oakville Wedding | Alyassar & Mustafa | NA Studios",
 "h1": "Alyassar &amp; Mustafa’s <em>Laylak</em> wedding in Oakville",
 "desc": "A spring wedding at Laylak in Oakville: a street celebration with bagpipes and drums, portraits under the neon sign, a ring exchange and a packed dance floor.",
 "card": "A spring restaurant wedding in Oakville with a street full of bagpipes and drums, portraits under Laylak’s neon sign and a first dance among guests.",
 "couple": "Alyassar & Mustafa",
 "venue": "Laylak",
 "city": "Oakville",
 "city_page": "/oakville-wedding-photographer/",
 "date_iso": "2024-05-05",
 "date_h": "May 5, 2024",
 "published": "2026-12-19",
 "season": "Spring",
 "hero": 1,
 "venue_place": {"@type": "Place", "name": "Laylak Lebanese Cuisine Oakville",
   "address": {"@type": "PostalAddress", "streetAddress": "1515 Rebecca Street", "addressLocality": "Oakville", "addressRegion": "ON", "addressCountry": "CA"}},
 "captions": [
  "Alyassar and Mustafa on a lounge sofa beneath the glowing Laylak neon sign at their Oakville wedding",
  "Bridal portrait in soft window light, with a gold necklace and a gold-beaded cape over her ivory gown",
  "The bride holding her white rose bouquet by the window, in black and white",
  "A red sports car arriving down a residential street lined with parked cars, with condo towers behind",
  "The groom behind the wheel in sunglasses, in black and white",
  "The groom stepping out of the red sports car as its door swings up",
  "The groom dancing in the street with his family as guests cheer",
  "The groom walking into a crowd of clapping guests on the driveway",
  "The groom greeting the bride at the front door",
  "A forehead kiss for the bride in the front hall",
  "The newlyweds walking out of the house hand in hand as family cheer",
  "Bagpipers and a drummer in black outfits with checkered sashes leading the street celebration",
  "The couple dancing face to face in the street, surrounded by clapping guests",
  "A wide view of the street celebration in front of the house, with the band in the middle of the crowd",
  "The bride greeted by a guest in a bright pink dress",
  "The bride blowing a kiss through the car window",
  "The newlyweds together in the car, ready to leave for Laylak",
  "The Laylak Oakville dining room set for the wedding, with white chairs, long tables and greenery hanging from the ceiling",
  "The head table covered in white florals and candles, with small plates and monogrammed favour boxes",
  "A seating chart on an easel beside a mirror display, greenery and white flowers",
  "The couple’s grand entrance at Laylak with the band playing bagpipes and drums",
  "Guests cheering and clapping as the newlyweds walk in",
  "Alyassar and Mustafa at their head table behind a wall of white flowers",
  "The couple relaxing on the lounge sofa with Laylak cushions and tall palms behind them",
  "A dramatic portrait under a stormy sky, with the gold cape lifted by the wind",
  "The newlyweds holding hands in front of a stone wall",
  "The wedding rings set on blocks of ice",
  "Mustafa sliding the ring onto Alyassar’s finger at the head table",
  "Cutting the three-tier white wedding cake together",
  "The first dance, cheek to cheek, with guests watching from their tables",
  "The bride dancing with friends on the dance floor",
  "The groom lifted onto a guest’s shoulders, in black and white",
  "Mustafa, microphone in hand, dancing with Alyassar in a circle of guests",
 ],
 "chapters": [
  ("venue", "Why Laylak works for an intimate Oakville wedding",
   """<p>Laylak Lebanese Cuisine sits at 1515 Rebecca Street in South Oakville. The Oakville restaurant is the second location of the Toronto-based Laylak, and it opened in November 2023. Inside, it is bright and airy: white walls, tall windows, sculptural pendant lights, greenery trailing from the ceiling and a lounge corner with a glowing neon sign.</p>
<p>That mix makes it a natural fit for couples who want a stylish, restaurant-style reception rather than a traditional banquet hall. For Alyassar and Mustafa, long tables were set with white florals and candles, and the lounge and neon sign gave us a ready-made portrait spot without leaving the building.</p>""",
   [18, 19]),
  ("getting-ready", "A bride ready by the window",
   """<p>The day began at the house where Alyassar got ready. She wore a sleek ivory gown with a gold-beaded cape draped over her shoulders, a statement gold necklace and gold earrings. We used the soft light from a front window for her bridal portraits, including one quiet black-and-white frame with her white rose bouquet.</p>""",
   [2, 3]),
  ("arrival", "The groom arrives in style",
   """<p>Mustafa’s arrival was impossible to miss: a red sports car rolling down the street past a line of parked cars, with the condo towers of the city in the distance. He stepped out as the door swung up, still in his sunglasses, and was immediately pulled into a dance by his family.</p>
<p>Guests filled the driveway and the street, clapping and cheering as he made his way to the front door.</p>""",
   [4, 5, 6, 7, 8]),
  ("first-look", "Meeting at the door",
   """<p>Mustafa met Alyassar in the front hall, and the moment was simple and sweet: a smile, a hand on her arm, then a kiss on her forehead. A few minutes later the two of them walked out of the house together, hand in hand, to a crowd that was already celebrating.</p>""",
   [9, 10, 11]),
  ("street", "A street full of bagpipes and drums",
   """<p>A band in black outfits with checkered sashes led the celebration outside, with bagpipes, a large drum and a megaphone. Guests formed a circle around the couple, and Alyassar and Mustafa danced right there in the middle of the street.</p>
<p>From a wider angle, the scene filled the whole front of the house: family on the steps, friends clapping on the driveway and the band right in the centre. Alyassar stopped to greet guests along the way before it was time to leave.</p>""",
   [12, 13, 14, 15]),
  ("leaving", "Off to Laylak",
   """<p>The red sports car took the newlyweds to the reception. A blown kiss through the window and a last photo of the two of them inside the car closed the first half of the day.</p>""",
   [16, 17]),
  ("reception", "A grand entrance at Laylak",
   """<p>At Laylak, the dining room was set with long tables, white chairs and arrangements of white flowers, with a seating chart on an easel beside a mirror display near the entrance. The band came along for the grand entrance, playing bagpipes and drums as Alyassar and Mustafa walked in, and guests rose from their tables to cheer.</p>
<p>The couple’s head table sat in front of a wall of white flowers, which made it one of the brightest, cleanest spots in the room for photos.</p>""",
   [20, 21, 22, 23]),
  ("portraits", "Portraits around the restaurant",
   """<p>We didn’t need to travel far for portraits. The lounge under the neon sign gave us a moody, editorial look; a stone wall nearby gave us soft, even light; and a stormy spring sky let us lift Alyassar’s gold cape in the wind for one dramatic frame.</p>""",
   [1, 24, 26, 25]),
  ("rings", "Rings, cake and a first dance",
   """<p>We photographed the rings on blocks of ice before the couple exchanged them at the head table. Then came the three-tier white cake, cut together in front of the floral backdrop, and a first dance on the floor between the tables, cheek to cheek, with guests watching from their seats.</p>""",
   [27, 28, 29, 30]),
  ("party", "Dancing into the night",
   """<p>Once the music picked up, the dance floor stayed full. Alyassar danced with her friends, Mustafa was lifted onto a guest’s shoulders, and later, microphone in hand, he danced with Alyassar in a circle of guests.</p>""",
   [31, 32, 33]),
 ],
 "guide": """<h2 id="photo-guide">Laylak Oakville wedding photo guide</h2>
<p>These are the spots we plan around when photographing a wedding at Laylak in Oakville:</p>
<ul class="ticks">
<li><strong>The neon sign lounge:</strong> the sofa beneath the glowing Laylak sign, framed by tall palms, is the signature portrait spot. Keep the room lights low so the sign glows.</li>
<li><strong>The dining room before guests arrive:</strong> ask for a few minutes once décor is finished to capture the tables, florals and hanging greenery untouched.</li>
<li><strong>The head table:</strong> window light and a wall of white flowers make it one of the brightest, cleanest backdrops in the room for the ring exchange and cake cutting.</li>
<li><strong>Textured walls nearby:</strong> a stone wall gave us soft, even light for natural full-length portraits.</li>
<li><strong>The open sky:</strong> on a dramatic day, step outside for a wind-swept veil or cape shot.</li>
</ul>
<p>Timeline tip: in early May the sun sets around 8:20 p.m. in Oakville, so there is daylight for outdoor portraits through the early evening. If you are planning a celebration at home before the reception, build in travel time to South Oakville and let your photographer know when the band or entrance is starting.</p>
<h2 id="planning">Planning a restaurant wedding at Laylak</h2>
<p>Laylak suits couples who want an intimate, design-forward reception with restaurant-style dining instead of a large banquet hall. The Oakville location is at 1515 Rebecca Street in South Oakville. Listings show that larger groups are asked to contact the restaurant directly, so reach out early to confirm private-event options, capacity, menus and pricing for your date.</p>
<p>For more Oakville photo locations, permit tips and planning advice, see our <a href="/oakville-wedding-photographer/">Oakville wedding photography guide</a>.</p>""",
 "faq": [
  ("Where is Laylak in Oakville?",
   "Laylak Lebanese Cuisine’s Oakville location is at 1515 Rebecca Street in South Oakville, Ontario."),
  ("Can you have a wedding reception at Laylak Oakville?",
   "Yes. Alyassar and Mustafa held their wedding reception at Laylak, with a grand entrance, a ring exchange, a cake cutting and a first dance. Contact the restaurant directly to confirm private-event options, capacity and pricing for your date."),
  ("What are the best photo spots at Laylak Oakville?",
   "The lounge sofa beneath the neon Laylak sign, the head table in front of the windows and florals, and the dining room before guests arrive are our favourites."),
  ("Is Laylak good for a small or intimate wedding?",
   "It suits couples who want a restaurant-style reception with a bright, modern room rather than a large banquet hall. Ask the restaurant about guest counts and private booking for your date."),
  ("Who photographed this Laylak Oakville wedding?",
   "This wedding was photographed by NA Studios, led by Amer Nabulsi, a wedding photographer serving Oakville, Burlington, Niagara, Mississauga and the GTA."),
 ],
},
{
 "slug": "pipers-heath-wedding-milton-kate-mohamed",
 "meta": "pipersheath_meta.json",
 "address": "5501 Trafalgar Rd, Milton",
 "ceremony": "Ring exchange at the reception",
 "intro": "Kate and Mohamed’s June wedding began with a quiet first look in a leafy backyard and finished under a tunnel of sparklers at Piper’s Heath Golf Club in Milton. In between came golf cart rides across the course, portraits by an old stone barn and a lone oak tree, a grand entrance with glowing LED drums, a ring exchange and a cake cutting beside windows full of green fairways. Here is how their day unfolded, plus our photographer’s guide to getting great photos at a Piper’s Heath wedding.",
 "guide_toc": [("photo-guide", "Piper’s Heath wedding photo guide"), ("planning", "Planning a wedding at Piper’s Heath Golf Club")],
 "cta_img": 23,
 "keywords": "Piper's Heath Golf Club wedding, Piper's Heath wedding photos, Milton golf course wedding, Milton wedding photographer, golf club wedding Halton, Oakville wedding photographer",
 "title": "Piper’s Heath Milton Wedding | Kate & Mohamed | NA Studios",
 "h1": "Kate &amp; Mohamed’s <em>Piper’s Heath</em> wedding in Milton",
 "desc": "A summer wedding at Piper’s Heath Golf Club in Milton: a backyard first look, portraits by the stone barn and old oak, glowing LED drums and a sparkler exit.",
 "card": "A summer golf club wedding in Milton with golf cart rides across the course, portraits by a stone barn and an old oak, LED drums and a sparkler send-off.",
 "couple": "Kate & Mohamed",
 "venue": "Piper’s Heath Golf Club",
 "city": "Milton",
 "city_page": "/mississauga-wedding-photographer/",
 "city_page_label": "Mississauga",
 "date_iso": "2022-06-19",
 "date_h": "June 19, 2022",
 "published": "2026-12-23",
 "season": "Summer",
 "hero": 1,
 "venue_place": {"@type": "Place", "name": "Piper's Heath Golf Club",
   "address": {"@type": "PostalAddress", "streetAddress": "5501 Trafalgar Road", "addressLocality": "Milton", "addressRegion": "ON", "postalCode": "L9E 0Z5", "addressCountry": "CA"}},
 "captions": [
  "Kate and Mohamed on a grassy hill at Piper’s Heath Golf Club in Milton under a wide summer sky",
  "Blush bridal heels resting on a weathered wooden window frame in the backyard",
  "The lace wedding gown and cathedral veil hanging from a wooden armoire",
  "The bride smiling beside white shutters in soft window light",
  "The bride in her long-sleeved lace gown holding a bouquet of blush roses and greenery by the window",
  "The bride sharing a warm hug with a family member in a black tuxedo by the window",
  "The first look in the backyard as the bride walks up behind the groom in his white tuxedo jacket",
  "A long embrace during the first look under the trees",
  "Kate and Mohamed face to face in the sunny backyard garden",
  "The bride riding to the portrait spots on a golf cart across the course",
  "A family portrait in front of the old stone barn at Piper’s Heath",
  "The Piper’s Heath reception room with crystal chandeliers, round tables and tall windows",
  "A centrepiece of pink roses and dahlias on a white table setting with silver chargers",
  "A three-tier buttercream wedding cake with blush roses in front of the window",
  "A black “Your seat awaits” seating chart sign on an easel",
  "The banquet room set for dinner, with navy chairs and windows looking out over the course",
  "A mirrored reflection portrait of the couple framed by red barn boards and blue sky",
  "Kate and Mohamed embracing in front of the weathered wooden barn doors",
  "Family helping the bride with her gown beside the golf carts and the barn",
  "The couple walking out of the tall grass on the course",
  "A golf cart carrying the newlyweds across a wooden bridge on the cart path, in black and white",
  "A close portrait with the veil wrapped around the couple",
  "Kate and Mohamed under the branches of a huge old oak tree on the golf course",
  "The lace back of the gown on the green as the couple share a quiet moment",
  "Holding hands in front of a wall of tall reeds",
  "The grand entrance into the reception, led by drummers with glowing LED drums",
  "The couple dancing in a circle of LED drummers under the crystal chandelier",
  "The groom lifted onto guests’ shoulders on the dance floor",
  "A slow dance on the wooden dance floor beneath the chandeliers",
  "A guest giving a speech by the window with flowers and the course behind him",
  "The groom sliding the ring onto the bride’s finger beside the cake table",
  "Cutting the wedding cake together in front of the head table",
  "A twilight portrait by the pond with a glowing lantern in the foreground",
  "A sparkler send-off as the newlyweds dance through a tunnel of guests, in black and white",
 ],
 "chapters": [
  ("venue", "Why Piper’s Heath works for a Milton wedding",
   """<p>Piper’s Heath Golf Club sits at 5501 Trafalgar Road in Milton, close to the Oakville and Mississauga borders. It is a public 18-hole course designed by Graham Cooke and opened in 2007, and its clubhouse doubles as a wedding venue: one banquet room, crystal chandeliers and tall windows that look straight out over the fairways.</p>
<p>For Kate and Mohamed, that meant a bright reception room with round tables, navy chairs and blush florals, plus a whole golf course of portrait locations a short cart ride away: an old stone barn, open fairways, tall grass and reeds, a wooden bridge and a pond.</p>""",
   [12, 16]),
  ("getting-ready", "Getting ready at home",
   """<p>The morning started at the house. We photographed the blush heels on an old wooden window frame in the backyard and the long-sleeved lace gown hanging from a wooden armoire with the veil draped beside it.</p>
<p>The bride got ready in soft light beside white shutters, then stepped into her gown and picked up a bouquet of blush roses, ranunculus and greenery for her first portraits by the window.</p>""",
   [2, 3, 4, 5]),
  ("first-look", "A first look in the backyard",
   """<p>Before leaving the house there was a long, emotional hug with family by the window. Then it was the groom’s turn: Mohamed waited in the backyard in his white tuxedo jacket while Kate walked up behind him under the trees.</p>
<p>The reveal turned into a long embrace, and a few quiet minutes in the garden gave us relaxed portraits of the two of them before the day got busy.</p>""",
   [6, 7, 8, 9]),
  ("arrival", "Golf carts and the stone barn",
   """<p>At Piper’s Heath, golf carts took the couple and their families out onto the course. Our first stop was the old stone barn, where its fieldstone walls and grey barn boards made a calm, neutral backdrop for family portraits.</p>""",
   [10, 11]),
  ("details", "Reception details",
   """<p>Inside, the room was ready before guests arrived: pink rose and dahlia centrepieces, silver chargers, a three-tier buttercream cake with blush roses in front of the window and a black “Your seat awaits” seating chart by the entrance. We always ask for a few minutes here before the doors open.</p>""",
   [13, 14, 15]),
  ("portraits", "Portraits across the golf course",
   """<p>The course gave us a different look every few minutes. We started at the barn, with a mirrored reflection shot and a close portrait against the weathered wooden doors, while family helped with the long lace train beside the golf carts.</p>
<p>From there we moved into the tall grass, across a wooden bridge on the cart path and up a grassy hill under a big, broken-cloud sky. A huge old oak tree stands alone on the course, and it made one of our favourite frames of the day, before we finished in front of a wall of tall reeds.</p>""",
   [17, 19, 18, 20, 21, 22, 1, 23, 24, 25]),
  ("reception", "A grand entrance with LED drums",
   """<p>The reception opened with a grand entrance led by drummers playing glowing LED drums. The drummers circled the couple on the dance floor under the crystal chandelier while guests clapped and filmed, and before long the groom was lifted up onto his friends’ shoulders.</p>""",
   [26, 27, 28]),
  ("dinner", "A slow dance and speeches",
   """<p>Once the room settled, Kate and Mohamed shared a slow dance on the wooden dance floor. Speeches followed from beside the windows, with flowers in the foreground and the green course glowing behind each speaker.</p>""",
   [29, 30]),
  ("rings", "Rings and cake",
   """<p>Later in the evening, the couple exchanged rings beside the cake table, with a family member holding the ring boxes on a silver tray. Then came the cake cutting, side by side in front of the head table and the window light.</p>""",
   [31, 32]),
  ("evening", "Twilight and sparklers",
   """<p>As the sun went down, we stepped out to the pond for a twilight portrait with a lantern glowing in the foreground. The night ended outside the clubhouse with a sparkler send-off, the newlyweds dancing through a tunnel of guests.</p>""",
   [33, 34]),
 ],
 "guide": """<h2 id="photo-guide">Piper’s Heath wedding photo guide</h2>
<p>These are the spots we plan around when photographing a wedding at Piper’s Heath Golf Club:</p>
<ul class="ticks">
<li><strong>The old stone barn:</strong> fieldstone walls and weathered barn doors give a neutral, textured backdrop that works for large family groups and close couple portraits alike.</li>
<li><strong>The lone oak tree:</strong> a huge old oak stands on its own on the course. Shoot it wide to show its scale, then come in close under the branches.</li>
<li><strong>Tall grass and reeds:</strong> the long grass and reeds along the course add soft texture and movement to portraits, especially later in the afternoon.</li>
<li><strong>Cart paths and bridges:</strong> a golf cart on the winding path or the wooden bridge makes a fun, story-telling frame, and the carts are the fastest way between spots.</li>
<li><strong>The pond at twilight:</strong> after sunset, the pond reflects the evening sky. Plan five minutes outside between dinner and dancing.</li>
<li><strong>The banquet room windows:</strong> tall windows bring in soft light for speeches, the ring exchange and the cake cutting, with the course visible behind.</li>
</ul>
<p>Timeline tip: in late June the sun sets close to 9 p.m. in Milton, so you have plenty of daylight for portraits on the course. Build in time for cart rides between locations, and ask the venue which parts of the course you can use while golfers are playing.</p>
<h2 id="planning">Planning a wedding at Piper’s Heath Golf Club</h2>
<p>Piper’s Heath is at 5501 Trafalgar Road in Milton, a short drive from Oakville and Mississauga. Wedding listings describe a single banquet room for up to 180 guests, exclusive use of the clubhouse and its patio for weddings, a private garden with a gazebo for ceremonies and a tent option as a rain backup. Packages, minimums and pricing change, so contact the venue directly to confirm details for your date.</p>
<p>For more photo locations and planning advice nearby, see our <a href="/oakville-wedding-photographer/">Oakville wedding photography guide</a> and <a href="/mississauga-wedding-photographer/">Mississauga wedding photography guide</a>.</p>""",
 "faq": [
  ("Where is Piper’s Heath Golf Club?",
   "Piper’s Heath Golf Club is at 5501 Trafalgar Road, Milton, Ontario L9E 0Z5, close to the Oakville and Mississauga borders."),
  ("How many guests can Piper’s Heath hold for a wedding?",
   "Wedding listings for Piper’s Heath describe one banquet room for up to 180 guests. Contact the venue directly to confirm capacity, minimums and pricing for your date."),
  ("What are the best photo spots at Piper’s Heath Golf Club?",
   "Our favourites are the old stone barn and its weathered doors, the lone oak tree on the course, the tall grass and reeds, the wooden bridge on the cart path and the pond at twilight."),
  ("Can you use golf carts for wedding photos at Piper’s Heath?",
   "Yes. Kate and Mohamed and their families rode golf carts between portrait spots on the course. Ask the venue how carts are arranged for your wedding and which areas are available."),
  ("Who photographed this Piper’s Heath wedding?",
   "This wedding was photographed by NA Studios, led by Amer Nabulsi, a wedding photographer serving Milton, Oakville, Mississauga, Burlington, Niagara and the GTA."),
 ],
},
{
 "slug": "mississauga-wedding-rinad-jafar",
 "meta": "rinadjafar_meta.json",
 "address": "5165 Dixie Rd, Mississauga",
 "ceremony": "Not shown in this feature",
 "intro": "Rinad and Jafar’s fall wedding in Mississauga moved from a white baby grand piano and a quiet first look in an empty ballroom to dramatic portraits on marble staircases, then back for a foggy grand entrance, drums, a sword cake cutting and a dance floor that stayed full late into the night. Here is how their day unfolded, plus our photographer’s tips for a ballroom wedding in Mississauga.",
 "guide_toc": [("photo-guide", "Mississauga ballroom wedding photo guide"), ("planning", "Planning a ballroom wedding in Mississauga")],
 "cta_img": 31,
 "keywords": "Mississauga wedding, Mississauga wedding photos, Mississauga ballroom wedding, Mississauga wedding photographer, banquet hall wedding Mississauga, fall wedding Mississauga",
 "title": "Mississauga Ballroom Wedding | Rinad & Jafar | NA Studios",
 "h1": "Rinad &amp; Jafar’s <em>Mississauga</em> ballroom wedding",
 "desc": "A fall ballroom wedding in Mississauga: a first look in the empty hall, portraits by a vault door, a foggy grand entrance, live drums and a packed dance floor.",
 "card": "A fall ballroom wedding in Mississauga with a first look in the empty hall, portraits on marble staircases and a grand entrance through the fog.",
 "headline": "Rinad & Jafar's Ballroom Wedding in Mississauga",
 "gallery_name": "Mississauga ballroom wedding photos – Rinad & Jafar",
 "crumb": "Rinad & Jafar, Mississauga",
 "crumb_schema": "Mississauga Wedding – Rinad & Jafar",
 "faq_h": "Mississauga ballroom wedding <em>FAQ</em>",
 "cta_h": "Planning a <em>Mississauga</em> wedding?",
 "cta_p": "We know the light, the timelines and the best photo spots in Mississauga’s ballrooms and banquet halls. Send us your date and we’ll reply with availability and a full collections guide.",
 "card_title": "Rinad & Jafar · Mississauga",
 "card_venue": "Ballroom wedding",
 "couple": "Rinad & Jafar",
 "venue": "Hillm Venues",
 "city": "Mississauga",
 "city_page": "/mississauga-wedding-photographer/",
 "date_iso": "2025-10-19",
 "date_h": "October 19, 2025",
 "published": "2026-12-29",
 "season": "Fall",
 "hero": 1,
 "venue_place": {"@type": "Place", "name": "Hillm Venues",
   "address": {"@type": "PostalAddress", "streetAddress": "5165 Dixie Road", "addressLocality": "Mississauga", "addressRegion": "ON", "postalCode": "L4W 4G1", "addressCountry": "CA"}},
 "captions": [
  "Rinad and Jafar on a sweeping staircase with a carved wooden railing, the bridal train spread across the steps",
  "The wedding gown hanging beside a white baby grand piano and a bouquet of white flowers",
  "Two wedding rings resting on the keys of the white piano",
  "Pearl-strap bridal shoes with crystal details, close up",
  "The bride’s lipstick being applied during wedding makeup",
  "The groom adjusting his cuffs in a black tuxedo with satin lapels",
  "The bride putting on her earrings in front of a mirror, wearing a tiara",
  "The groom smiling down at an open wooden ring box",
  "The groom waiting with his back turned in the empty ballroom before the first look",
  "The bride walking toward the groom across the ballroom in her beaded gown",
  "The first look: the groom turns as the bride reaches out to him",
  "A warm hug between the newlyweds after the first look",
  "The couple face to face beneath the ballroom’s ceiling of white light strips",
  "A portrait framed by crystal chandeliers above a gilded staircase",
  "The couple silhouetted in a glowing round vault doorway",
  "The bride and groom posed in front of a red-lit round vault door",
  "The bride walking up a long marble staircase, her train trailing behind",
  "A close embrace against a black background, cheek to cheek",
  "The newlyweds holding hands on the staircase as they look back toward the camera",
  "The couple walking down a city street lined with flags, in black and white",
  "The head table stage with tall white pillars, white florals and candles",
  "The ballroom set for the reception with white linens, floral centrepieces and a draped light ceiling",
  "A tiered cupcake stand surrounded by white roses",
  "The couple standing beside the seating chart, the white piano and white florals",
  "The grand entrance through low fog and spotlights",
  "A drummer in a red sash and checkered headscarf playing a hand drum among the guests",
  "The bride and groom dancing as drummers play around them",
  "The bride dancing in a circle of guests on a crowded dance floor",
  "The newlyweds seated on a white sofa at the head table between floral pillars",
  "Cutting the tall white wedding cake together with a sword",
  "The first dance in a cloud of fog, with sparklers and florals behind",
  "The first dance seen from below the ballroom’s crystal chandelier",
  "The bride dancing with friends, laughing on the dance floor",
 ],
 "chapters": [
  ("venue", "A ballroom wedding in Mississauga",
   """<p>Rinad and Jafar celebrated at Hillm Venues on Dixie Road in Mississauga, an event venue near Dixie and Eglinton, minutes from Highway 401. Its listing describes a Las Vegas-inspired grand ballroom for roughly 100 to 500 guests, smaller rooms for more intimate events, and catering from the chefs of its own restaurant.</p>
<p>In the photos, the ballroom’s signature is its ceiling: rows of white light strips and draped ribbons that gather toward a crystal chandelier, above round tables dressed in white. For this wedding, the head table sat on a stage of tall white pillars and white florals, with a white baby grand piano set near the entrance.</p>""",
   [22, 21]),
  ("getting-ready", "Getting ready by the white piano",
   """<p>The day began with details. The gown hung beside the white baby grand piano, the rings rested on its keys, and the pearl-strap bridal shoes waited nearby. The bride finished her makeup and put on her earrings and tiara at the mirror, while the groom fixed his cuffs and checked the ring box one last time.</p>""",
   [2, 3, 4, 5, 6, 7, 8]),
  ("first-look", "A first look in the empty ballroom",
   """<p>Before any guests arrived, the groom waited with his back turned in the middle of the empty ballroom. The bride walked across the floor toward him, reached out, and he turned around to a big smile and a long hug. Having the room to themselves made the moment calm and unhurried, and it gave us a clean, bright backdrop under the light-strip ceiling.</p>""",
   [9, 10, 11, 12, 13]),
  ("portraits", "Portraits on marble staircases",
   """<p>For portraits we went somewhere completely different: a heritage building with marble staircases, gilded railings, crystal chandeliers and a round steel vault door. The warm, low light let us build moody, cinematic frames, from the couple on a sweeping staircase to a silhouette in the glowing vault doorway and a close embrace against a black background.</p>
<p>We finished with a walk down a city street lined with flags, photographed in black and white.</p>""",
   [1, 14, 15, 16, 17, 18, 19, 20]),
  ("details", "Reception details",
   """<p>Back in Mississauga, the reception details were all in white: tall pillars and florals across the head table stage, floating candles along its front, a cupcake tower wrapped in white roses, and a seating chart beside the piano where the couple paused for a photo before the doors opened.</p>""",
   [23, 24]),
  ("entrance", "A grand entrance through the fog",
   """<p>Rinad and Jafar walked in through a carpet of low fog with spotlights sweeping the room. Drummers met them on the dance floor, and within minutes the couple were dancing in the middle of a circle of family and friends.</p>""",
   [25, 26, 27, 28]),
  ("cake", "Head table, cake and first dance",
   """<p>Between sets of dancing, the newlyweds took their seats on a white sofa at the head table. They cut the tall white cake together with a sword, then shared their first dance surrounded by fog, sparklers and florals, under the ballroom’s crystal chandelier.</p>""",
   [29, 30, 31, 32]),
  ("party", "Dancing into the night",
   """<p>The dance floor stayed full long after the first dance, with the bride laughing and dancing alongside her friends until the end of the night.</p>""",
   [33]),
 ],
 "guide": """<h2 id="photo-guide">Mississauga ballroom wedding photo guide</h2>
<p>These are the things we plan around when photographing a ballroom wedding in Mississauga:</p>
<ul class="ticks">
<li><strong>Use the empty room:</strong> a first look in the ballroom before guests arrive gives you privacy, clean backgrounds and time to enjoy it.</li>
<li><strong>Photograph the décor first:</strong> ask for a few minutes once the head table, centrepieces and florals are finished, before the doors open.</li>
<li><strong>Plan for fog and spotlights:</strong> low fog and moving lights look incredible for the entrance and first dance. Let your photographer know when they will start so we can position for them.</li>
<li><strong>Build in a portrait location:</strong> if your hall is mostly interior, a short drive to a heritage building, garden or city street adds variety to your gallery.</li>
<li><strong>Keep the details together:</strong> gather the gown, shoes, rings and jewellery in one spot so the detail photos are fast and consistent.</li>
</ul>
<p>Timeline tip: in mid-October the sun sets around 6:30 p.m. in Mississauga, so plan outdoor portraits for the afternoon and save the evening for indoor lighting, fog and the dance floor.</p>
<h2 id="planning">Planning a ballroom wedding in Mississauga</h2>
<p>Mississauga has a large choice of banquet halls and ballrooms, many of them close to Highway 401 and Pearson Airport, which makes travel easy for out-of-town guests. When you tour, ask about capacity for your guest count, in-house catering and décor packages, and whether fog machines, sparklers or live drums are allowed in the room.</p>
<p>For more Mississauga photo locations, permit tips and planning advice, see our <a href="/mississauga-wedding-photographer/">Mississauga wedding photography guide</a>.</p>""",
 "faq": [
  ("Where was Rinad and Jafar’s wedding reception?",
   "Their reception was held at Hillm Venues, 5165 Dixie Road in Mississauga, Ontario, near Dixie Road and Eglinton Avenue."),
  ("Where can we do a first look at a Mississauga banquet hall?",
   "The ballroom itself works well before guests arrive. Rinad and Jafar had their first look in the empty hall, which gave them privacy and a clean, bright backdrop."),
  ("Do fog and spotlights work for wedding photos?",
   "Yes. Low fog and moving spotlights made Rinad and Jafar’s grand entrance and first dance some of the most dramatic photos of the day. Tell your photographer when they will start so we can be in position."),
  ("When is the best time for outdoor portraits at a fall Mississauga wedding?",
   "In mid-October the sun sets around 6:30 p.m., so plan outdoor portraits for the afternoon and keep the evening for indoor reception photos."),
  ("Who photographed this Mississauga wedding?",
   "This wedding was photographed by NA Studios, led by Amer Nabulsi, a wedding photographer serving Mississauga, Oakville, Burlington, Niagara and the GTA."),
 ],
},
]

def build_post(p, meta):
    slug = p["slug"]; url = f"{DOMAIN}/featured-weddings/{slug}/"
    imgs = []
    for i, m in enumerate(meta):
        imgs.append(dict(m, cap=p["captions"][i], url=f"{DOMAIN}/featured-weddings/{slug}/img/{m['file']}.webp", rel=f"img/{m['file']}"))
    hero = imgs[p["hero"] - 1]
    def fig(n, wide=None):
        m = imgs[n - 1]
        w = m["orient"] == "l" if wide is None else wide
        return (f'<figure class="{"wide" if w else ""}"><img src="{m["rel"]}.webp" srcset="{m["rel"]}-800.webp 800w, {m["rel"]}.webp {m["w"]}w" '
                f'sizes="(max-width:560px) 100vw, {"1240px" if w else "620px"}" width="{m["w"]}" height="{m["h"]}" loading="lazy" decoding="async" '
                f'alt="{esc(m["cap"])}"><figcaption>{esc(m["cap"])}</figcaption></figure>')
    def gallery(nums):
        # landscapes go full width; portraits pair up
        out, port = [], []
        for n in nums:
            if imgs[n - 1]["orient"] == "p":
                port.append(n)
                if len(port) == 2: out += [fig(x, False) for x in port]; port = []
            else:
                out.append(fig(n, True))
        if port: out.append(fig(port[0], True))
        return '<div class="gal">' + "".join(out) + "</div>"

    chapters_html = ""
    for cid, h, body, nums in p["chapters"]:
        chapters_html += f'<section class="chapter" id="{cid}"><div class="read"><h2>{h}</h2>{body}</div>{gallery(nums)}</section>\n'
    toc = "".join(f'<li><a href="#{cid}">{esc(h)}</a></li>' for cid, h, _, _ in p["chapters"])
    toc += "".join(f'<li><a href="#{i}">{esc(t)}</a></li>' for i, t in p["guide_toc"]) + '<li><a href="#faq-title">FAQ</a></li>'
    faq_html = "".join(f'<details{" open" if i == 0 else ""}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for i, (q, a) in enumerate(p["faq"]))

    schema = {"@context": "https://schema.org", "@graph": [
      {"@type": "BlogPosting", "@id": url + "#article", "mainEntityOfPage": url,
       "headline": p.get("headline", f"{p['couple']}'s {p['venue']} Wedding in {p['city']}"),
       "description": p["desc"], "datePublished": p["published"], "dateModified": p["published"],
       "inLanguage": "en-CA", "image": [hero["url"]] + [m["url"] for m in imgs[1:6]],
       "author": {"@type": "Person", "name": "Amer Nabulsi", "jobTitle": "Wedding Photographer", "worksFor": {"@id": DOMAIN + "/#business"}},
       "publisher": {"@type": "Organization", "@id": DOMAIN + "/#business", "name": "NA Studios", "url": DOMAIN + "/"},
       "about": [p["venue_place"], {"@type": "Thing", "name": "Wedding photography"}],
       "contentLocation": p["venue_place"],
       "keywords": p.get("keywords", f"{p['venue']} wedding, {p['venue']} wedding photos, {p['city']} wedding photographer"),
       "articleSection": "Featured Weddings"},
      {"@type": "ImageGallery", "@id": url + "#gallery", "name": p.get("gallery_name", f"{p['venue']} wedding photos – {p['couple']}"),
       "associatedMedia": [{"@type": "ImageObject", "contentUrl": m["url"], "caption": m["cap"], "width": m["w"], "height": m["h"],
                            "creator": {"@type": "Organization", "name": "NA Studios"}, "copyrightHolder": {"@type": "Organization", "name": "NA Studios"},
                            "creditText": "NA Studios", "contentLocation": p["venue_place"]} for m in imgs]},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Featured Weddings", "item": DOMAIN + "/featured-weddings/"},
        {"@type": "ListItem", "position": 3, "name": p.get("crumb_schema", f"{p['venue']} Wedding – {p['couple']}"), "item": url}]},
      {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faq"]]},
    ]}

    page = head(p["title"], p["desc"], url, hero["url"], schema) + f"""
<body>
<a class="skip" href="#main">Skip to content</a>
{header()}
<main id="main">
<section class="loc-hero post-hero" aria-labelledby="page-title">
  <img src="img/{hero['file']}.webp" srcset="img/{hero['file']}-800.webp 800w, img/{hero['file']}.webp {hero['w']}w" sizes="100vw" width="{hero['w']}" height="{hero['h']}" fetchpriority="high" alt="{esc(hero['cap'])}">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li><a href="/featured-weddings/">Featured Weddings</a></li><li aria-current="page">{esc(p.get('crumb', p['venue']))}</li></ol></nav>
    <p class="eyebrow" style="color:#ebe3d6">Featured wedding · {esc(p['city'])}, Ontario</p>
    <h1 id="page-title">{p['h1']}</h1>
    <div class="meta-strip"><span>{esc(p['venue'])}</span><span>{esc(p['city'])}, ON</span><span><time datetime="{p['date_iso']}">{p['date_h']}</time></span><span>Photography: NA Studios</span></div>
  </div>
</section>

<section class="facts" aria-label="Wedding details">
  <dl class="wrap">
    <div><dt>Venue</dt><dd>{esc(p['venue'])}</dd></div>
    <div><dt>Location</dt><dd>{esc(p['address'])}</dd></div>
    <div><dt>Date</dt><dd>{p['date_h']}</dd></div>
    <div><dt>Ceremony</dt><dd>{esc(p['ceremony'])}</dd></div>
    <div><dt>Photography</dt><dd>NA Studios</dd></div>
  </dl>
</section>

<article class="story">
  <div class="read">
    <p>{p['intro']}</p>
    <nav class="toc" aria-label="In this story"><p>In this story</p><ol>{toc}</ol></nav>
    <div class="byline"><span>Photographed and written by <strong>Amer Nabulsi</strong>, NA Studios</span></div>
  </div>
{chapters_html}
  <div class="read chapter">{p['guide']}</div>
</article>

<section class="faq" aria-labelledby="faq-title">
  <div class="read">
    <p class="eyebrow">Questions couples ask</p>
    <h2 id="faq-title">{p.get('faq_h', esc(p['venue']) + ' wedding <em>FAQ</em>')}</h2>
    {faq_html}
  </div>
</section>

<section class="cta" aria-labelledby="cta-title">
  <img src="img/{imgs[p['cta_img']-1]['file']}-800.webp" alt="" width="800" loading="lazy">
  <div class="wrap">
    <p class="eyebrow" style="color:#b0916a">Now booking 2026 · 2027</p>
    <h2 id="cta-title">{p.get('cta_h', 'Getting married at <em>' + esc(p['venue']) + '</em>?')}</h2>
    <p>{p.get('cta_p', 'We know the light, the timeline and the best photo spots at ' + esc(p['venue']) + '. Send us your date and we’ll reply with availability and a full collections guide.')}</p>
    <a class="btn btn-light" href="/#contact">Check your date &rarr;</a>
  </div>
</section>

<nav class="related wrap" aria-label="More">
  <p class="eyebrow">Keep exploring</p>
  <ul>
    <li><a href="/featured-weddings/">More featured weddings</a></li>
    <li><a href="{p['city_page']}">{esc(p.get('city_page_label', p['city']))} wedding photographer</a></li>
    <li><a href="/oakville-wedding-photographer/">Oakville wedding photographer</a></li>
    <li><a href="/niagara-wedding-photographer/">Niagara wedding photographer</a></li>
  </ul>
</nav>
</main>
{footer()}
</body>
</html>
"""
    d = os.path.join(SITE, "featured-weddings", slug)
    open(os.path.join(d, "index.html"), "w").write(page)
    return dict(slug=slug, url=url, hero=hero, title=p.get("card_title", f"{p['couple']} · {p['venue']}"), card=p["card"], venue=p.get("card_venue", p["venue"]), city=p["city"], date_h=p["date_h"], published=p["published"])

def build_index(cards):
    url = f"{DOMAIN}/featured-weddings/"
    title = "Featured Weddings | Real Weddings in Burlington, Oakville & the GTA | NA Studios"
    desc = "Real weddings photographed by NA Studios at venues across Burlington, Oakville, Niagara and the GTA, with venue photo guides and planning tips."
    schema = {"@context": "https://schema.org", "@graph": [
      {"@type": "CollectionPage", "@id": url, "url": url, "name": "Featured Weddings", "description": desc, "inLanguage": "en-CA",
       "isPartOf": {"@id": DOMAIN + "/#website"},
       "mainEntity": {"@type": "ItemList", "itemListElement": [
         {"@type": "ListItem", "position": i + 1, "url": c["url"], "name": c["title"]} for i, c in enumerate(cards)]}},
      {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
        {"@type": "ListItem", "position": 2, "name": "Featured Weddings", "item": url}]}]}
    cards_html = "".join(f"""<a class="card" href="/featured-weddings/{c['slug']}/">
  <div class="ci"><img src="/featured-weddings/{c['slug']}/img/{c['hero']['file']}-800.webp" width="800" height="{round(800*c['hero']['h']/c['hero']['w'])}" loading="lazy" alt="{esc(c['hero']['cap'])}"></div>
  <p class="k">{esc(c['venue'])} · {esc(c['city'])} · {c['date_h']}</p>
  <h2>{esc(c['title'])}</h2>
  <p>{esc(c['card'])}</p>
</a>""" for c in cards)
    page = head(title, desc, url, cards[0]["hero"]["url"], schema) + f"""
<body>
<a class="skip" href="#main">Skip to content</a>
{header()}
<main id="main">
<section class="idx-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">Featured Weddings</li></ol></nav>
    <p class="eyebrow" style="color:#b0916a">Real weddings · NA Studios</p>
    <h1>Featured <em>weddings</em></h1>
    <p>Real weddings we’ve photographed across Burlington, Oakville, Niagara and the GTA. Each story includes the full gallery, the venue’s best photo spots and planning tips for couples getting married there.</p>
  </div>
</section>
<section class="article"><div class="wrap cards">{cards_html}</div></section>
<section class="cta" aria-labelledby="cta-title">
  <div class="wrap">
    <p class="eyebrow" style="color:#b0916a">Now booking 2026 · 2027</p>
    <h2 id="cta-title">Your wedding could be <em>next</em></h2>
    <p>Tell us your date and venue and we’ll reply within a day with availability.</p>
    <a class="btn btn-light" href="/#contact">Check your date &rarr;</a>
  </div>
</section>
</main>
{footer()}
</body>
</html>
"""
    open(os.path.join(SITE, "featured-weddings", "index.html"), "w").write(page)

if __name__ == "__main__":
    cards = []
    for p in POSTS:
        meta = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), p["meta"])))
        cards.append(build_post(p, meta))
    cards.sort(key=lambda c: c["published"], reverse=True)
    build_index(cards)
    print("built", [c["slug"] for c in cards])
