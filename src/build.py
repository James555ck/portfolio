"""Builds the itsjames portfolio (version 2) from one list of content.

    python3 src/build.py                       writes index.html
    python3 src/build.py --canvas FILE         writes the Claude Design artboard
"""
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
BLOBS = json.loads((ROOT / "src" / "canvas-assets.json").read_text())
CANVAS = "--canvas" in sys.argv
ACCENT = "#c4161c"
HEIGHT = 7512


def src(name):
    return f"/_blob/{BLOBS[name]}" if CANVAS else f"assets/{name}.jpg"


def img(name, alt, fit="cover", extra=""):
    return f'<img src="{src(name)}" alt="{alt}" style="object-fit: {fit}{extra}">'


def cover(inner, ratio="3 / 2", bg="#141414", cls=""):
    return f'<div class="cover {cls}" style="aspect-ratio: {ratio}; background: {bg}">{inner}</div>'


def poster(words, bg, fg, ratio="3 / 2", cls=""):
    return cover(f'<p class="poster" style="color: {fg}">{words}</p>', ratio, bg, cls)


def button(label, url, name):
    return f'<a class="btn" href="{url}" aria-label="{label}: {name}">{label}</a>'


def card(art, name, line, tags=(), link=None, wide=False):
    row = button(link[0], link[1], name) if link else ""
    row += "".join(f'<span class="tag">{t}</span>' for t in tags)
    return (
        f'<article class="card{" wide" if wide else ""}">{art}'
        f"<div><h3>{name}</h3><p>{line}</p></div>"
        + (f'<div class="row">{row}</div>' if row else "")
        + "</article>"
    )


def section(ident, num, title, inner):
    return (
        f'<section id="{ident}" aria-labelledby="{ident}-title">'
        f'<h2 id="{ident}-title"><span aria-hidden="true">{num}</span>{title}</h2>'
        f"{inner}</section>\n"
    )


def grid(*cards):
    return '<div class="grid">' + "\n".join(cards) + "</div>"


# 01 Clothing
clothing = grid(
    card(
        poster("Clothing and<br>decoration", "{{accent}}", "#ffffff", "3 / 1"),
        "Garments and suppliers",
        "I know the trade&rsquo;s brands and suppliers well beyond one range, and what each of them offers.",
        tags=("Wholesale", "Decoration", "Advice"),
        wide=True,
    )
)

