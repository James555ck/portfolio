"""Builds version 3 of the itsjames portfolio into index.html.

    python3 src/build_v3.py

White page, one huge name, and pictures that pop up under your finger on the
first screen. The trail pictures live in assets/trail/.
"""
import colorsys
import math
import pathlib

from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
INSTAGRAM = "https://instagram.com/itsjamescook"


def size(path):
    with Image.open(ROOT / path) as im:
        return im.size


def img(name, alt, extra=""):
    path = f"assets/{name}.jpg"
    w, h = size(path)
    return f'<img src="{path}" alt="{alt}" width="{w}" height="{h}" loading="lazy" decoding="async"{extra}>'


def card(art, name, line, note="", link="", wide=False):
    meta = f"<h3>{name}</h3><p>{line}</p>"
    if note:
        meta += f'<p class="note">{note}</p>'
    if link:
        meta += link
    return f'<article class="card{" wide" if wide else ""}">{art}<div class="meta">{meta}</div></article>'


def art(inner, cls="", style=""):
    return f'<div class="art {cls}" style="{style}">{inner}</div>'


def section(ident, title, inner):
    return (
        f'<section id="{ident}" aria-labelledby="{ident}-title">'
        f'<h2 id="{ident}-title">{title}</h2>\n'
        f"{inner}\n</section>\n"
    )


# Clothing
clothing = '<p class="statement">Garments, suppliers and decoration.</p>'

# Design
def film_card(src, label, name, line, back, tall=False, poster=None):
    shape, width, height = ("art tall", 1200, 1500) if tall else ("art", 1920, 1080)
    return (
        f'<figure class="card {"" if tall else "wide "}film">'
        f'<div class="{shape}" style="background:{back}">'
        f'<video muted loop playsinline preload="none" poster="assets/{poster or src}.jpg" width="{width}" height="{height}" aria-label="{label}">'
        f'<source src="assets/{src}.mp4" type="video/mp4"></video>'
        '<button type="button" class="play">Play film</button>'
        "</div>"
        f'<figcaption class="meta"><h3>{name}</h3><p>{line}</p></figcaption></figure>'
    )


film = film_card(
    "brochure-film",
    "A silent film of the Cottonridge 2027 brochure: pages circle the title, then the three ranges and three open spreads",
    "Cottonridge", "Trade brochure 2027", "#f1efea",
)
aspa_film = film_card(
    "aspa-film",
    "A silent film of the aspa website design: the home page, the Moxies, the watch builder, the lookbook and the phone screens",
    "aspa", "Brand and website", "#4f8b7d", tall=True, poster="aspa",
)
brocton_film = film_card(
    "brocton-film",
    "A silent animation of the Brocton mini mag: from the cover it pulls back to a moving wall of all the pages",
    "Brocton mini mag", "Social", "#17110d", tall=True,
)

photos = [
    "A wooden chair lit by a basement window",
    "Looking up a stone staircase towards an arched window",
    "A figure silhouetted in a tall doorway of a dark room",
    "A house under a large cloud, seen across water and reeds",
    "A small figure walking out of a dark stone passage into light",
    "Fan vaulting spreading from a single stone column",
    "A dark timber roof with hanging lanterns",
    "Visitors framed by a tall arched doorway",
]
photography = art("".join(img(f"photo-{i}", a) for i, a in enumerate(photos, 1)), "photos")

pages = [
    ("adv-cover", "Brochure cover reading Advocates Programme, Champion Brochure, over a close up of a black collar"),
    ("adv-showroom", "Brochure page headed Support for your showroom, with a clothing rail, roller banner, wall sign, mug, hangers and window stickers"),
    ("adv-samples", "Brochure page headed Win orders before you&rsquo;ve even quoted, beside a man in a pale hoodie in a desert landscape"),
    ("adv-pos", "A close up of a grey hoodie titled Champion Brochure, Request Your POS"),
]
advocate = art("".join(img(n, a) for n, a in pages), "pages")

behind = [
    "A model in a dusty pink hoodie, seen past a video camera and its monitor",
    "A model in a black zip top while a photographer lines up the shot",
    "A model in a navy hoodie, seen over a printed sheet held in the foreground",
    "A model in a navy hoodie on a studio backdrop with a small dog at his feet",
    "A model in a black hoodie turned away, with a photographer at the edge of the frame",
]
bts = art("".join(img(f"bts-{i}", a) for i, a in enumerate(behind, 1)), "bts")

