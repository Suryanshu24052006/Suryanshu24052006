"""Draw the profile images. Usage: python assets/build.py

A developer's desk in front of a city: morning in light mode, night in dark mode.
Each project card is an editor window with a small painting of what the project does.
"""
import random
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
MONO = '"Cascadia Code", "SF Mono", Menlo, Consolas, "DejaVu Sans Mono", monospace'
SANS = '-apple-system, "Segoe UI", "Noto Sans", Helvetica, Arial, sans-serif'

PAL = {
    "light": dict(sky=["#8CC3DC", "#C9E2E4", "#FCE3C0"], sun="#FFF6DC", halo="#FFE7B0", far="#A9CBD1", near="#6FA0AE",
                  lit=["#D9F0E3", "#8FD3AE", "#4FAF87", "#FFE9B5"], desk="#C98A5B", edge="#9C6340", dark="#1E3A4C", metal="#35566A",
                  screen="#17303F", panel="#214457", pot="#E2704F", leaf="#2F7F68", glow="#FFD27A", title="#16303F", sub="#24485A",
                  ink="#16303F", body="#4A6270", num="#B4472B", bar="#D7E6E8", page="#F6FAF8", line="#9DB9C0"),
    "dark": dict(sky=["#0B1B33", "#17385A", "#3D5F7D"], sun="#F3EFDC", halo="#8FB6D6", far="#1E4362", near="#12304B",
                 lit=["#1F5A5C", "#2F8F76", "#57C795", "#FFC663"], desk="#6B4034", edge="#46282A", dark="#08131F", metal="#2B4A60",
                 screen="#0A1826", panel="#132B3E", pot="#D8654A", leaf="#3C9A7A", glow="#FFC663", title="#F4F1E4", sub="#C5D8E4",
                 ink="#EAF2F5", body="#A3B7C4", num="#FFC663", bar="#1F3C52", page="#12283A", line="#3E6078"),
}
CODE = ["#FF8A6B", "#6FD3B0", "#FFCB6B", "#7FB8F0", "#E9EEF0"]


def text(x, y, s, size, fill, weight=400, font=SANS, extra=""):
    return (f"<text x=\"{x}\" y=\"{y}\" font-family='{font}' font-size=\"{size}\" font-weight=\"{weight}\" "
            f'fill="{fill}" {extra}>{escape(s)}</text>')


def defs(p, brush):
    """Shared paint: sky, light glows, a brush edge and paper grain."""
    n = len(p["sky"]) - 1
    stops = "".join(f'<stop offset="{i / n:.2f}" stop-color="{c}"/>' for i, c in enumerate(p["sky"]))

    def glow(i, c, o):
        return f'<radialGradient id="{i}"><stop offset="0" stop-color="{c}" stop-opacity="{o}"/><stop offset="1" stop-color="{c}" stop-opacity="0"/></radialGradient>'
    return (f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">{stops}</linearGradient>' + glow("halo", p["halo"], .85) + glow("glow", p["glow"], .75) +
            f'<filter id="brush" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035 .06" numOctaves="3" seed="4"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="{brush}" xChannelSelector="R" yChannelSelector="G"/></filter>'
            '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="9"/>'
            '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.6 -.72"/></filter>')