# 02 Design
slides = [
    ("br-ranges", "Brochure spread of three people in washed garments on a beach, titled Vintage"),
    ("br-products", "Brochure product pages for two hoodies and sweatshirts with colour swatches"),
    ("br-atlas", "Brochure spread for the Atlas quarter zip, worn on a building site"),
    ("br-cover", "Brochure cover with Cottonridge running vertically in white on black"),
]
brochure = cover(
    "".join(
        img(n, a, "contain", f"; animation-delay: {i * 3}s") for i, (n, a) in enumerate(slides)
    ),
    bg="#141414",
    cls="loop framed",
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
photography = (
    '<div class="photos">'
    + "".join(f'<img src="{src(f"photo-{i}")}" alt="{a}">' for i, a in enumerate(photos, 1))
    + "</div>"
)

trio = cover(
    img("ai-washed", "Washed hoodies and tees floating against a blue sky, generated with AI")
    + img("ai-hoodie", "A woman in a grey hoodie on a plain studio background")
    + img("ai-cuff", "Close up of a black sweatshirt cuff and a hand against grey jeans"),
    cls="trio",
)

design = grid(
    card(
        brochure,
        "Cottonridge trade brochure",
        "The 2027 edition. 48 pages, in three ranges: Base, Better and Best.",
        tags=("Layout", "Print"),
    ),
    card(
        cover(img("aspa", "The aspa logo in white on verdigris green"), bg="#4f8b7d"),
        "aspa",
        "A clothing brand I&rsquo;m building. Name, logo, colour and type.",
        tags=("Brand",),
    ),
    card(
        cover(
            img("brocton", "Four pages from the Brocton mini mag: cover, bees, horse riders and trail signs", "contain"),
            bg="#261d16",
        ),
        "Brocton mini mag",
        "A Cannock Chase social post, laid out like a magazine.",
        tags=("Layout", "Social"),
    ),
    card(
        trio,
        "AI imagery",
        "I&rsquo;d rather shoot it for real. Where that isn&rsquo;t realistic, AI is one of my tools.",
        tags=("Product imagery",),
    ),
    card(photography, "Photography", "Mostly places and light.", tags=("Fujifilm X-T4",), wide=True),
)

# 03 Software
software = grid(
    card(
        cover(img("app-tripup", "Trip Up showing a map of customer pins, a visit route and the stop list, with made up demo data"), bg="#f4f1ea"),
        "Trip Up",
        "Plans customer visits on a map, with routes and printed schedules. Our sales team uses it.",
        tags=("Desktop app", "Demo data"),
        wide=True,
    ),
    card(
        cover(
            img("app-remembrall", "Remembrall showing a glowing red ball and the number of emails still waiting for a reply")
            + img("app-remembrall-list", "Remembrall listing emails waiting for a reply, with made up demo data", extra="; animation-delay: 4s"),
            bg="#000000",
            cls="loop duo",
        ),
        "Remembrall",
        "Shows what I haven&rsquo;t replied to and what I&rsquo;m waiting on in Outlook, and drafts replies in my style.",
        tags=("Desktop app", "Demo data"),
    ),
    card(
        cover(
            img("sw-leavers", "The Leavers 2027 flipbook with its customise panel open, showing company detail fields and a logo button", "contain"),
            bg="#ffffff",
        ),
        "Leavers 2027",
        "Customers add their logo and details, then download their own copy.",
        tags=("Website",),
        link=("Open it", "https://james555ck.github.io/Flipbookshare/"),
    ),
    card(
        cover(img("sw-brochure", "The brochure flipbook open at two product pages", "contain"), bg="#ffffff"),
        "Brochure flipbook",
        "All 48 pages of the trade brochure, turning like the printed one.",
        tags=("Website",),
    ),
    card(
        cover(img("sw-selvr", "The selvr shop showing colour cards for its perfume layers", "contain"), bg="#ffffff"),
        "selvr shop",
        "Build a blend from layers or buy a finished scent.",
        tags=("Website", "In progress"),
    ),
)
MORE = [
    ("DecoNetwork converter", "Turns a product spreadsheet into a DecoNetwork catalogue and lists what&rsquo;s missing."),
    ("Stock checker", "A desktop app for checking stock."),
    ("Advocate tracker", "Follows new advocates through onboarding."),
    ("CRM redesign", "A clickable prototype of a new CRM, with the requirements written up for IT."),
    ("Returns portal", "A prototype that lets customers return items online."),
    ("Stitch file app", "In progress: turns a flat logo into an embroidery file."),
]
software += (
    '<ul class="more">'
    + "".join(f"<li><h3>{n}</h3><p>{d}</p></li>" for n, d in MORE)
    + "</ul>"
)

# 04 Fragrance, 05 Audio
fragrance = grid(
    card(
        cover(img("selvr", "The selvr wordmark in black on amber"), "3 / 1", "#f9af26"),
        "selvr",
        "My made to order perfume house. I compose the formulas myself, from more than 250 aroma materials.",
        tags=("Perfume",),
        wide=True,
    )
)
audio = grid(
    card(
        poster("Over 300<br>tracks made", "#141414", "#ffffff", "3 / 1"),
        "Music",
        "Writing, production and guitar.",
        tags=("Production",),
        wide=True,
    )
)

SECTIONS = [
    ("clothing", "01", "Clothing", clothing),
    ("design", "02", "Design", design),
    ("software", "03", "Software", software),
    ("fragrance", "04", "Fragrance", fragrance),
    ("audio", "05", "Audio", audio),
]
INSTAGRAM = "https://instagram.com/itsjamescook"
menu = "".join(f'<a href="#{i}">{t}</a>' for i, _, t, _ in SECTIONS)
menu += f'<a href="{INSTAGRAM}">Instagram</a>'

FONT = '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Archivo:wght@400;500;700&display=swap">'

CSS = """
html{scroll-behavior:smooth}
[id]{scroll-margin-top:24px}
body{margin:0;background:#000000}
*{box-sizing:border-box}
.page{background:#000000;color:#d0d0d0;font-family:'Archivo',Helvetica,Arial,sans-serif;-webkit-font-smoothing:antialiased;min-height:100vh}
.wrap{max-width:1180px;margin:0 auto;padding-left:24px;padding-right:24px}
a{color:#ffffff;text-decoration:none}
a:hover{color:#ffffff}
a:focus-visible{outline:2px solid #ffffff;outline-offset:3px}
h1,h2,h3,p,ul{margin:0;padding:0}
.top{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px 32px;padding-top:24px}
.logo{display:flex;align-items:center;min-height:44px;font-size:28px;font-weight:700;letter-spacing:-0.04em}
.menu{display:flex;flex-wrap:wrap;column-gap:24px;margin:0}
.menu a{display:flex;align-items:center;min-height:44px;min-width:44px;font-size:16px;font-weight:500;color:#d0d0d0}
.menu a:hover{color:#ffffff;text-decoration:underline;text-underline-offset:6px}
.intro{padding-top:88px;padding-bottom:16px}
.intro h1{max-width:18em;font-size:clamp(34px,4.6vw,58px);line-height:1.08;font-weight:500;letter-spacing:-0.035em;color:#ffffff;text-wrap:balance}
.intro p{max-width:34em;margin-top:20px;font-size:18px;line-height:1.5}
.intro .row{margin-top:28px}
section{padding-top:88px}
section h2{display:flex;gap:16px;padding-top:16px;margin-bottom:28px;border-top:1px solid #333333;font-size:15px;font-weight:700;letter-spacing:0.08em;text-transform:uppercase;color:#ffffff}
section h2 span{color:#8c8c8c}
.grid{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:56px 24px}
.card{display:flex;flex-direction:column;gap:16px;min-width:0}
.wide{grid-column:1 / -1}
.cover{border:1px solid #262626}
.card h3{font-size:22px;line-height:1.2;font-weight:700;letter-spacing:-0.02em;color:#ffffff}
.card p,.more p{margin-top:6px;max-width:36em;font-size:16px;line-height:1.5}
.cover{position:relative;overflow:hidden;border-radius:10px}
.cover img{position:absolute;inset:0;width:100%;height:100%;display:block}
.framed img{padding:4% 0}
.loop img{opacity:0;animation:loop 12s infinite}
.loop img:first-child{opacity:1}
@keyframes loop{0%{opacity:0}4%,25%{opacity:1}29%,100%{opacity:0}}
.duo img{animation:duo 8s infinite}
@keyframes duo{0%{opacity:0}6%,50%{opacity:1}56%,100%{opacity:0}}
.trio{display:flex;gap:4px}
.trio img{position:static;flex:1 1 0;min-width:0}
.cover .poster{position:absolute;left:0;bottom:0;margin:0;padding:6%;max-width:none;font-size:clamp(40px,7vw,92px);line-height:0.98;font-weight:700;letter-spacing:-0.05em}
.grid > .card:not(.wide) .poster{font-size:clamp(40px,5vw,66px)}
.photos{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}
.photos img{width:100%;aspect-ratio:2 / 3;object-fit:cover;display:block;border-radius:6px}
.row{display:flex;flex-wrap:wrap;align-items:center;gap:8px 16px}
.btn{display:inline-flex;align-items:center;min-height:44px;padding:0 20px;border-radius:100px;background:#ffffff;color:#000000;font-size:15px;font-weight:700}
.btn:hover{color:#000000;background:#d0d0d0}
.tag{font-size:13px;font-weight:500;letter-spacing:0.06em;text-transform:uppercase;color:#8c8c8c}
.more{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));column-gap:24px;margin-top:56px;list-style:none}
.more li{padding:18px 0;border-top:1px solid #333333}
.more h3{font-size:17px;font-weight:700;color:#ffffff}
footer{padding-top:128px;padding-bottom:48px}
footer .big{font-size:clamp(72px,17vw,200px);line-height:0.9;font-weight:700;letter-spacing:-0.065em}
footer h2{margin-bottom:16px;font-size:22px;font-weight:500;color:#ffffff}
footer .row{margin:0 0 56px}
footer .place{margin-top:24px;font-size:14px;color:#8c8c8c}
@media (max-width:760px){
.wrap{padding-left:16px;padding-right:16px}
.menu{column-gap:18px}
.intro{padding-top:48px}
section{padding-top:64px}
.grid,.more{grid-template-columns:minmax(0,1fr)}
.cover{aspect-ratio:3 / 2!important}
.photos{grid-template-columns:repeat(2,minmax(0,1fr))}
footer{padding-top:88px}
}
@media (prefers-reduced-motion:reduce){
html{scroll-behavior:auto}
.loop img,.duo img{animation:none}
}
"""

BODY = f"""<div class="page" id="top">
<header class="wrap top">
<a class="logo" href="#top">itsjames</a>
<nav class="menu" aria-label="Main">{menu}</nav>
</header>
<main class="wrap">
<div class="intro">
<h1>I advise companies on what to wear and how to decorate it.</h1>
<p>Below is what I&rsquo;ve designed, built and shot, plus the perfume and music I make.</p>
<div class="row"><a class="btn" href="{INSTAGRAM}">Message me on Instagram</a></div>
</div>
{"".join(section(i, n, t, inner) for i, n, t, inner in SECTIONS)}</main>
<footer class="wrap">
<h2>Open to freelance work.</h2>
<div class="row"><a class="btn" href="{INSTAGRAM}">Instagram</a></div>
<p class="big" aria-hidden="true" style="color: {{{{accent}}}}">itsjames</p>
<p class="place">Cannock, Staffordshire.</p>
</footer>
</div>"""

if CANVAS:
    props = json.dumps(
        {"accent": {"editor": "color", "default": ACCENT}, "$preview": {"width": 1440, "height": HEIGHT}}
    )
    out = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>itsjames, version 2</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
{FONT}
<style>{CSS}</style>
</helmet>
{BODY}
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{props}'>
class Component extends DCLogic {{
renderVals() {{
return {{ accent: this.props.accent ?? '{ACCENT}' }};
}}
}}
</script>
</body>
</html>
"""
    target = pathlib.Path(sys.argv[sys.argv.index("--canvas") + 1])
else:
    out = f"""<!doctype html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>itsjames, portfolio</title>
<meta name="description" content="Clothing and decoration advice, design, software, fragrance and audio by itsjames.">
{FONT}
<style>{CSS}</style>
</head>
<body>
{BODY}
</body>
</html>
""".replace("{{accent}}", ACCENT)
    target = ROOT / "index.html"

target.write_text(out, encoding="utf-8")
print("wrote", target, len(out))