ai_shots = [
    ("farm-crouch", "A man in a black polo crouching in a farm field in wellies, with Prostar set down the side"),
    ("collar-wide", "Close up of the collar on a black polo"),
    ("grey-hood", "Close up of the hood and stitching on a grey hoodie"),
    ("street", "A man in a washed teal sweatshirt on a street with a tram behind"),
    ("sea", "A man in a black polo and pale trousers on rocks by the sea"),
    ("cafe", "A woman in a cream hoodie leaning on a wall beside a cafe table"),
    ("red-polo", "A man in a red polo and sunglasses, arms folded, by a white wall"),
    ("van", "A man in a sage green hoodie beside a camper van on the coast"),
    ("profile", "A man in a black polo seen in profile against the sea"),
    ("site", "A man in a hard hat and black quarter zip on a building site"),
    ("sage", "A woman in a sage zip hoodie against a mustard wall"),
]
ai_more = [
    ("arcade-man", "A man in a navy zip hoodie in a glass roofed shopping arcade"),
    ("arcade-woman", "A woman in a turquoise hoodie in a glass roofed shopping arcade"),
    ("pastel-woman", "A woman in a grey hoodie on a street of pastel coloured houses"),
    ("pastel-man", "A man in a black zip hoodie on a street of pastel coloured houses"),
    ("stairs-wide", "A man in a black polo and pale trousers on a steel staircase"),
    ("burgundy", "A woman in a burgundy hoodie in front of red brick terraces"),
    ("green-zip", "A man in a green zip hoodie leaning against a brick wall"),
    ("cream-collar", "Close up of the collar on a cream jacket"),
    ("jacket", "A man wearing a stone jacket, sitting on a wooden stool behind bare branches"),
    ("jacket-seated", "A man in a navy overshirt sitting beside a white vase"),
    ("navy-collar", "Close up of the collar on a navy overshirt"),
    ("studio-quarter", "A woman in a cream quarter zip in a studio, holding a notebook"),
    ("site-polo", "A man in a black polo and hard hat holding rolled plans on a building site"),
    ("wet-street", "A man in a navy hoodie on a rain soaked city street"),
    ("grey-zip", "A man in a pale grey zip hoodie outside a dark shopfront"),
    ("pink", "A woman in a washed pink hoodie on a London street"),
    ("overshirt", "A man in a tan overshirt walking past a wooden chair"),
    ("washed-hoodie", "A man in a washed charcoal hoodie against a plain wall"),
    ("fleece", "A man in a black fleece on a sunny street"),
    ("softshell", "A man in a black softshell jacket in front of a house being built"),
    ("grey-walk", "A man in a grey zip top walking along a pavement"),
    ("garden", "A man in a navy zip hoodie walking up a planted path"),
    ("sofa", "A woman in a washed teal T shirt sitting on a grey sofa"),
]
ai_art = [
    ("art-coast-road", "Vintage print artwork of a pink coast road at sunset"),
    ("art-lilac", "Vintage print artwork of a lilac garden path"),
    ("art-lake", "Vintage print artwork of a green lake with an olive tree"),
    ("art-town", "Vintage print artwork of old town rooftops under a blue sky"),
    ("art-desert", "Vintage print artwork of a road through red desert cliffs"),
    ("art-cliffs", "Vintage print artwork of pale cliffs beside the sea"),
]


def shots(items, cls="shots"):
    return art("".join(img(f"ai-{n}", a, ' class="two"' if n.endswith("-wide") else "") for n, a in items), cls)


# The deck: every picture once, mixed so neighbours differ. It uses the upright crop of the collar.
DECK = """farm-crouch collar street arcade-woman art-coast-road sage navy-collar sea pastel-woman overshirt
art-lake cafe jacket arcade-man site cream-collar van art-lilac pink washed-hoodie red-polo grey-hood burgundy
studio-quarter art-desert stairs-wide green-zip jacket-seated pastel-man art-town profile wet-street sofa
softshell art-cliffs garden site-polo grey-zip fleece grey-walk""".split()
ALTS = {("collar" if n == "collar-wide" else n): a for n, a in ai_shots + ai_more + ai_art}
assert sorted(DECK) == sorted(ALTS)