def rect(x, y, w, h, fill, r=0, extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{r}" fill="{fill}" {extra}/>'


def path(d, fill="none", stroke="none", w=0, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def code(x, y, rows, gap, rng, width, h=5):
    """Lines of code as coloured brush strokes."""
    s, indent = "", 0
    for i in range(rows):
        indent = max(0, min(3, indent + rng.choice([-1, 0, 1, 1]))) if i else 0
        cx, end = x + indent * 12, x + width * rng.uniform(.5, 1)
        while cx < end - 12:
            w = min(rng.uniform(12, 46), end - cx)
            s += rect(cx, y + i * gap, w, h, rng.choice(CODE), h / 2)
            cx += w + 6
    return s


def tower(x, base, w, h, fill, p, rng, busy):
    """A building whose windows look like a contribution graph."""
    s, n = rect(x, base - h, w, h, fill), int((w - 6) // 9)
    pad = (w - n * 9 + 3) / 2
    for r in range(int((h - 10) // 9)):
        for c in range(n):
            if rng.random() < busy:
                s += rect(x + pad + c * 9, base - h + 8 + r * 9, 6, 6, rng.choices(p["lit"], (5, 4, 3, 1.3))[0], 1)
    return s


def hero(mode):
    p, rng, W, H, D = PAL[mode], random.Random(24), 846, 420, 350
    stars = "" if mode == "light" else "".join(
        f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r}" fill="#F4F1E4" opacity="{o:.2f}"/>'
        for x, y, r, o in [(rng.uniform(5, 840), rng.uniform(5, 200), rng.choice([.7, 1, 1.3]), rng.uniform(.4, .9)) for _ in range(95)] if not (x < 450 and 24 < y < 165))
    far, x = "", -8
    while x < W:
        w = rng.randint(34, 62)
        far += tower(x, D, w, rng.randint(70, 150) + (45 if x > 420 else 0), p["far"], p, rng, .1)
        x += w + 3
    near, x = "", -14
    while x < W:
        w = rng.randint(44, 74)
        near += tower(x, D, w, rng.randint(46, 104) + (40 if x > 460 else 0), p["near"], p, rng, .62)
        x += w + rng.randint(6, 22)
    monitor = (rect(640, 312, 42, 36, p["metal"]) + rect(604, 342, 114, 9, p["metal"], 4) + rect(512, 128, 298, 190, p["dark"], 9) + rect(521, 137, 280, 172, p["screen"], 3) +
               rect(521, 137, 280, 15, p["panel"]) + rect(530, 141, 50, 7, p["lit"][2], 3) + rect(588, 141, 38, 7, p["line"], 3) + rect(521, 152, 52, 157, p["panel"]) +
               "".join(rect(529 + (i % 3 > 0) * 7, 162 + i * 13, 28 - (i * 7) % 12, 4, p["line"], 2) for i in range(11)) + code(586, 164, 10, 14, rng, 200))
    laptop = (path("M 334 262 H 462 a 5 5 0 0 1 5 5 V 340 H 329 V 267 a 5 5 0 0 1 5 -5 Z", p["metal"]) + rect(336, 269, 124, 65, p["screen"]) + path("M 312 340 H 484 L 478 351 H 318 Z", p["dark"]) +
              path("M 344 324 L 362 316 L 380 318 L 398 300 L 416 302 L 434 284 L 452 278 V 334 H 344 Z", p["lit"][1], extra='opacity=".45"') +
              path("M 344 324 L 362 316 L 380 318 L 398 300 L 416 302 L 434 284 L 452 278", "none", p["lit"][2], 3))
    lamp = (path("M 74 351 H 122 L 116 342 H 80 Z", p["dark"]) + path("M 98 344 L 70 276 L 124 222", "none", p["dark"], 6) + f'<circle cx="70" cy="276" r="6" fill="{p["pot"]}"/>' +
            path("M 112 214 L 136 206 L 164 240 Q 138 262 106 254 Z", p["pot"]) + path("M 106 254 Q 138 262 164 240 Q 152 266 124 262 Z", p["glow"]))
    books = rect(176, 338, 92, 13, p["pot"], 2) + rect(182, 326, 80, 12, p["leaf"], 2) + rect(178, 315, 78, 11, p["glow"], 2)
    cat = (path("M 196 316 C 190 288 202 276 212 270 C 206 258 208 250 210 240 L 218 247 H 230 L 238 240 C 240 252 241 260 235 269 C 248 280 250 300 247 316 Z", p["dark"]) +
           path("M 244 312 Q 268 316 264 294 Q 262 284 270 280", "none", p["dark"], 7))
    plant = ("".join(path(f"M 494 324 Q {494 + dx * .3:.0f} {324 - h * .6:.0f} {494 + dx} {324 - h} Q {494 + dx * .9 + 8:.0f} {324 - h * .4:.0f} 494 324 Z", p["leaf"]) for dx, h in ((-22, 40), (-10, 62), (6, 70), (16, 46))) +
             path("M 478 322 H 511 L 506 351 H 483 Z", p["pot"]))
    mug = rect(280, 324, 24, 27, p["page"] if mode == "light" else "#D7E3E8", 3) + path("M 280 330 h -5 a 6 7 0 0 0 0 14 h 5", "none", p["page"] if mode == "light" else "#D7E3E8", 4)
    keys = path("M 556 368 H 748 L 760 394 H 544 Z", p["dark"]) + "".join(
        rect(562 - r * 3.5 + c * (15 + r * .5), 372 + r * 7, 11.5, 4.5, p["pot"] if (r, c) == (0, 0) else p["lit"][2] if (r, c) == (2, 11) else p["line"], 1.5) for r in range(3) for c in range(12))
    keys += f'<ellipse cx="792" cy="382" rx="11" ry="14" fill="{p["dark"]}"/>'
    grain = "".join(path(f"M {rng.uniform(-20, 700):.0f} {rng.uniform(360, 415):.0f} q 60 {rng.uniform(-3, 3):.0f} {rng.uniform(90, 200):.0f} 0", "none", p["edge"], 1.3, 'opacity=".45"') for _ in range(16))
    label = "Suryanshu Gautam Chandel. LLM systems and full-stack apps. A painting of a developer's desk with a cat, in front of a city."
    sun = (478, 82, 24) if mode == "dark" else (478, 100, 28)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
<defs>{defs(p, 3)}<clipPath id="page"><rect width="{W}" height="{H}" rx="10"/></clipPath></defs>
<style>
.caret {{ animation: blink 1.2s steps(2, jump-none) infinite }}
.steam {{ animation: steam 5s ease-in-out infinite }}
@keyframes blink {{ to {{ opacity: 0 }} }}
@keyframes steam {{ 0%, 100% {{ opacity: .25 }} 50% {{ opacity: .75 }} }}
@media (prefers-reduced-motion: reduce) {{ .caret, .steam {{ animation: none }} }}
</style>
<g clip-path="url(#page)">
<rect width="{W}" height="{D + 2}" fill="url(#sky)"/>{stars}
<circle cx="{sun[0]}" cy="{sun[1]}" r="110" fill="url(#halo)"/><circle cx="{sun[0]}" cy="{sun[1]}" r="{sun[2]}" fill="{p["sun"]}"/>
<g filter="url(#brush)">{far}{near}</g>
<g filter="url(#brush)">{rect(-10, D, W + 20, 80, p["desk"])}{grain}{path(f"M -10 {D} H 860", "none", p["edge"], 3)}</g>
<ellipse cx="190" cy="356" rx="190" ry="60" fill="url(#glow)" opacity=".8"/><circle cx="146" cy="262" r="74" fill="url(#glow)" opacity=".75"/>
<g filter="url(#brush)">{lamp}{books}{cat}{mug}{laptop}{plant}{monitor}{keys}</g>
<path class="steam" d="M 287 316 q -6 -8 0 -15 t 0 -15 M 297 316 q -6 -8 0 -15 t 0 -13" fill="none" stroke="{p["title"]}" stroke-width="2.2" stroke-linecap="round"/>
<rect class="caret" x="588" y="298" width="8" height="8" fill="{p["glow"]}"/>
<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".18"/>
{text(36, 66, "Suryanshu Gautam", 39, p["title"], 700, MONO, 'letter-spacing="-1"')}
{text(36, 112, "Chandel", 39, p["title"], 700, MONO, 'letter-spacing="-1"')}
{text(37, 145, "LLM systems and full-stack apps", 21, p["sub"], 600)}
</g></svg>
"""


# ---- scenes, 270 x 138, one per project ----
def finreason(p, rng):
    """Accuracy climbing from 29% to 65%."""
    pts = [(-6, 98), (30, 98), (66, 90), (102, 78), (138, 72), (174, 56), (210, 50), (250, 41), (280, 41)]
    s = f'<rect width="270" height="138" fill="url(#sky)"/>'
    for k, c in enumerate((p["far"], p["near"], p["leaf"], p["dark"])):
        s += path("M " + " L ".join(f"{x} {y + k * 17}" for x, y in pts) + " V 160 H -6 Z", c)
    s += path("M " + " L ".join(f"{x} {y}" for x, y in pts), "none", p["pot"], 4)
    return s + f'<circle cx="30" cy="98" r="7" fill="{p["page"]}" stroke="{p["pot"]}" stroke-width="4"/><circle cx="250" cy="41" r="26" fill="url(#glow)"/><circle cx="250" cy="41" r="8" fill="{p["glow"]}" stroke="{p["pot"]}" stroke-width="4"/>'


def weave(p, rng):
    """One document, three people typing."""
    s = rect(0, 0, 270, 138, p["far"]) + rect(34, 14, 202, 150, p["page"], 3)
    rows = (150, 168, 120, 160, 96, 140)
    for i, w in enumerate(rows):
        s += rect(50, 30 + i * 18, w, 6, p["line"], 3)
    for x, y, c, w in ((170, 30, CODE[0], 50), (132, 66, p["leaf"], 40), (146, 102, "#4F8FD0", 0)):
        s += (rect(x - w, y - 5, w, 16, c, 2, 'opacity=".35"') if w else "") + rect(x, y - 8, 3.5, 22, c) + path(f"M {x + 6} {y + 6} l 4 20 l 5 -7 l 9 -1 Z", c, p["page"], 1.5)
    return s


def repolens(p, rng):
    """A wall of files with the right one found."""
    s = rect(0, 0, 270, 138, p["near"])
    for r in range(4):
        for c in range(9):
            x, y = 8 + c * 29, 6 + r * 34
            s += path(f"M {x} {y} h 15 l 7 7 v 21 h -22 Z", p["far"] if (r * c) % 3 else p["line"]) + "".join(rect(x + 4, y + 11 + i * 5, 13 - (i + c) % 3 * 3, 2, p["dark"], 1, 'opacity=".5"') for i in range(3))
    s += f'<circle cx="164" cy="60" r="60" fill="url(#glow)"/><circle cx="164" cy="60" r="33" fill="{p["page"]}"/>'
    s += path("M 148 38 h 21 l 12 12 v 34 h -33 Z", p["glow"]) + "".join(rect(154, 56 + i * 8, 20 - i * 4, 3.5, p["edge"], 1.5) for i in range(3))
    return s + f'<circle cx="164" cy="60" r="33" fill="none" stroke="{p["dark"]}" stroke-width="7"/>' + path("M 189 85 L 220 118", "none", p["pot"], 12)


def tickforge(p, rng):
    """An order book: buyers on one side, sellers on the other."""
    s = f'<rect width="270" height="138" fill="url(#sky)"/><circle cx="135" cy="40" r="80" fill="url(#halo)"/>'
    for i in range(12):
        h = 10 + 100 * (i / 11) ** .75
        s += rect(124 - i * 11, 138 - h - rng.uniform(0, 8), 9, h + 12, p["leaf"]) + rect(138 + i * 11, 138 - h - rng.uniform(0, 8), 9, h + 12, p["pot"])
    return s + path("M 143 16 L 124 56 H 137 L 128 92 L 152 46 H 138 Z", p["glow"], p["dark"], 3)


def citeguard(p, rng):
    """An answer tied to the exact line in its source."""
    s = rect(0, 0, 270, 138, p["leaf"]) + f'<g transform="rotate(-4 70 70)">{rect(20, 18, 96, 140, p["page"], 3)}' + "".join(rect(32, 34 + i * 14, 72 - (i * 17) % 28, 5, p["line"], 2.5) for i in range(8))
    s += rect(27, 71, 82, 15, p["glow"], 2) + rect(32, 76, 66, 5, p["edge"], 2.5) + '</g>'
    s += path("M 152 30 H 240 a 9 9 0 0 1 9 9 V 88 a 9 9 0 0 1 -9 9 H 182 l -20 18 V 97 h -10 a 9 9 0 0 1 -9 -9 V 39 a 9 9 0 0 1 9 -9 Z", p["dark"])
    s += "".join(rect(156, 44 + i * 13, w, 5, "#E9EEF0", 2.5) for i, w in enumerate((78, 64))) + rect(156, 71, 20, 13, p["glow"], 3)
    return s + path("M 111 76 C 126 74 134 78 154 78", "none", p["glow"], 3.5, 'stroke-dasharray="1 7"')


def jobpulse(p, rng):
    """A steady heartbeat, one missed check and the alarm."""
    s = rect(0, 0, 270, 138, p["screen"])
    for r in range(3):
        for c in range(17):
            bad = (r, c) == (1, 12)
            s += rect(9 + c * 15, 12 + r * 15, 11, 11, p["pot"] if bad else rng.choice(p["lit"][1:3]), 2)
    s += f'<circle cx="194.5" cy="32.5" r="34" fill="url(#glow)"/>' + rect(189, 27, 11, 11, p["pot"], 2)
    s += path("M -4 100 H 40 l 8 -24 l 12 46 l 9 -22 H 112 l 8 -24 l 12 46 l 9 -22 H 176", "none", p["lit"][2], 4) + path("M 176 100 H 218", "none", p["pot"], 4, 'stroke-dasharray="2 9"')
    return s + path("M 226 112 q 6 -4 6 -18 a 12 12 0 0 1 24 0 q 0 14 6 18 Z", p["glow"]) + f'<circle cx="244" cy="117" r="4.5" fill="{p["glow"]}"/>'


# name, main language on GitHub, what it does (two lines), result, what the result means
CARDS = {
    "finreason": ("FinReason", "Python", "A small language model trained to", "answer questions on financial reports", "29% to 65%", "accuracy on FinQA", finreason),
    "weave": ("Weave", "TypeScript", "A shared document editor that keeps", "working offline", "39,500/s", "with 100 people typing", weave),
    "repolens": ("RepoLens", "Python", "Answers questions about a codebase", "and shows the files it used", "79%", "right file in the top 5", repolens),
    "tickforge": ("TickForge", "C++", "A stock exchange matching engine", "in C++20", "71 ns", "median per request", tickforge),
    "citeguard": ("CiteGuard", "Python", "Document search that cites its source", "or declines to answer", "88%", "off-topic questions refused", citeguard),
    "jobpulse": ("JobPulse", "Python", "Alerts you when a scheduled job or", "website stops working", "3.9x", "faster with 4 workers", jobpulse),
}


def card(mode, key):
    p = PAL[mode]
    name, lang, d1, d2, num, meaning, scene = CARDS[key]
    dots = "".join(f'<circle cx="{18 + i * 14}" cy="16" r="4.2" fill="{c}"/>' for i, c in enumerate((p["pot"], p["glow"], p["lit"][2])))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="278" height="280" viewBox="0 0 278 280" role="img" aria-label="{escape(f'{name}, {lang}. {d1} {d2}. {num} {meaning}')}">
<defs>{defs(p, 2.2)}<clipPath id="win"><rect x="4" y="3" width="270" height="165" rx="9"/></clipPath></defs>
<g clip-path="url(#win)"><rect x="4" y="3" width="270" height="27" fill="{p["bar"]}"/>{dots}{text(264, 21, lang, 13, p["body"], 600, SANS, 'text-anchor="end"')}
<g transform="translate(4 30)"><g filter="url(#brush)">{scene(p, random.Random(5))}</g><rect width="270" height="138" filter="url(#grain)" opacity=".18"/></g></g>
<rect x="4" y="3" width="270" height="165" rx="9" fill="none" stroke="{p["line"]}" stroke-width="1.5"/>
{text(4, 197, name, 20, p["ink"], 700, MONO, 'letter-spacing="-.4"')}
{text(4, 218, d1, 14.5, p["body"])}
{text(4, 236, d2, 14.5, p["body"])}
<text x="4" y="264" font-family='{MONO}' fill="{p["num"]}"><tspan font-size="19" font-weight="700" letter-spacing="-.6">{escape(num)}</tspan><tspan dx="8" font-family='{SANS}' font-size="14.5" fill="{p["body"]}">{escape(meaning)}</tspan></text>
</svg>
"""


files = {}
for m in PAL:
    files[f"hero-{m}"] = hero(m)
    for k in CARDS:
        files[f"card-{k}-{m}"] = card(m, k)
for old in OUT.glob("*.svg"):
    old.unlink()
for name, svg in files.items():
    ET.fromstring(svg)
    (OUT / f"desk-{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
print(len(files), "images written,", max(len(s) for s in files.values()) // 1024, "KB largest")
