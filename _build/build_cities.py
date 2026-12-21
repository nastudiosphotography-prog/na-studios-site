#!/usr/bin/env python3
"""Generates NA Studios city landing pages into the site folder."""
import json, os, sys, html

SITE = sys.argv[1]
DOMAIN = "https://www.nastudiosphotography.ca"
B = "https://images-pw.pixieset.com/site/2MlMZX/"
IMG = {
 "hall":    ("0a3Qmm/slider1-5e0c0db8-2500.jpg", 1894, 1350, "Bride and groom embracing in a grand candlelit hall"),
 "party":   ("laWeK5/slider2-acbb8f4b-2500.jpg", 1894, 1350, "Bridal party celebrating with the couple"),
 "vine":    ("GMp9wx/slider8-b6ff97cb-2500.jpg", 1894, 1350, "Bride and groom among vineyard rows"),
 "car":     ("bWbj08/Amer_Nabulsi-8-bc0713c7-60df71af-1500.jpg", 1500, 1000, "Wedding couple beside a vintage white car"),
 "marina":  ("xP9wJVP/waterfront-centre-hamilton-wedding-chris-lina-090-4925ba5f-1000.jpg", 1000, 666, "Couple at sunset beside a lakeside marina"),
 "garden":  ("3nMV3v/Photo-69-af2613bd-1000.jpg", 1000, 666, "Guests cheering as the couple celebrate at a garden ceremony"),
 "court":   ("Kvpanp/Photo-23-816b422b-1000.jpg", 1000, 667, "Groom and bride in a garden courtyard"),
 "night":   ("AqnaPz/slider3-8968d21a-2500.jpg", 900, 1350, "Groom lifting bride under evening sparkle lights"),
 "stairs":  ("ZKVp7W/slider5-28ad940a-2500.jpg", 900, 1350, "Couple on stone steps with a cascading lace dress"),
 "veil":    ("qLaolp/slider7-06c39818-2500.jpg", 900, 1350, "Bride with a cathedral veil against a brick wall"),
 "concrete":("r9ak36/slider6-da1a16f9-2500.jpg", 900, 1350, "Modern editorial wedding portrait on a concrete stairway"),
 "sunset":  ("kQ7ojX/slider4-7bdf50e9-2500.jpg", 900, 1350, "Couple kissing in a sunlit field at golden hour"),
}

def img(key, cls="", eager=False, alt_extra=""):
    p, w, h, alt = IMG[key]
    a = alt + (", " + alt_extra if alt_extra else "") + " — NA Studios wedding photography"
    load = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ""
    return f'<img{c} src="{B}{p}" alt="{html.escape(a)}" width="{w}" height="{h}" {load}>'

COLLECTIONS = """
<table>
  <thead><tr><th>Collection</th><th>Price (CAD)</th><th>What's included</th></tr></thead>
  <tbody>
    <tr><td>The Essential</td><td class="num">$2,900</td><td>8 hours of coverage, online gallery with full-resolution images</td></tr>
    <tr><td>The Signature</td><td class="num">$4,500</td><td>Extended coverage, online gallery with full-resolution images</td></tr>
    <tr><td>The Legacy</td><td class="num">$5,900</td><td>Up to 12 hours, second photographer, engagement session, 12×12 fine-art album</td></tr>
  </tbody>
</table>"""