def tint(path):
    """A soft background colour taken from the strongest colour in a picture."""
    with Image.open(ROOT / path) as im:
        data = im.convert("RGB").resize((24, 24)).tobytes()
    pixels = [data[i:i + 3] for i in range(0, len(data), 3)]
    x = y = weight = sat = 0.0
    for r, g, b in pixels:
        h, sv, v = colorsys.rgb_to_hsv(r / 255, g / 255, b / 255)
        w = sv * sv * v
        x += w * math.cos(h * math.tau)
        y += w * math.sin(h * math.tau)
        weight += w
        sat += sv
    sat /= len(pixels)
    if sat < 0.14 or not weight:
        return "#d8d3cb"
    hue = (math.atan2(y, x) / math.tau) % 1
    r, g, b = colorsys.hls_to_rgb(hue, 0.70, min(0.48, 0.18 + sat * 0.6))
    return "#%02x%02x%02x" % (round(r * 255), round(g * 255), round(b * 255))


deck = (
    '<div class="deck"><div class="deck-stage" tabindex="0" role="group" aria-roledescription="carousel" '
    f'aria-label="AI imagery, {len(DECK)} pictures. Swipe, drag or use the arrow keys to turn the deck." '
    f'style="background-color:{tint("assets/ai-" + DECK[0] + ".jpg")}">'
    + "".join(
        img(f"ai-{n}", ALTS[n], f' draggable="false" data-bg="{tint(f"assets/ai-{n}.jpg")}"') for n in DECK
    )
    + '</div><button type="button" class="play deck-play">Pause</button></div>'
)
ai = (
    deck
    + f'<details class="extra"><summary><span class="shut">See all {len(DECK)}</span><span class="open">Hide</span></summary>'
    + shots(ai_shots + ai_more) + shots(ai_art, "shots squares")
    + "</details>"
)

design = (
    '<div class="grid">'
    + film
    + card(advocate, "Cottonridge", "Advocate programme", wide=True)
    + aspa_film
    + brocton_film
    + card(ai, "AI imagery", "Where a shoot isn&rsquo;t realistic", wide=True)
    + card(photography, "Photography", "Fujifilm X-T4", wide=True)
    + card(bts, "Behind the scenes", "Studio shoot", wide=True)
    + "</div>"
)

# 03 Software
software = (
    '<div class="grid">'
    + card(art(img("app-tripup", "Trip Up showing a map of customer pins, a visit route and the stop list, with made up demo data"), "screen", "background:#f4f1ea"),
           "Trip Up", "Our sales team&rsquo;s visit planner", note="Demo data", wide=True)
    + card(art(img("app-remembrall", "Remembrall showing a glowing red ball and the number of emails still waiting for a reply"), "screen", "background:#000000"),
           "Remembrall", "Email follow ups", note="Demo data")
    + card(art(img("sw-leavers", "The Leavers 2027 flipbook with its customise panel open, showing company detail fields and a logo button"), "screen"),
           "Leavers 2027", "Add your logo, keep a copy",
           link='<a class="more-link" href="https://james555ck.github.io/Flipbookshare/">Open &#8599;</a>')
    + card(art(img("sw-brochure", "The brochure flipbook open at two product pages"), "screen"),
           "Brochure flipbook", "48 pages online")
    + card(art(img("sw-selvr", "The selvr shop showing colour cards for its perfume layers"), "screen"),
           "selvr shop", "In progress")
    + "</div>"
)
MORE = ["DecoNetwork converter", "Stock checker", "Advocate tracker", "CRM redesign", "Returns portal", "Stitch file app"]
software += '<ul class="list">' + "".join(f"<li>{n}</li>" for n in MORE) + "</ul>"

# Fragrance, Audio
fragrance = (
    '<div class="grid">'
    + card(art(img("selvr", "The selvr wordmark in black on amber"), "band", "background:#f9af26"),
           "selvr", "Made to order, my own formulas", wide=True)
    + "</div>"
)
audio = '<p class="statement">Over 300 tracks made.</p>'

SECTIONS = [
    ("clothing", "Clothing", clothing),
    ("design", "Design", design),
    ("software", "Software", software),
    ("fragrance", "Fragrance", fragrance),
    ("audio", "Audio", audio),
]
links = "".join(f'<a href="#{i}">{t}</a>' for i, t, _ in SECTIONS)
links += f'<a href="{INSTAGRAM}">Instagram</a>'

trail = []
for path in sorted((ROOT / "assets" / "trail").glob("*.jpg")):
    with Image.open(path) as im:
        trail.append(f'["{path.name}",{im.width},{im.height}]')
TRAIL = "[" + ",".join(trail) + "]"

FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter+Tight:wght@400;500;700;800&display=swap">'

