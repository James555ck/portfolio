"""Builds version 3 of the itsjames portfolio into index.html.

    python3 src/build_v3.py

White page, one huge name, and pictures that pop up under your finger on the
first screen. The trail pictures live in assets/trail/.
"""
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


def section(ident, num, title, inner):
    return (
        f'<section id="{ident}" aria-labelledby="{ident}-title">'
        f'<h2 id="{ident}-title"><span aria-hidden="true">{num}</span>{title}</h2>\n'
        f"{inner}\n</section>\n"
    )


# 01 Clothing
clothing = (
    '<p class="statement">Garments and suppliers. I know the trade&rsquo;s brands and suppliers well beyond one range, '
    "and what each of them offers.</p>"
    '<p class="note">Wholesale, decoration, advice</p>'
)

# 02 Design
film = (
    '<figure class="card wide film">'
    '<div class="art">'
    '<video id="film" muted loop playsinline preload="none" poster="assets/brochure-film.jpg" width="1280" height="720" '
    'aria-label="A silent film of the Cottonridge 2027 brochure: the cover opens, pages turn and all 48 pages line up">'
    '<source src="assets/brochure-film.mp4" type="video/mp4"></video>'
    '<button type="button" id="play" class="play">Play film</button>'
    "</div>"
    '<figcaption class="meta"><h3>Cottonridge trade brochure</h3>'
    "<p>The 2027 edition. 48 pages, in three ranges: Base, Better and Best.</p>"
    '<p class="note">Layout and print</p></figcaption></figure>'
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

design = (
    '<div class="grid">'
    + film
    + card(art(img("aspa", "The aspa logo in white on verdigris green"), "tall"),
           "aspa", "A clothing brand I&rsquo;m building. Name, logo, colour and type.")
    + card(art(img("brocton", "Four pages from the Brocton mini mag: cover, bees, horse riders and trail signs"), "tall"),
           "Brocton mini mag", "A Cannock Chase social post, laid out like a magazine.")
    + card(
        art(
            img("ai-washed", "Washed hoodies and tees floating against a blue sky, generated with AI")
            + img("ai-hoodie", "A woman in a grey hoodie on a plain studio background")
            + img("ai-cuff", "Close up of a black sweatshirt cuff and a hand against grey jeans"),
            "trio",
        ),
        "AI imagery", "I&rsquo;d rather shoot it for real. Where that isn&rsquo;t realistic, AI is one of my tools.",
        wide=True,
    )
    + card(photography, "Photography", "Mostly places and light.", note="Fujifilm X-T4", wide=True)
    + "</div>"
)

# 03 Software
software = (
    '<div class="grid">'
    + card(art(img("app-tripup", "Trip Up showing a map of customer pins, a visit route and the stop list, with made up demo data"), "screen", "background:#f4f1ea"),
           "Trip Up", "Plans customer visits on a map, with routes and printed schedules. Our sales team uses it.",
           note="Desktop app, shown with demo data", wide=True)
    + card(art(img("app-remembrall", "Remembrall showing a glowing red ball and the number of emails still waiting for a reply"), "screen", "background:#000000"),
           "Remembrall", "Shows what I haven&rsquo;t replied to and what I&rsquo;m waiting on in Outlook, and drafts replies in my style.",
           note="Desktop app, shown with demo data")
    + card(art(img("sw-leavers", "The Leavers 2027 flipbook with its customise panel open, showing company detail fields and a logo button"), "screen"),
           "Leavers 2027", "Customers add their logo and details, then download their own copy.",
           note="Website",
           link='<a class="more-link" href="https://james555ck.github.io/Flipbookshare/">Open Leavers 2027</a>')
    + card(art(img("sw-brochure", "The brochure flipbook open at two product pages"), "screen"),
           "Brochure flipbook", "All 48 pages of the trade brochure, turning like the printed one.", note="Website")
    + card(art(img("sw-selvr", "The selvr shop showing colour cards for its perfume layers"), "screen"),
           "selvr shop", "Build a blend from layers or buy a finished scent.", note="Website, in progress")
    + "</div>"
)
MORE = [
    ("DecoNetwork converter", "Turns a product spreadsheet into a DecoNetwork catalogue and lists what&rsquo;s missing."),
    ("Stock checker", "A desktop app for checking stock."),
    ("Advocate tracker", "Follows new advocates through onboarding."),
    ("CRM redesign", "A clickable prototype of a new CRM, with the requirements written up for IT."),
    ("Returns portal", "A prototype that lets customers return items online."),
    ("Stitch file app", "In progress: turns a flat logo into an embroidery file."),
]
software += '<ul class="list">' + "".join(f"<li><h3>{n}</h3><p>{d}</p></li>" for n, d in MORE) + "</ul>"

# 04 Fragrance, 05 Audio
fragrance = (
    '<div class="grid">'
    + card(art(img("selvr", "The selvr wordmark in black on amber"), "band", "background:#f9af26"),
           "selvr", "My made to order perfume house. I compose the formulas myself, from more than 250 aroma materials.",
           wide=True)
    + "</div>"
)
audio = (
    '<div class="grid">'
    + card(art('<p class="poster">Over 300<br>tracks made</p>', "black"),
           "Music", "Writing, production and guitar.", wide=True)
    + "</div>"
)

SECTIONS = [
    ("clothing", "01", "Clothing", clothing),
    ("design", "02", "Design", design),
    ("software", "03", "Software", software),
    ("fragrance", "04", "Fragrance", fragrance),
    ("audio", "05", "Audio", audio),
]
links = "".join(f'<a href="#{i}">{t}</a>' for i, _, t, _ in SECTIONS)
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
.links a:hover{text-decoration:underline;text-underline-offset:5px}
.toggle{min-width:64px;min-height:44px;margin-left:auto;padding:0 4px;border:0;background:none;color:var(--ink);font:500 16px 'Inter Tight',Helvetica,Arial,sans-serif;text-align:right;cursor:pointer}
.sheet{position:fixed;inset:56px 0 0;z-index:29;display:flex;flex-direction:column;padding:16px;background:#ffffff;overflow:auto}
.sheet[hidden]{display:none}
.sheet a{display:flex;align-items:center;min-height:68px;border-bottom:1px solid var(--line);font-size:36px;font-weight:700;letter-spacing:-0.035em;text-decoration:none}

.stage{height:210vh;height:210svh}
.hero{position:sticky;top:0;height:100vh;height:100svh;min-height:480px;overflow:hidden;touch-action:pan-y;user-select:none;-webkit-user-select:none;-webkit-touch-callout:none;cursor:crosshair}
.hero-copy{display:flex;flex-direction:column;height:100%;padding:64px 16px 28px}
.mark{width:100%;padding-bottom:0.13em;font-size:25vw;line-height:0.86;font-weight:800;letter-spacing:-0.055em;white-space:nowrap}
.mark span{display:inline-block;padding-right:0.055em}
.lead{max-width:17em;margin-top:8px;font-size:clamp(23px,3vw,40px);line-height:1.14;font-weight:500;letter-spacing:-0.025em;text-wrap:balance}
.hint{margin-top:auto;font-size:14px;font-weight:500;color:var(--grey)}
.hint .mouse{display:none}
.trail{position:absolute;inset:0;z-index:5;pointer-events:none}
.trail img{position:absolute;left:0;top:0;max-width:none;will-change:transform,opacity}

main{padding:0 16px}
section{padding-top:88px;scroll-margin-top:40px}
section h2{display:flex;align-items:baseline;gap:14px;margin-bottom:28px;padding-bottom:14px;border-bottom:1px solid var(--ink);font-size:clamp(44px,8vw,104px);line-height:1;font-weight:700;letter-spacing:-0.05em}
section h2 span{font-size:15px;font-weight:500;letter-spacing:0;color:var(--grey)}
.statement{max-width:22em;font-size:clamp(28px,3.8vw,52px);line-height:1.12;font-weight:500;letter-spacing:-0.03em}
.statement + .note{margin-top:20px}
.grid{display:grid;grid-template-columns:minmax(0,1fr);gap:44px 16px}
.card{min-width:0}
.art{position:relative;overflow:hidden;background:#f2f2f2}
.art img{width:100%;height:100%;object-fit:cover}
.meta{padding-top:12px}
.meta h3{font-size:19px;font-weight:700;letter-spacing:-0.015em}
.meta p{max-width:36em;margin-top:2px;font-size:16px;line-height:1.45;color:var(--grey)}
.note{font-size:14px;color:var(--grey)}
.meta .note{margin-top:6px;font-size:14px}
.more-link{display:inline-flex;align-items:center;min-height:44px;font-weight:700;text-underline-offset:5px}
.tall{aspect-ratio:4 / 5}
.screen{aspect-ratio:3 / 2}
.screen img{object-fit:contain}
.trio{display:flex;gap:4px;background:none}
.trio img{flex:1 1 0;min-width:0;height:auto;aspect-ratio:4 / 5}
.photos{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px;background:none}
.photos img{height:auto;aspect-ratio:2 / 3}
.band{aspect-ratio:4 / 5}
.black{aspect-ratio:4 / 5;background:#0c0c0c;color:#ffffff}
.poster{position:absolute;left:0;bottom:0;padding:24px;font-size:clamp(48px,11vw,150px);line-height:0.96;font-weight:700;letter-spacing:-0.055em}
.film .art{background:#0c0c0c}
.film video{width:100%;height:auto;aspect-ratio:16 / 9;object-fit:cover}
.play{position:absolute;right:8px;bottom:8px;min-height:44px;padding:0 18px;border:0;border-radius:100px;background:rgba(20,20,20,0.62);-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);color:#ffffff;font:500 14px 'Inter Tight',Helvetica,Arial,sans-serif;cursor:pointer}
.list{margin-top:44px;list-style:none}
.list li{padding:16px 0;border-top:1px solid var(--line)}
.list h3{font-size:18px;font-weight:700}
.list p{margin-top:2px;font-size:16px;line-height:1.45;color:var(--grey)}

footer{padding:120px 16px 32px}
footer h2{font-size:clamp(56px,11vw,160px);line-height:0.95;font-weight:700;letter-spacing:-0.055em}
footer p{margin-top:16px;font-size:17px;color:var(--grey)}
.btn{display:inline-flex;align-items:center;min-height:52px;margin-top:28px;padding:0 26px;border-radius:100px;background:var(--ink);color:#ffffff;font-size:16px;font-weight:700;text-decoration:none}
.btn:hover{background:#333333}
.small{display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;margin-top:88px;padding-top:16px;border-top:1px solid var(--line);font-size:14px;color:var(--grey)}

@media (min-width:860px){
.bar,main{padding-left:32px;padding-right:32px}
.links{display:flex;gap:28px;margin-left:auto}
.toggle,.sheet{display:none}
.hero-copy{padding:72px 32px 32px}
.grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:64px 20px}
.wide{grid-column:1 / -1}
.photos{grid-template-columns:repeat(4,minmax(0,1fr))}
.screen.art{aspect-ratio:3 / 2}
.band,.black{aspect-ratio:21 / 9}
.trio img{aspect-ratio:4 / 5;max-height:70vh}
.list{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:20px}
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

  // The film plays while it is on screen.
  var film = document.getElementById('film');
  var play = document.getElementById('play');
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
})();
"""

SEARCH = (
    "A portfolio page for itsjames covering clothing and decoration advice, design, software, fragrance and audio. "
    "Swipe or move the mouse across the first screen and pictures pop up along the way. "
    "White page, very large black type and big pictures."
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
<p class="hint"><span class="touch">Swipe across the screen</span><span class="mouse">Move your mouse across the screen</span></p>
</div>
<div class="trail" aria-hidden="true"></div>
</div>
</div>
<main>
{"".join(section(i, n, t, inner) for i, n, t, inner in SECTIONS)}</main>
<footer>
<h2>Get in touch</h2>
<p>Open to freelance work.</p>
<a class="btn" href="{INSTAGRAM}">Message me on Instagram</a>
<div class="small"><span>Cannock, Staffordshire</span><span>&copy; 2026 itsjames</span></div>
</footer>
<script>{JS.replace("__TRAIL__", TRAIL)}</script>
</body>
</html>
"""
(ROOT / "index.html").write_text(html, encoding="utf-8")
print("wrote index.html", len(html), "bytes,", len(trail), "trail pictures")