CITIES = [
# ------------------------------------------------------------------ BURLINGTON
{
 "slug": "burlington-wedding-photographer",
 "city": "Burlington",
 "title": "Burlington Wedding Photographer | RBG & Lakefront | NA Studios",
 "desc": "Burlington wedding photographer for Royal Botanical Gardens, Paletta Mansion and lakefront weddings. Photo spots, permits, costs and tips. From $2,900.",
 "h1": "Burlington <em>wedding</em> photographer",
 "lede": "Modern, editorial wedding photography for Burlington couples, from the rose gardens at Royal Botanical Gardens to golden hour on the Lake Ontario shoreline.",
 "hero": "marina",
 "quick": [("Collections from", "$2,900", "8 to 12 hours of coverage"),
           ("Most-asked photo spot", "Royal Botanical Gardens", "Permit required"),
           ("Lakefront favourite", "Paletta Mansion", "14 acres on the lake"),
           ("Best light", "Golden hour by the lake", "Late evening in summer")],
 "body": """
<section>
  <h2>Wedding photography in <em>Burlington</em></h2>
  <p>Burlington gives couples a rare mix in one short drive: formal gardens, a long public waterfront and the Niagara Escarpment rising behind the city. That variety is why so many couples plan their portraits here even when the reception is somewhere else in Halton or Hamilton.</p>
  <p>NA Studios photographs Burlington weddings with a modern, editorial style. We plan your portrait time around the light and the venue, keep family photos fast and organized, and leave room for the unplanned moments that end up being everyone's favourites.</p>
</section>

<section>
  <h2>Best wedding photo locations in Burlington</h2>

  <div class="spot">
    <p class="meta">Gardens · Permit required</p>
    <h3>Royal Botanical Gardens (Hendrie Park &amp; the Rose Garden)</h3>
    <p>Royal Botanical Gardens calls itself the largest botanical garden in Canada, and it sits right between Burlington and Hamilton. The RBG Centre side at 680 Plains Road West is outdoor-only for permit photos and is known for the Rose Garden, architectural structures and water features, with free parking. RBG has five garden areas for wedding photos, and you choose one when you book.</p>
    <p>Permits are required for any professional photo session on RBG grounds, and pricing changes by garden, day of the week and group size. Timeslots are released in stages around weddings booked at RBG, and more open up about 30 days before the date, so check again if your slot shows as unavailable.</p>
  </div>

  <div class="spot">
    <p class="meta">Historic estate · Lakefront</p>
    <h3>Paletta Mansion &amp; Paletta Lakefront Park</h3>
    <p>Paletta Mansion sits on 14 acres of lakefront in Burlington. Couples who book the mansion for their wedding get exclusive use of the house and preferred use of Paletta Lakefront Park, so getting-ready photos, the ceremony and portraits can all happen in one place. The shoreline rocks are also a favourite for engagement sessions. See a full real wedding there in our <a href="/featured-weddings/paletta-mansion-wedding-burlington-shady-christine/">Paletta Mansion wedding feature</a>.</p>
  </div>

  <div class="spot">
    <p class="meta">Waterfront · Downtown</p>
    <h3>Spencer Smith Park &amp; the Brant Street Pier</h3>
    <p>Downtown Burlington's waterfront gives you open sky, the lake and long leading lines on the pier. It photographs best close to sunset, when the light is low and the crowds thin out. Plan a short walk between spots rather than a long session in one place.</p>
  </div>

  <div class="spot">
    <p class="meta">Escarpment · Fall colour</p>
    <h3>The Niagara Escarpment</h3>
    <p>For something wilder, the escarpment north of the city adds cliffs, trails and big fall colour. Conservation areas run their own booking and photography rules, so we confirm access for your date before we add a stop.</p>
  </div>
</section>

<div class="band-imgs">{img1}{img2}{img3}</div>

<section>
  <h2>Do you need a permit for wedding photos in Burlington?</h2>
  <p>Often, yes. Royal Botanical Gardens requires a paid permit for every professional session, wedding or engagement. The City of Burlington also runs a photography-in-parks booking program for city sites, and private venues set their own rules for their grounds. If you're married at a venue, photos on its property are usually covered by your booking.</p>
  <p>We help every couple choose locations, and we tell you exactly which permits to book and when, so nothing is a surprise on the day.</p>
  <p class="note">Permit fees and booking windows change. Always confirm on the venue's or city's official page before you pay.</p>
</section>

<section>
  <h2>How much does a wedding photographer cost in Burlington?</h2>
  <p>Most couples in Ontario budget roughly $2,500 to $4,500 for a wedding photographer, and full-day coverage from an established studio usually sits at the upper end of that range or above. What moves the price is mainly hours of coverage, a second photographer, an engagement session and albums.</p>
  <p>Our Burlington wedding collections:</p>
  {collections}
</section>

<section>
  <h2>Planning tips for a Burlington wedding</h2>
  <ul class="ticks">
    <li>In June and July the sun sets close to 9 p.m., so slip out for 15 minutes of golden-hour portraits between dinner and speeches.</li>
    <li>The lakefront is windy. Bring a few bobby pins, a backup plan for veils and a calm spot out of the wind for family photos.</li>
    <li>RBG's gardens change through the season, with roses in early summer and big colour in fall. Tell us your date and we'll suggest the garden that will look best.</li>
    <li>Book your photo permit as soon as your timeline is set. Popular Saturday slots go first.</li>
  </ul>
</section>
""",
 "faq": [
  ("Do I need a permit to take wedding photos at Royal Botanical Gardens?",
   "Yes. Royal Botanical Gardens requires a permit for any professional photography on its grounds, including weddings and engagements. The price depends on the garden, the day of the week and your group size, and you book it online."),
  ("How much does a wedding photographer cost in Burlington?",
   "Most Ontario couples spend roughly $2,500 to $4,500 on wedding photography. NA Studios collections for Burlington weddings start at $2,900 for 8 hours, with The Signature at $4,500 and The Legacy at $5,900."),
  ("Where are the best places for wedding photos in Burlington?",
   "Royal Botanical Gardens, Paletta Mansion and Paletta Lakefront Park, Spencer Smith Park and the Brant Street Pier, and the Niagara Escarpment are the most popular choices. We plan the route so you spend more time in front of the camera than in the car."),
  ("When is the best time of day for wedding photos in Burlington?",
   "The hour before sunset gives the softest light on the lake. In early summer that is roughly 8 to 9 p.m., so many couples step away from the reception for a short golden-hour session."),
  ("How far in advance should we book a Burlington wedding photographer?",
   "Most couples book 9 to 18 months ahead, and Saturdays from May to October fill first. NA Studios is currently booking 2026 and 2027 weddings."),
  ("Do you offer wedding videography in Burlington?",
   "Yes. NA Studios offers wedding film alongside photography, so one team covers both and your photos and film share the same look."),
 ],
 "band": ["sunset", "court", "veil"],
 "cta_img": "stairs",
},
# ------------------------------------------------------------------ OAKVILLE
{
 "slug": "oakville-wedding-photographer",
 "city": "Oakville",
 "title": "Oakville Wedding Photographer | Gairloch Gardens | NA Studios",
 "desc": "Oakville wedding photographer for Gairloch Gardens, Erchless Estate and Bronte. Photo spots, permit rules, pricing and tips. From $2,900.",
 "h1": "Oakville <em>wedding</em> photographer",
 "lede": "Elegant, editorial wedding photography for Oakville couples, from the rose gardens at Gairloch to the historic harbour and Bronte's waterfront.",
 "hero": "car",
 "quick": [("Collections from", "$2,900", "8 to 12 hours of coverage"),
           ("Most-asked photo spot", "Gairloch Gardens", "Permit required"),
           ("Permit booking window", "Up to 45 days ahead", "Town of Oakville parks"),
           ("Peak bloom", "June to September", "Annual beds at Gairloch")],
 "body": """
<section>
  <h2>Wedding photography in <em>Oakville</em></h2>
  <p>Oakville is made for classic portraits: lakeside estates, carefully kept gardens and a historic downtown on Lakeshore Road. It suits couples who want something timeless and polished without losing warmth and real emotion.</p>
  <p>NA Studios photographs Oakville weddings with a modern editorial eye. We plan your portraits around the town's permit windows and the light, so your day stays relaxed.</p>
</section>

<section>
  <h2>Best wedding photo locations in Oakville</h2>

  <div class="spot">
    <p class="meta">Lakeside gardens · Permit required</p>
    <h3>Gairloch Gardens</h3>
    <p>Gairloch Gardens sits south of Lakeshore Road near Morrison Road, with Lake Ontario views and large rose gardens. Its 15,000 annuals bloom from June to September, which makes it one of the most requested wedding photo spots in Halton. A town permit is required for wedding photos, and parking is limited to about 35 spaces.</p>
  </div>

  <div class="spot">
    <p class="meta">Historic estate · Harbour views</p>
    <h3>Erchless Estate (Oakville Museum)</h3>
    <p>Erchless Estate overlooks Oakville Harbour and has historic gardens, including a rock garden. It's a popular spot for wedding photography (permit required). Parking is limited to 12 spaces, so we usually suggest arriving in one or two cars.</p>
  </div>

  <div class="spot">
    <p class="meta">Waterfront · Ceremony site</p>
    <h3>Bronte Heritage Waterfront Park &amp; the Butterfly Gazebo</h3>
    <p>The Butterfly Gazebo at Bronte Heritage Waterfront Park is one of the town's outdoor ceremony sites and suits small, intimate weddings. Ceremony requests there are accepted no earlier than 90 days before the date.</p>
  </div>

  <div class="spot">
    <p class="meta">Restaurant · Intimate receptions</p>
    <h3>Laylak Lebanese Cuisine</h3>
    <p>Laylak is a Lebanese restaurant at 1515 Rebecca Street in south Oakville, and a good fit for a ring exchange or a smaller reception. See a full real wedding there in our <a href="/featured-weddings/laylak-wedding-oakville-alyassar-mustafa/">Laylak Oakville wedding feature</a>.</p>
  </div>

  <div class="spot">
    <p class="meta">Indoor option</p>
    <h3>Oakville Municipal Greenhouse &amp; Conservatory</h3>
    <p>For a rain plan or a winter wedding, the town's greenhouse can be booked for photography sessions and ceremonies through a facility booking request.</p>
  </div>
</section>

<div class="band-imgs">{img1}{img2}{img3}</div>

<section>
  <h2>Do you need a permit for wedding photos in Oakville?</h2>
  <p>Yes, at the town's designated photo locations. The Town of Oakville allows photography at a number of parks, and you can reserve specific locations online up to 45 days before your date. Gairloch Gardens and Erchless Estate both need a permit for wedding photography.</p>
  <p>Outdoor wedding ceremonies in town parks are booked in two-hour slots that cover setup, the ceremony, photos and cleanup. Staking anything into the ground isn't allowed. There are no washrooms at Gairloch Gardens or Erchless Estate, so plan a quick stop beforehand.</p>
  <p class="note">Town rules and fees change each season. Confirm on oakville.ca before you book.</p>
</section>

<section>
  <h2>How much does a wedding photographer cost in Oakville?</h2>
  <p>Across Ontario most couples spend about $2,500 to $4,500 on wedding photography. Coverage length, a second photographer and albums make the biggest difference. Here's how our Oakville collections compare:</p>
  {collections}
</section>

<section>
  <h2>Planning tips for an Oakville wedding</h2>
  <ul class="ticks">
    <li>The 45-day booking window opens fast for summer Saturdays. Set a reminder and book on day one.</li>
    <li>Parking at Gairloch and Erchless is tight, so a shuttle or carpool for the wedding party saves time.</li>
    <li>For a June to September wedding, Gairloch's flower beds are at their fullest. For spring dates, the harbour and downtown streets often photograph better.</li>
    <li>Keep the group small at public gardens. Other visitors share the space, and smaller groups move faster.</li>
  </ul>
</section>
""",
 "faq": [
  ("Do you need a permit for wedding photos at Gairloch Gardens?",
   "Yes. Gairloch Gardens is a Town of Oakville photography location and a permit is required for wedding photos. You can reserve photography locations online up to 45 days before your date."),
  ("How much does a wedding photographer cost in Oakville?",
   "Most Ontario couples spend about $2,500 to $4,500 on wedding photography. NA Studios collections start at $2,900 for 8 hours of coverage, up to $5,900 for The Legacy with up to 12 hours, a second photographer, an engagement session and an album."),
  ("Where can we take wedding photos in Oakville?",
   "Popular choices are Gairloch Gardens, Erchless Estate overlooking Oakville Harbour, Bronte Heritage Waterfront Park and downtown Oakville along Lakeshore Road. The municipal greenhouse is a good indoor option."),
  ("Can we have an outdoor wedding ceremony in an Oakville park?",
   "Yes, at select town locations such as the Butterfly Gazebo at Bronte Heritage Waterfront Park. Ceremonies are booked in two-hour slots, and Bronte requests are accepted no earlier than 90 days in advance."),
  ("When do the flowers bloom at Gairloch Gardens?",
   "The annual beds at Gairloch Gardens bloom from June to September, with the rose gardens adding colour through early summer."),
  ("How far in advance should we book an Oakville wedding photographer?",
   "Most couples book 9 to 18 months ahead. Summer Saturdays fill first, and NA Studios is now booking 2026 and 2027 weddings."),
 ],
 "band": ["garden", "stairs", "night"],
 "cta_img": "veil",
},
# ------------------------------------------------------------------ NIAGARA-ON-THE-LAKE
{
 "slug": "niagara-wedding-photographer",
 "city": "Niagara-on-the-Lake",
 "title": "Niagara-on-the-Lake Wedding Photographer | NA Studios",
 "desc": "Niagara-on-the-Lake wedding photographer for winery and vineyard weddings. Photo spots, winery photo passes, permits and planning tips. From $2,900.",
 "h1": "Niagara-on-the-Lake <em>wedding</em> photographer",
 "lede": "Vineyard ceremonies, lakeside gazebos and a historic Old Town. Modern wedding photography for couples marrying in Niagara wine country.",
 "hero": "vine",
 "quick": [("Collections from", "$2,900", "8 to 12 hours of coverage"),
           ("Signature backdrop", "The vineyard rows", "Winery permission needed"),
           ("Lakeside icon", "Queen's Royal Park gazebo", "45 Front Street"),
           ("Peak season", "Harvest, Sept–Oct", "Full vines, warm light")],
 "body": """
<section>
  <h2>Wedding photography in <em>Niagara-on-the-Lake</em></h2>
  <p>Niagara-on-the-Lake is one of the most photographed wedding destinations in Ontario, and it earns it: rows of vines running to the horizon, a lakefront Old Town and soft evening light over the water. Couples come from across the GTA to marry here.</p>
  <p>NA Studios has photographed weddings in Niagara wine country, most recently at Kurtz Orchards Marketplace. We know how to plan around winery rules, travel time between estates and that low, golden light that makes vineyard portraits glow.</p>
</section>

<section>
  <h2>Best wedding photo locations in Niagara-on-the-Lake</h2>

  <div class="spot">
    <p class="meta">Wineries · Private property</p>
    <h3>Vineyard estates</h3>
    <p>Marrying among the vines is the most common request in Niagara. Château des Charmes hosts vineyard ceremonies for up to 250 guests on a lawn overlooking its estate vines. The Hare Wine Co. hosts vineyard ceremonies for up to 130 and has a rustic barrel room. Konzelmann Estate Winery bills itself as Niagara's only lakefront winery, with views of Lake Ontario and the Toronto skyline. It sells photo passes for engagement and wedding sessions, starting at $199.95 for 90 minutes at the time of writing.</p>
  </div>

  <div class="spot">
    <p class="meta">Lakefront · Old Town</p>
    <h3>Queen's Royal Park gazebo</h3>
    <p>The gazebo at Queen's Royal Park, 45 Front Street, sits on a small rise overlooking Lake Ontario and was once a movie set. It's one of the most recognizable photo spots in town. The Town of Niagara-on-the-Lake rents the gazebo for wedding ceremonies, and it holds 10 to 12 people.</p>
  </div>

  <div class="spot">
    <p class="meta">Hotel gardens · River views</p>
    <h3>The Water View Garden at Queen's Landing &amp; the Gardens at Pillar and Post</h3>
    <p>Queen's Landing's Water View Garden overlooks the Niagara River and has a grand stone staircase. Pillar and Post's gardens host outdoor ceremonies a short walk from Old Town. Both are ideal when you're staying or celebrating on site.</p>
  </div>

  <div class="spot">
    <p class="meta">Streets · Heritage</p>
    <h3>Historic Old Town</h3>
    <p>Queen Street's heritage storefronts, flower baskets and quiet side streets make an easy portrait walk between the ceremony and the reception.</p>
  </div>
</section>

<div class="band-imgs">{img1}{img2}{img3}</div>

<section>
  <h2>Do you need permission for wedding photos at Niagara wineries?</h2>
  <p>Yes. Wineries are private property, so photos on the grounds need the winery's permission, and many sell photo passes. If your ceremony or reception is at the winery, portraits on site are usually part of your booking. Ask your coordinator which areas are open to you.</p>
  <p>Public land has its own rules. The town rents the Queen's Royal Park gazebo through its bookings office. Niagara Parks requires permits for commercial photography along the Parkway, doesn't accept same-day permit requests and doesn't allow recreational drones on its property.</p>
  <p class="note">Winery pass prices and municipal rules change. Always confirm with the property before your date.</p>
</section>

<section>
  <h2>How much does a Niagara wedding photographer cost?</h2>
  <p>Most Ontario couples spend roughly $2,500 to $4,500 on wedding photography. For Niagara, longer coverage is worth it, because travel between estates, golden-hour portraits in the vines and late receptions all add time. Our collections:</p>
  {collections}
</section>

<section>
  <h2>Planning tips for a Niagara-on-the-Lake wedding</h2>
  <ul class="ticks">
    <li>September and October are harvest season, with full vines, warm light and busy wineries. Book venues and hotels early.</li>
    <li>Vineyard rows look best in the last hour before sunset. Build that hour into your timeline.</li>
    <li>Allow 10 to 20 minutes between estates. Country roads and tasting-room traffic add up on Saturdays.</li>
    <li>Plan photos for guests who are travelling in from Toronto and the GTA, and leave buffer time for arrivals.</li>
  </ul>
</section>
""",
 "faq": [
  ("Can you take wedding photos at Niagara wineries?",
   "Yes, with permission. Wineries are private property, so you need the winery's approval or a paid photo pass. Konzelmann Estate Winery, for example, sells photo passes starting at $199.95 for 90 minutes. If your wedding is at the winery, photos on site are usually included."),
  ("Where are the best wedding photo spots in Niagara-on-the-Lake?",
   "Vineyard rows at estates such as Château des Charmes and The Hare Wine Co., the Queen's Royal Park gazebo on Lake Ontario, the Water View Garden at Queen's Landing, the Gardens at Pillar and Post, and Old Town's Queen Street."),
  ("Can we get married at the Queen's Royal Park gazebo?",
   "Yes. The Town of Niagara-on-the-Lake rents the gazebo at 45 Front Street for wedding ceremonies. It holds 10 to 12 people, which suits elopements and very small weddings."),
  ("How much does a Niagara wedding photographer cost?",
   "Most Ontario couples budget about $2,500 to $4,500 for photography. NA Studios collections start at $2,900, and many Niagara couples choose longer coverage because of travel between locations."),
  ("When is the best time of year for a vineyard wedding in Niagara?",
   "Late summer through harvest, roughly August to October, when the vines are full and the light is warm. Spring weddings have fresh green vines and quieter estates."),
  ("Can we use a drone for wedding photos in Niagara?",
   "Niagara Parks doesn't allow recreational drones on its property, and private wineries set their own rules. We confirm drone permission with each location before planning aerial shots."),
 ],
 "band": ["sunset", "garden", "night"],
 "cta_img": "vine",
},
# ------------------------------------------------------------------ MISSISSAUGA
{
 "slug": "mississauga-wedding-photographer",
 "city": "Mississauga",
 "title": "Mississauga Wedding Photographer | Kariya Park | NA Studios",
 "desc": "Mississauga wedding photographer for Kariya Park, Adamson Estate and lakefront weddings. Permit rules, locations and pricing. From $2,900.",
 "h1": "Mississauga <em>wedding</em> photographer",
 "lede": "From the Japanese garden at Kariya Park to lakeside heritage estates in Lakeview. Modern, editorial wedding photography for Mississauga couples.",
 "hero": "garden",
 "quick": [("Collections from", "$2,900", "8 to 12 hours of coverage"),
           ("City permit block", "90 minutes", "Designated photo sites"),
           ("Book ahead (residents)", "Up to 10 months", "Non-residents: 2 months"),
           ("Spring favourite", "Kariya Park", "Cherry blossoms")],
 "body": """
<section>
  <h2>Wedding photography in <em>Mississauga</em></h2>
  <p>Mississauga weddings are often big, joyful and full of family, and they're usually held at large banquet venues. Great photos here come down to planning: a nearby garden or lakefront stop for portraits, a fast family-photo list and a photographer who's calm in a busy room.</p>
  <p>NA Studios brings a modern, editorial style to Mississauga weddings. We plan your portrait stop near your venue so you aren't losing an hour to traffic.</p>
</section>

<section>
  <h2>Best wedding photo locations in Mississauga</h2>

  <div class="spot">
    <p class="meta">Japanese garden · City Centre</p>
    <h3>Kariya Park</h3>
    <p>Kariya Park is a Japanese garden near Square One in the heart of Mississauga, with bridges, ponds and pathways. In spring its cherry blossoms are one of the most popular backdrops in the GTA, and it's an easy stop on the way to many city-centre venues.</p>
  </div>

  <div class="spot">
    <p class="meta">Heritage estate · Lakeview</p>
    <h3>Adamson Estate</h3>
    <p>Adamson Estate is a heritage property in the Lakeview neighbourhood, on land once part of a 300-acre grant, with a manor house built in 1919–1920. Its lawns, historic buildings and Lake Ontario shoreline give you a classic, quiet setting close to the city.</p>
  </div>

  <div class="spot">
    <p class="meta">Waterfront · Skyline</p>
    <h3>Jack Darling Park</h3>
    <p>Jack Darling Park has a waterfront, beach access and a view of the Toronto skyline from the shoreline boulders. It's especially good for engagement sessions.</p>
  </div>

  <div class="spot">
    <p class="meta">Nature · Credit River</p>
    <h3>The Riverwood Conservancy &amp; Harding Waterfront Estate</h3>
    <p>For woodland trails and gardens, the Riverwood Conservancy along the Credit River feels miles from the city. Harding Waterfront Estate offers an elegant lakefront mansion setting.</p>
  </div>
</section>

<div class="band-imgs">{img1}{img2}{img3}</div>

<section>
  <h2>Do you need a permit for wedding photos in Mississauga?</h2>
  <p>Yes. The City of Mississauga requires a permit for wedding photos in city facilities and parks, including arenas, community centres, parks, museums and City Hall. Permits are only issued for the city's designated photography sites, and each permit gives you a 90-minute block.</p>
  <p>Mississauga residents can reserve up to 10 months ahead on a first-come, first-served basis. Non-residents can book two months in advance. You apply through the city's facility rental or park permit request form.</p>
  <p class="note">Fees and site lists change. Confirm on mississauga.ca before booking.</p>
</section>

<section>
  <h2>How much does a wedding photographer cost in Mississauga?</h2>
  <p>Most Ontario couples spend roughly $2,500 to $4,500 on wedding photography. Bigger guest counts and longer receptions are common in Mississauga, which is why many couples choose a second photographer. Our collections:</p>
  {collections}
</section>

<section>
  <h2>Planning tips for a Mississauga wedding</h2>
  <ul class="ticks">
    <li>Your city permit is 90 minutes including arrival and departure. Keep the group on schedule with a family-photo list prepared in advance.</li>
    <li>Cherry blossom season is short and weather-dependent. Have a backup location ready if you're booking spring photos at Kariya Park.</li>
    <li>For large wedding parties, a second photographer can capture getting-ready at two homes at the same time.</li>
    <li>Choose a portrait location within 10 to 15 minutes of your venue to keep the cocktail hour stress-free.</li>
  </ul>
</section>
""",
 "faq": [
  ("Do you need a permit to take wedding photos in Mississauga parks?",
   "Yes. The City of Mississauga requires a permit for wedding photos in city parks and facilities, and only at its designated photography sites. Each permit covers a 90-minute block."),
  ("How far in advance can we book a Mississauga photo permit?",
   "Mississauga residents can book up to 10 months in advance on a first-come, first-served basis. Non-residents can book two months in advance."),
  ("Where are the best wedding photo locations in Mississauga?",
   "Kariya Park near Square One, Adamson Estate in Lakeview, Jack Darling Park on the waterfront, the Riverwood Conservancy along the Credit River and Harding Waterfront Estate."),
  ("How much does a wedding photographer cost in Mississauga?",
   "Most Ontario couples spend about $2,500 to $4,500. NA Studios collections start at $2,900, and The Legacy at $5,900 includes up to 12 hours with a second photographer."),
  ("When do the cherry blossoms bloom at Kariya Park?",
   "Usually for a short window in spring, often late April to early May, depending on the weather. We keep a backup plan ready because peak bloom can shift by a week or more."),
  ("Do you photograph large Mississauga weddings and banquet halls?",
   "Yes. We plan coverage for large guest counts, including a second photographer, efficient family photos and lighting for indoor receptions."),
 ],
 "band": ["party", "court", "concrete"],
 "cta_img": "night",
},
# ------------------------------------------------------------------ TORONTO
{
 "slug": "toronto-wedding-photographer",
 "city": "Toronto",
 "title": "Toronto Wedding Photographer | Distillery & Casa Loma | NA Studios",
 "desc": "Toronto wedding photographer for downtown, Distillery District, Casa Loma and Toronto Island weddings. Permits, costs and planning tips. From $2,900.",
 "h1": "Toronto <em>wedding</em> photographer",
 "lede": "Cobblestone lanes, castle terraces and the skyline from the Island. Modern, editorial wedding photography for Toronto couples.",
 "hero": "party",
 "quick": [("Collections from", "$2,900", "8 to 12 hours of coverage"),
           ("Distillery permit", "$295 + HST", "2-hour session"),
           ("City park permits", "2-hour minimum", "Booked on the hour"),
           ("Typical Toronto budget", "$3,400–$7,300", "Full-day coverage")],
 "body": """
<section>
  <h2>Wedding photography in <em>Toronto</em></h2>
  <p>Toronto gives you more backdrops than any other city in Ontario: Victorian lanes, glass towers, a castle, waterfront parks and the skyline from across the harbour. The trade-off is logistics. Permits, traffic and timing matter more here than anywhere else.</p>
  <p>NA Studios photographs Toronto weddings with a modern, editorial style and a lot of planning behind the scenes. We map your photo stops, book the right permits and build buffers so the day never feels rushed.</p>
</section>

<section>
  <h2>Best wedding photo locations in Toronto</h2>

  <div class="spot">
    <p class="meta">Historic district · Permit required</p>
    <h3>The Distillery District</h3>
    <p>Cobblestones, brick warehouses and industrial details make the Distillery one of the most requested urban backdrops in the city. It's private property, and wedding photography needs a permit, currently $295 + HST for a two-hour session. Permits cover outdoor areas only, not shops, restaurants or patios, and you need to show your physical permit during the session. Weddings booked through Distillery Events are handled separately.</p>
  </div>

  <div class="spot">
    <p class="meta">Castle · Permit required</p>
    <h3>Casa Loma</h3>
    <p>Toronto's castle gives you terraces, gardens and grand interiors. Casa Loma requires a paid photography permit for professional shoots, charged on top of any venue rental, so we confirm the current policy and fee for your date when we plan your timeline.</p>
  </div>

  <div class="spot">
    <p class="meta">Skyline · City park</p>
    <h3>Toronto Island Park</h3>
    <p>For the classic skyline shot, Toronto Island Park is hard to beat. City wedding photography permits for the Island are limited to 30 people, at $173.36 for two hours (taxes included) at the time of writing. Factor in ferry timing when you plan.</p>
  </div>

  <div class="spot">
    <p class="meta">Gardens · Industrial</p>
    <h3>Edwards Gardens, Evergreen Brick Works &amp; downtown streets</h3>
    <p>Edwards Gardens and the Toronto Botanical Garden offer bridges, fountains and flower beds. Evergreen Brick Works pairs industrial textures with ravine greenery. For an editorial city look, the Financial District's architecture stays shaded even on bright days.</p>
  </div>
</section>

<div class="band-imgs">{img1}{img2}{img3}</div>

<section>
  <h2>Do you need a permit for wedding photos in Toronto?</h2>
  <p>At most popular spots, yes. City of Toronto parks require a permit for wedding ceremony photography, booked in two-hour minimum slots that start on the hour and are subject to park supervisor approval. Private landmarks such as the Distillery District and Casa Loma run their own paid permits.</p>
  <p>We include a location and permit plan in every Toronto booking, so you know what to reserve, when and for how long.</p>
  <p class="note">Permit fees listed here were current at the time of writing. Confirm on toronto.ca or with each property before you pay.</p>
</section>

<section>
  <h2>How much does a wedding photographer cost in Toronto?</h2>
  <p>Toronto prices run higher than the Ontario average. Recent Toronto guides put full-day wedding photography at roughly $3,400 to $7,300, with many packages including a second shooter and an online gallery. Our collections are a strong value for the GTA:</p>
  {collections}
</section>

<section>
  <h2>Planning tips for a Toronto wedding</h2>
  <ul class="ticks">
    <li>Build 20 to 30 minutes of travel buffer between stops. Downtown traffic and closures for events and festivals are common on summer weekends.</li>
    <li>Pick one or two photo locations close to your venue rather than a citywide tour.</li>
    <li>Book city park permits as soon as your date and timeline are set, and remember the two-hour minimum.</li>
    <li>Have a rain plan. Downtown lobbies, covered walkways and your venue's interiors can save the day.</li>
  </ul>
</section>
""",
 "faq": [
  ("How much does a wedding photographer cost in Toronto?",
   "Recent Toronto guides put full-day wedding photography at roughly $3,400 to $7,300. NA Studios collections start at $2,900 for 8 hours, with The Legacy at $5,900 including up to 12 hours, a second photographer, an engagement session and an album."),
  ("Do you need a permit for wedding photos in the Distillery District?",
   "Yes. The Distillery District requires a photography permit for wedding and engagement sessions, currently $295 + HST for two hours. It's valid only in outdoor areas, and you need to show the physical permit during your session."),
  ("Can you take wedding photos at Casa Loma?",
   "Yes, but Casa Loma requires a paid photography permit for professional shoots, charged separately from any venue rental. Check current pricing and availability with Casa Loma before your date."),
  ("Do you need a permit for wedding photos in Toronto parks?",
   "Yes for wedding photography at City of Toronto parks. Bookings are a minimum of two hours, start on the hour and need park supervisor approval. Toronto Island Park permits, for example, cover up to 30 people."),
  ("What are the best wedding photo locations in Toronto?",
   "The Distillery District, Casa Loma, Toronto Island Park for the skyline, Edwards Gardens and the Toronto Botanical Garden, Evergreen Brick Works and the Financial District."),
  ("How far in advance should we book a Toronto wedding photographer?",
   "Most couples book 9 to 18 months ahead, and peak-season Saturdays go first. NA Studios is now booking 2026 and 2027 weddings."),
 ],
 "band": ["concrete", "hall", "veil"],
 "cta_img": "night",
},
]