CSS = """
:root{--ink:#0c0c0c;--grey:#66666a;--line:#e4e4e4}
*{box-sizing:border-box}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{margin:0;background:#ffffff;color:var(--ink);font-family:'Inter Tight',Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;overflow-x:clip}
h1,h2,h3,p,ul,figure{margin:0;padding:0}
a{color:inherit}
a:focus-visible,button:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
img,video{display:block;max-width:100%}
.bar{position:fixed;top:0;left:0;right:0;z-index:30;display:flex;align-items:center;justify-content:space-between;height:56px;padding:0 16px;background:#ffffff}
.logo{display:flex;align-items:center;min-height:44px;font-size:21px;font-weight:800;letter-spacing:-0.04em;text-decoration:none;visibility:hidden}
.past .logo,.open .logo{visibility:visible}
.links{display:none}
.links a{display:flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;font-size:15px;font-weight:500;text-decoration:none}
.links a:hover{opacity:0.55}
.toggle{min-width:64px;min-height:44px;margin-left:auto;padding:0 4px;border:0;background:none;color:var(--ink);font:500 16px 'Inter Tight',Helvetica,Arial,sans-serif;text-align:right;cursor:pointer}
.sheet{position:fixed;inset:56px 0 0;z-index:29;display:flex;flex-direction:column;padding:16px;background:#ffffff;overflow:auto}
.sheet[hidden]{display:none}
.sheet a{display:flex;align-items:center;min-height:52px;font-size:17px;font-weight:500;text-decoration:none}

.stage{height:210vh;height:210svh}
.hero{position:sticky;top:0;height:100vh;height:100svh;min-height:480px;overflow:hidden;touch-action:pan-y;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;cursor:crosshair}
.hero-copy{display:flex;flex-direction:column;height:100%;padding:64px 16px 28px}
.mark{width:100%;padding-bottom:0.13em;font-size:25vw;line-height:0.86;font-weight:800;letter-spacing:-0.055em;white-space:nowrap}
.mark span{display:inline-block;padding-right:0.055em}
.lead{max-width:24em;margin-top:12px;font-size:15px;line-height:1.45;font-weight:500;text-wrap:balance}
.hint{margin-top:auto;font-size:13px;font-weight:500;color:var(--grey)}
.hint .mouse{display:none}
.trail{position:absolute;inset:0;z-index:5;pointer-events:none}
.trail img{position:absolute;left:0;top:0;max-width:none;will-change:transform,opacity}

main{padding:0 16px}
section{padding-top:96px;scroll-margin-top:40px}
section h2{margin-bottom:20px;font-size:14px;line-height:1.3;font-weight:600;letter-spacing:0}
.statement{max-width:24em;font-size:clamp(20px,2.2vw,28px);line-height:1.3;font-weight:500;letter-spacing:-0.015em}
.grid{display:grid;grid-template-columns:minmax(0,1fr);gap:44px 16px}
.card{min-width:0}
.art{position:relative;overflow:hidden;background:#f2f2f2}
.art img{width:100%;height:100%;object-fit:cover}
.meta{display:flex;flex-wrap:wrap;align-items:baseline;column-gap:12px;padding-top:10px;font-size:13px;line-height:1.45}
.meta h3{font-size:13px;font-weight:600}
.meta p{color:var(--grey)}
.meta .note{margin-left:auto;color:var(--grey)}
.more-link{display:inline-flex;align-items:center;min-width:44px;min-height:44px;margin:-12px 0 -12px auto;justify-content:flex-end;font-weight:600;text-decoration:none}
.tall{aspect-ratio:4 / 5}
.screen{aspect-ratio:3 / 2}
.screen img{object-fit:contain}
.shots{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));grid-auto-flow:row dense;gap:4px;background:none}
.shots img{height:auto;aspect-ratio:3 / 4}
.shots img.two{grid-column:span 2;aspect-ratio:3 / 2}
.squares img{aspect-ratio:1}
.deck{position:relative;margin:0 -16px}
.deck-stage{position:relative;isolation:isolate;overflow:hidden;height:430px;transition:background-color .9s linear;touch-action:pan-y;cursor:grab;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none}
.deck-stage:focus-visible{outline:2px solid var(--ink);outline-offset:-3px}
.deck-stage.grab{cursor:grabbing}
.deck .deck-stage img{position:absolute;left:50%;top:40px;display:none;width:210px;height:280px;max-width:none;object-fit:cover;border-radius:14px;box-shadow:0 14px 34px rgba(20,16,12,0.3);-webkit-user-drag:none;background:#cfc8be}
.deck:not(.live) .deck-stage img:first-child{display:block;transform:translateX(-50%)}
.deck.live .deck-stage img.on{display:block}
.extra summary{display:flex;align-items:center;justify-content:center;min-height:48px;margin-top:4px;border-radius:100px;background:#f2f2f2;font-size:14px;font-weight:600;list-style:none;cursor:pointer}
.extra summary::-webkit-details-marker{display:none}
.extra summary:hover{background:#e8e8e8}
.extra summary:focus-visible{outline:2px solid var(--ink);outline-offset:3px}
.extra .open,.extra[open] .shut{display:none}
.extra[open] .open{display:inline}
.extra .art{margin-top:4px}
.photos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px;background:none}
.photos img{height:auto;aspect-ratio:2 / 3}
.pages{display:grid;grid-template-columns:minmax(0,1fr);gap:4px;background:none}
.pages img{height:auto;aspect-ratio:1400 / 989}
.bts{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px;background:none}
.bts img{height:auto;aspect-ratio:2 / 3}
.bts img:first-child{grid-column:1 / -1}
.band{aspect-ratio:4 / 5}
.film video{width:100%;height:auto;aspect-ratio:16 / 9;object-fit:cover}
.film .tall video{height:100%;aspect-ratio:4 / 5}
.play{position:absolute;right:8px;bottom:8px;min-height:44px;padding:0 18px;border:0;border-radius:100px;background:rgba(20,20,20,0.62);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);color:#ffffff;font:500 14px 'Inter Tight',Helvetica,Arial,sans-serif;cursor:pointer}
.list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:16px;margin-top:44px;list-style:none}
.list li{padding:8px 0;font-size:13px;font-weight:500}

footer{padding:120px 16px 32px}
footer h2{font-size:14px;line-height:1.3;font-weight:600}
footer p{margin-top:20px;font-size:clamp(20px,2.2vw,28px);font-weight:500;letter-spacing:-0.015em}
.btn{display:inline-flex;align-items:center;min-height:44px;margin-top:20px;padding:0 20px;border-radius:100px;background:var(--ink);color:#ffffff;font-size:14px;font-weight:600;text-decoration:none}
.btn:hover{background:#333333}
.small{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;margin-top:72px;font-size:13px;color:var(--grey)}

@media (min-width:860px){
.bar,main{padding-left:32px;padding-right:32px}
.links{display:flex;gap:28px;margin-left:auto}
.toggle,.sheet{display:none}
.hero-copy{padding:72px 32px 32px}
.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:64px 20px}
.wide{grid-column:1 / -1}
.photos{grid-template-columns:repeat(4,minmax(0,1fr))}
.pages{grid-template-columns:repeat(2,minmax(0,1fr))}
.bts{grid-template-columns:repeat(5,minmax(0,1fr))}
.bts img:first-child{grid-column:auto}
.screen.art{aspect-ratio:3 / 2}
.band{aspect-ratio:21 / 9}
.shots{grid-template-columns:repeat(4,minmax(0,1fr))}
.shots img.two{aspect-ratio:auto;height:0;min-height:100%}
.squares{grid-template-columns:repeat(3,minmax(0,1fr))}
.deck{margin:0 -32px}
.list{grid-template-columns:repeat(6,minmax(0,1fr));column-gap:20px}
footer{padding-left:32px;padding-right:32px}
}
@media (hover:hover) and (pointer:fine){
.hint .touch{display:none}
.hint .mouse{display:inline}
}
@media (prefers-reduced-motion:reduce){
html{scroll-behavior:auto}
.stage{height:auto}
.hero{position:relative}
}
"""

JS = """
(function () {
  var TRAIL = __TRAIL__;
  var doc = document.documentElement;
  var stage = document.querySelector('.stage');
  var hero = document.querySelector('.hero');
  var layer = document.querySelector('.trail');
  var still = window.matchMedia('(prefers-reduced-motion: reduce)');

  // The name fills the width of the screen.
  var mark = document.querySelector('.mark');
  var word = mark.firstElementChild;
  function fit() {
    mark.style.fontSize = '100px';
    var w = word.getBoundingClientRect().width;
    if (w) mark.style.fontSize = (100 * mark.clientWidth / w) + 'px';
  }
  fit();
  if (document.fonts) document.fonts.ready.then(fit);

  // Pictures that pop up where the finger or mouse is.
  var cache = TRAIL.map(function (t) { var i = new Image(); i.src = 'assets/trail/' + t[0]; return i; });
  var live = [];
  var next = 0;
  var SCALE = [1, 0.84, 1.12, 0.92, 1.04];
  var LIFE = 1600;
  var MOST = 16;

  function leave(item, wait) {
    clearTimeout(item.timer);
    item.timer = setTimeout(function () {
      if (still.matches || !item.el.animate) { drop(item); return; }
      var out = item.el.animate(
        [{ transform: item.at + ' scale(1)', opacity: 1 }, { transform: item.at + ' translateY(20px) scale(0.84)', opacity: 0 }],
        { duration: 420, easing: 'ease-in', fill: 'forwards' });
      out.onfinish = function () { drop(item); };
    }, wait);
  }
  function drop(item) {
    clearTimeout(item.timer);
    item.el.remove();
    var k = live.indexOf(item);
    if (k > -1) live.splice(k, 1);
  }
  function spawn(x, y, keep) {
    var n = next++;
    var t = TRAIL[n % TRAIL.length];
    var base = Math.max(140, Math.min(290, hero.clientWidth * 0.42, hero.clientHeight * 0.3)) * SCALE[n % SCALE.length];
    var w = t[1] > t[2] ? base * 1.28 : base;
    var h = w * t[2] / t[1];
    var tall = hero.clientHeight * 0.44;
    if (h > tall) { w = w * tall / h; h = tall; }
    var turn = ((n * 37) % 13) - 6;
    var el = document.createElement('img');
    el.alt = '';
    el.src = cache[n % TRAIL.length].src;
    el.style.width = w + 'px';
    el.style.height = h + 'px';
    var at = 'translate(' + (x - w / 2) + 'px,' + (y - h / 2) + 'px) rotate(' + turn + 'deg)';
    el.style.transform = at;
    layer.appendChild(el);
    if (!still.matches && el.animate) {
      el.animate(
        [{ transform: at + ' scale(0.5)', opacity: 0 }, { transform: at + ' scale(1)', opacity: 1 }],
        { duration: 260, easing: 'cubic-bezier(0.2, 0.8, 0.2, 1)' });
    }
    var item = { el: el, at: at, keep: !!keep, timer: 0 };
    live.push(item);
    if (!keep) leave(item, LIFE);
    while (live.length > MOST) drop(live[0]);
  }

  // The first few stay until you touch something.
  var demo = [];
  var started = false;
  function start() {
    if (started) return;
    started = true;
    demo.forEach(clearTimeout);
    live.filter(function (i) { return i.keep; }).forEach(function (i, k) {
      i.keep = false;
      leave(i, 700 + k * 140);
    });
  }
  // Kept clear of the name and the line under it, so both read on arrival.
  var first = window.innerWidth < 860
    ? [[0.30, 0.56], [0.72, 0.52], [0.52, 0.68], [0.20, 0.76], [0.76, 0.79]]
    : [[0.57, 0.76], [0.68, 0.79], [0.79, 0.74], [0.90, 0.78]];
  first.forEach(function (p, k) {
    demo.push(setTimeout(function () {
      spawn(p[0] * hero.clientWidth, p[1] * hero.clientHeight, true);
    }, still.matches ? 0 : 350 + k * 170));
  });

  var last = null;
  var lastHand = 0;
  function move(cx, cy, force) {
    var box = hero.getBoundingClientRect();
    var x = cx - box.left, y = cy - box.top;
    if (x < 0 || y < 0 || x > box.width || y > box.height) return;
    lastHand = Date.now();
    start();
    if (!force && last && Math.hypot(cx - last.x, cy - last.y) < (window.innerWidth < 860 ? 42 : 90)) return;
    last = { x: cx, y: cy };
    spawn(x, y);
  }
  hero.addEventListener('touchstart', function (e) { move(e.touches[0].clientX, e.touches[0].clientY, true); }, { passive: true });
  hero.addEventListener('touchmove', function (e) { move(e.touches[0].clientX, e.touches[0].clientY); }, { passive: true });
  hero.addEventListener('pointermove', function (e) { if (e.pointerType !== 'touch') move(e.clientX, e.clientY); });
  hero.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'touch') move(e.clientX, e.clientY, true); });

  // Scrolling through the first screen (a flick that keeps going, or a mouse wheel) drops pictures too.
  var lastY = window.scrollY;
  var spot = 0;
  function onScroll() {
    var y = window.scrollY;
    document.body.classList.toggle('past', y > stage.offsetHeight - 120);
    var end = stage.offsetHeight - hero.clientHeight;
    if (!still.matches && y <= end + 40 && Math.abs(y - lastY) > 70) {
      lastY = y;
      if (Date.now() - lastHand > 140) {
        start();
        spot++;
        spawn((0.18 + 0.64 * ((spot * 0.618) % 1)) * hero.clientWidth,
              (0.34 + 0.52 * ((spot * 0.382) % 1)) * hero.clientHeight);
      }
    }
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  window.addEventListener('resize', fit);
  onScroll();

  // Menu on small screens.
  var toggle = document.querySelector('.toggle');
  var sheet = document.querySelector('.sheet');
  function menu(open) {
    sheet.hidden = !open;
    toggle.setAttribute('aria-expanded', String(open));
    toggle.textContent = open ? 'Close' : 'Menu';
    document.body.classList.toggle('open', open);
    doc.style.overflow = open ? 'hidden' : '';
  }
  toggle.addEventListener('click', function () { menu(sheet.hidden); });
  sheet.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !sheet.hidden) { menu(false); toggle.focus(); } });

  // The AI pictures: a fanned deck that circles past. Swipe or drag to spin it.
  var deck = document.querySelector('.deck');
  if (deck) (function () {
    var table = deck.querySelector('.deck-stage');
    var cards = Array.prototype.slice.call(table.querySelectorAll('img'));
    var button = deck.querySelector('.deck-play');
    var total = cards.length;
    var SPEED = 0.4;                      // cards a second
    var pos = 0, goal = null, speed = 0, raf = 0, then = 0;
    var playing = !still.matches, near = false, down = null, dragging = false;
    var radius, step, gap, reach, front = -1;
    deck.classList.add('live');

    function wrap(d) { return ((d + total / 2) % total + total) % total - total / 2; }
    function label() { button.textContent = playing ? 'Pause' : 'Play'; }
    function size() {
      var wide = table.clientWidth;
      var cw = Math.round(Math.max(170, Math.min(300, wide * 0.54)));
      var ch = Math.round(cw * 4 / 3);
      radius = Math.max(cw * 3.2, wide * 1.05);
      gap = cw * 0.6;
      step = gap / radius;
      reach = Math.asin(Math.min(0.95, (wide / 2 + cw * 0.8) / radius)) + step;
      table.style.height = (ch + 150) + 'px';
      cards.forEach(function (c) { c.style.width = cw + 'px'; c.style.height = ch + 'px'; });
    }
    function draw() {
      for (var i = 0; i < total; i++) {
        var c = cards[i], d = wrap(i - pos), a = d * step;
        if (Math.abs(a) > reach) { c.classList.remove('on'); continue; }
        c.classList.add('on');
        if (near) c.loading = 'eager';
        var x = radius * Math.sin(a), y = radius * (1 - Math.cos(a));
        var k = 1 - Math.min(Math.abs(d), 3) * 0.045;
        c.style.transform = 'translate(-50%,0) translate(' + x.toFixed(1) + 'px,' + y.toFixed(1) + 'px) rotate(' + a.toFixed(4) + 'rad) scale(' + k.toFixed(3) + ')';
        c.style.zIndex = 2000 - Math.round(Math.abs(d) * 100);
      }
      var f = ((Math.round(pos) % total) + total) % total;
      if (f !== front) { front = f; table.style.backgroundColor = cards[f].getAttribute('data-bg'); }
    }
    function frame(now) {
      var dt = Math.min(0.05, Math.max(0, (now - then) / 1000));
      then = now;
      if (!dragging) {
        if (goal !== null) {
          pos += (goal - pos) * Math.min(1, dt * 7);
          if (Math.abs(goal - pos) < 0.003) { pos = goal; goal = null; }
          speed = 0;
        } else {
          speed += ((playing ? SPEED : 0) - speed) * Math.min(1, dt * 2);
          pos += speed * dt;
          // When it is not playing, settle with a card in the middle.
          if (!playing && Math.abs(speed) < 0.6 && Math.abs(pos - Math.round(pos)) > 0.003) goal = Math.round(pos + speed * 0.3);
        }
      }
      draw();
      var moving = dragging || goal !== null || playing || Math.abs(speed) > 0.002;
      raf = near && moving ? requestAnimationFrame(frame) : 0;
    }
    function wake() { if (!raf && near) { then = performance.now(); raf = requestAnimationFrame(frame); } }
    function hold(to) { playing = false; goal = to; label(); wake(); }

    table.addEventListener('pointerdown', function (e) {
      if (e.button) return;
      down = { x: e.clientX, y: e.clientY, pos: pos, t: e.timeStamp, v: 0, card: cards.indexOf(e.target) };
    });
    table.addEventListener('pointermove', function (e) {
      if (!down) return;
      var dx = e.clientX - down.x, dy = e.clientY - down.y;
      if (!dragging) {
        if (Math.abs(dx) < 8 || Math.abs(dx) < Math.abs(dy)) return;
        dragging = true; goal = null; down.pos = pos + dx / gap;
        table.classList.add('grab');
        try { table.setPointerCapture(e.pointerId); } catch (err) {}
        wake();
      }
      var next = down.pos - dx / gap, dt = Math.max(8, e.timeStamp - down.t) / 1000;
      down.v = (next - pos) / dt;
      down.t = e.timeStamp;
      pos = next;
      draw();
    });
    function lift(e, cancelled) {
      if (!down) return;
      if (dragging) {
        speed = e.timeStamp - down.t < 120 ? Math.max(-7, Math.min(7, down.v)) : 0;
      } else if (!cancelled && down.card > -1 && Math.abs(e.clientX - down.x) < 8 && Math.abs(e.clientY - down.y) < 8) {
        // Tap a card to bring it to the front and hold it. Tap the front one to carry on.
        var d = wrap(down.card - pos);
        if (Math.abs(d) < 0.5 && !playing) { playing = true; goal = null; label(); } else hold(Math.round(pos + d));
      }
      down = null; dragging = false;
      table.classList.remove('grab');
      wake();
    }
    table.addEventListener('pointerup', function (e) { lift(e, false); });
    table.addEventListener('pointercancel', function (e) { lift(e, true); });
    table.addEventListener('keydown', function (e) {
      if (e.key !== 'ArrowLeft' && e.key !== 'ArrowRight') return;
      e.preventDefault();
      hold(Math.round(goal === null ? pos : goal) + (e.key === 'ArrowRight' ? 1 : -1));
    });
    button.addEventListener('click', function () { playing = !playing; goal = null; label(); wake(); });
    window.addEventListener('resize', function () { size(); draw(); });

    label(); size(); draw();
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (seen) {
        near = seen[0].isIntersecting;
        if (near) { draw(); wake(); }
      }, { rootMargin: '500px 0px' }).observe(table);
    } else { near = true; wake(); }
  })();

  // Each film plays while it is on screen.
  Array.prototype.forEach.call(document.querySelectorAll('.film'), function (card) {
    var film = card.querySelector('video');
    var play = card.querySelector('.play');
    var paused = still.matches;
    function label() { play.textContent = film.paused ? 'Play film' : 'Pause film'; }
    function go() { var p = film.play(); if (p) p.catch(label); }
    film.addEventListener('play', label);
    film.addEventListener('pause', label);
    play.addEventListener('click', function () {
      if (film.paused) { paused = false; go(); } else { paused = true; film.pause(); }
    });
    if ('IntersectionObserver' in window) {
      new IntersectionObserver(function (seen) {
        if (seen[0].isIntersecting) { if (!paused) go(); } else { film.pause(); }
      }, { threshold: 0.35 }).observe(film);
    }
  });
})();
"""