ALL = [(c["slug"], c["city"]) for c in CITIES]

def page(c):
    url = f'{DOMAIN}/{c["slug"]}/'
    hero_p, hw, hh, _ = IMG[c["hero"]]
    faq_schema = [{"@type": "Question", "name": q,
                   "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in c["faq"]]
    graph = {
      "@context": "https://schema.org",
      "@graph": [
        {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": c["title"],
         "description": c["desc"], "inLanguage": "en-CA",
         "isPartOf": {"@id": DOMAIN + "/#website"},
         "primaryImageOfPage": B + hero_p,
         "breadcrumb": {"@id": url + "#breadcrumb"}},
        {"@type": "BreadcrumbList", "@id": url + "#breadcrumb", "itemListElement": [
          {"@type": "ListItem", "position": 1, "name": "Home", "item": DOMAIN + "/"},
          {"@type": "ListItem", "position": 2, "name": f'{c["city"]} Wedding Photographer', "item": url}]},
        {"@type": "Service", "@id": url + "#service",
         "serviceType": "Wedding photography",
         "name": f'{c["city"]} Wedding Photography',
         "areaServed": {"@type": "City", "name": c["city"], "containedInPlace": {"@type": "AdministrativeArea", "name": "Ontario"}},
         "provider": {"@type": "LocalBusiness", "@id": DOMAIN + "/#business", "name": "NA Studios", "url": DOMAIN + "/"},
         "offers": {"@type": "AggregateOffer", "priceCurrency": "CAD", "lowPrice": "2900", "highPrice": "5900", "offerCount": "3"}},
        {"@type": "FAQPage", "@id": url + "#faq", "mainEntity": faq_schema},
      ]}
    quick = "".join(f'<div><dt>{a}</dt><dd>{b}<small>{s}</small></dd></div>' for a, b, s in c["quick"])
    faq_html = "".join(f'<details{" open" if i == 0 else ""}><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>'
                       for i, (q, a) in enumerate(c["faq"]))
    others = "".join(f'<li><a href="/{s}/">{n} wedding photographer</a></li>' for s, n in ALL if s != c["slug"])
    b1, b2, b3 = c["band"]
    body = (c["body"].replace("{collections}", COLLECTIONS)
            .replace("{img1}", img(b1)).replace("{img2}", img(b2)).replace("{img3}", img(b3)))
    city_e = html.escape(c["city"])
    return f"""<!DOCTYPE html>
<html lang="en-CA">
<head>
<!-- Google tag (Google Analytics) -->
<script async src="https://www.googletagmanager.com/gtm.js?id=GTM-T9QTSDNK"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
</script>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(c["title"])}</title>
<meta name="description" content="{html.escape(c["desc"])}">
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
<meta property="og:title" content="{html.escape(c["title"])}">
<meta property="og:description" content="{html.escape(c["desc"])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{B}{hero_p}">
<meta property="og:locale" content="en_CA">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preconnect" href="https://images-pw.pixieset.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant:ital,wght@0,400;0,500;1,400&family=Manrope:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">
<script type="application/ld+json">
{json.dumps(graph, ensure_ascii=False, indent=1)}
</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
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
</header>

<main id="main">
<section class="loc-hero" aria-labelledby="page-title">
  {img(c["hero"], eager=True)}
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><ol><li><a href="/">Home</a></li><li aria-current="page">{city_e}</li></ol></nav>
    <p class="eyebrow" style="color:#ebe3d6">NA Studios · Wedding Photography &amp; Film</p>
    <h1 id="page-title">{c["h1"]}</h1>
    <p class="lede">{c["lede"]}</p>
    <a class="btn btn-light" href="/#contact">Check your {city_e} wedding date &rarr;</a>
  </div>
</section>

<section class="quick" aria-label="{city_e} wedding photography at a glance">
  <dl class="wrap quick-grid">{quick}</dl>
</section>

<article class="article">
  <div class="read">
{body}
  </div>
</article>

<section class="faq" aria-labelledby="faq-title">
  <div class="read">
    <p class="eyebrow">Questions couples ask</p>
    <h2 id="faq-title">{city_e} wedding photography <em>FAQ</em></h2>
    {faq_html}
  </div>
</section>

<section class="cta" aria-labelledby="cta-title">
  {img(c["cta_img"])}
  <div class="wrap">
    <p class="eyebrow" style="color:#b0916a">Now booking 2026 · 2027</p>
    <h2 id="cta-title">Planning a <em>{city_e}</em> wedding?</h2>
    <p>Send us your date and venue and we'll reply with availability, a full collections guide and a photo-location plan for your day.</p>
    <a class="btn btn-light" href="/#contact">Enquire about your date &rarr;</a>
  </div>
</section>

<nav class="related wrap" aria-label="Other locations">
  <p class="eyebrow">We also photograph weddings in</p>
  <ul>{others}<li><a href="/featured-weddings/">Featured weddings</a></li></ul>
</nav>
</main>

<footer>
  <div class="wrap foot">
    <div>
      <a class="logo" href="/"><span class="logo-mark">NA</span><span class="logo-sub">Studios</span></a>
      <address>NA Studios · 114 Fair St, Hamilton, ON L9K 0A8<br><a href="mailto:amernabulsiphoto@gmail.com">amernabulsiphoto@gmail.com</a></address>
    </div>
    <p>&copy; 2026 NA Studios. Wedding photography &amp; film in {city_e} and across Ontario.</p>
  </div>
</footer>
</body>
</html>
"""

for c in CITIES:
    d = os.path.join(SITE, c["slug"])
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "index.html"), "w") as f:
        f.write(page(c))
    print("wrote", c["slug"])