SEARCH = (
    "A portfolio page for itsjames covering clothing and decoration advice, design, software, fragrance and audio. "
    "Swipe or move the mouse across the first screen and pictures pop up along the way. "
    "White page, one large name, small type and big pictures."
)

html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<title>itsjames</title>
<meta name="claude:search" content="{SEARCH}">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="description" content="Clothing and decoration advice, design, software, fragrance and audio by itsjames.">
{FONT}
<style>{CSS}</style>
</head>
<body>
<header class="bar">
<a class="logo" href="#top">itsjames</a>
<nav class="links" aria-label="Main">{links}</nav>
<button type="button" class="toggle" aria-expanded="false" aria-controls="sheet">Menu</button>
</header>
<nav class="sheet" id="sheet" aria-label="Menu" hidden>{links}</nav>
<div class="stage" id="top">
<div class="hero">
<div class="hero-copy">
<h1 class="mark"><span>itsjames</span></h1>
<p class="lead">I advise companies on what to wear and how to decorate it.</p>
<p class="hint"><span class="touch">Swipe</span><span class="mouse">Move your mouse</span></p>
</div>
<div class="trail" aria-hidden="true"></div>
</div>
</div>
<main>
{"".join(section(i, t, inner) for i, t, inner in SECTIONS)}</main>
<footer>
<h2>Get in touch</h2>
<p>Open to freelance work.</p>
<a class="btn" href="{INSTAGRAM}">Instagram</a>
<div class="small"><span>Cannock, Staffordshire</span><span>&copy; 2026 itsjames</span></div>
</footer>
<script>{JS.replace("__TRAIL__", TRAIL)}</script>
</body>
</html>
"""
(ROOT / "index.html").write_text(html, encoding="utf-8")
print("wrote index.html", len(html), "bytes,", len(trail), "trail pictures")
