"""Draw the profile images. Usage: python assets/build.py

Light mode is the Varanasi ghats at sunrise, dark mode the same place at night.
One lamp floats on the river for each project.
"""
import random
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
SERIF = '"Palatino Linotype", Palatino, "Book Antiqua", "URW Palladio L", Georgia, serif'
PROJECTS = 17

PAL = {
    "light": dict(sky=["#7FA6C9", "#C3C6DC", "#F3C3BC", "#F9D9A8"], sun="#FFF3CF", halo="#FFE2A0", far="#A79CBF",
                  back="#B68FAE", mid="#8F5F8A", front="#5E3A6B", step=["#C98B8F", "#B4767F", "#9A6275", "#7C4C69", "#5E3A6B"],
                  water=["#F0C5AE", "#A9A9C6", "#4F7C9C"], ripple="#FFF1D6", window="#FFE3A1", title="#27264F", sub="#34335E",
                  boat="#3B2650", cloth=["#E9A13B", "#C8504F", "#F6E3C0"], flame="#FFF6D8", glow="#FFC04D",
                  ink="#27264F", body="#4B4C6B", num="#9A3F5B"),
    "dark": dict(sky=["#0F1638", "#1D2658", "#3B3670", "#6A4A7C"], sun="#F4EBD2", halo="#A9A6D8", far="#2C2F63",
                 back="#3A376F", mid="#2A2A5C", front="#191B42", step=["#4C4380", "#403A74", "#343266", "#282956", "#191B42"],
                 water=["#584A7D", "#27305F", "#0E1735"], ripple="#8E8FC9", window="#FFC766", title="#FBF1DC", sub="#D9D3EA",
                 boat="#0B0F2A", cloth=["#C98432", "#9E4358", "#B9A9C9"], flame="#FFF3C4", glow="#FFB03A",
                 ink="#F1EAFB", body="#B4B4CF", num="#FFC766"),
}


def text(x, y, s, size, fill, weight=400, extra=""):
    return (f"<text x=\"{x}\" y=\"{y}\" font-family='{SERIF}' font-size=\"{size}\" font-weight=\"{weight}\" "
            f'fill="{fill}" {extra}>{escape(s)}</text>')


def grad(id_, colours, x2=0, y2=1):
    n = len(colours) - 1
    stops = "".join(f'<stop offset="{i / n:.2f}" stop-color="{c}"/>' for i, c in enumerate(colours))
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}">{stops}</linearGradient>'


def defs(p, brush=3.2):
    """Shared paint: gradients, lamp glow, a brush edge and paper grain."""
    return (grad("sky", p["sky"]) + grad("water", p["water"]) +
            f'<radialGradient id="glow"><stop offset="0" stop-color="{p["glow"]}" stop-opacity=".95"/>'
            f'<stop offset=".35" stop-color="{p["glow"]}" stop-opacity=".35"/><stop offset="1" stop-color="{p["glow"]}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="halo"><stop offset="0" stop-color="{p["halo"]}" stop-opacity=".9"/><stop offset="1" stop-color="{p["halo"]}" stop-opacity="0"/></radialGradient>'
            f'<filter id="brush" x="-5%" y="-5%" width="110%" height="110%"><feTurbulence type="fractalNoise" baseFrequency=".035 .06" numOctaves="3" seed="4"/>'
            f'<feDisplacementMap in="SourceGraphic" scale="{brush}" xChannelSelector="R" yChannelSelector="G"/></filter>'
            '<filter id="grain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".8" numOctaves="2" seed="9"/>'
            '<feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.6 -.72"/></filter>')


def temple(x, base, w, h, fill, line, flag):
    """A North Indian curved temple tower (shikhara)."""
    a, top = w / 2, base - h
    s = (f'<path d="M {x - a} {base} V {base - h * .22:.1f} C {x - a * .95:.1f} {base - h * .6:.1f} {x - a * .5:.1f} {top + h * .16:.1f} {x - a * .2:.1f} {top + h * .1:.1f} '
         f'H {x + a * .2:.1f} C {x + a * .5:.1f} {top + h * .16:.1f} {x + a * .95:.1f} {base - h * .6:.1f} {x + a} {base - h * .22:.1f} V {base} Z" fill="{fill}"/>'
         f'<ellipse cx="{x}" cy="{top + h * .085:.1f}" rx="{a * .32:.1f}" ry="{h * .025 + 1:.1f}" fill="{fill}"/>'
         f'<path d="M {x} {top + h * .07:.1f} V {top - 12:.1f}" stroke="{fill}" stroke-width="2"/>'
         f'<path d="M {x} {top - 12:.1f} l 15 4 l -15 5 z" fill="{flag}"/>')
    for k in (-.5, 0, .5):
        s += (f'<path d="M {x + a * k:.1f} {base - h * .2:.1f} Q {x + a * k * .95:.1f} {base - h * .6:.1f} {x + a * k * .25:.1f} {top + h * .13:.1f}" '
              f'fill="none" stroke="{line}" stroke-width="1.4" opacity=".55"/>')
    return s


def house(x, base, w, h, fill, win, rng, lit=.6):
    """A riverside house with a small roof wall and arched windows."""
    s = f'<path d="M {x} {base} V {base - h} h {w} V {base} Z M {x - 3} {base - h - 5} h {w + 6} v 6 h {-w - 6} z" fill="{fill}"/>'
    n = max(1, int(w // 17))
    gap = w / n
    for row in range(int((h - 12) // 24)):
        for i in range(n):
            if rng.random() < lit:
                wx, wy = x + gap * (i + .5) - 3, base - h + 13 + row * 24
                s += f'<path d="M {wx:.1f} {wy + 9:.1f} v -6 a 3 3.5 0 0 1 6 0 v 6 z" fill="{win}" opacity="{rng.choice([.6, .8, 1])}"/>'
    return s


def parasol(x, y, r, colour, pole):
    return (f'<path d="M {x} {y} l 3 {r * 1.15:.1f}" stroke="{pole}" stroke-width="1.8"/>'
            f'<path d="M {x - r} {y + 3} Q {x - r * .5:.1f} {y - r * .62:.1f} {x} {y - r * .62:.1f} Q {x + r * .5:.1f} {y - r * .62:.1f} {x + r} {y + 3} Q {x} {y - 3} {x - r} {y + 3} Z" fill="{colour}"/>')


def boat(x, y, k, p, stripe):
    return (f'<g transform="translate({x} {y}) scale({k})"><path d="M -62 -13 Q -46 3 -30 4 H 34 Q 52 2 68 -19 Q 56 15 32 17 H -30 Q -52 14 -62 -13 Z" fill="{p["boat"]}"/>'
            f'<path d="M -45 0 Q -34 8 -26 8 H 32 Q 46 7 55 -2" fill="none" stroke="{stripe}" stroke-width="3"/>'
            f'<path d="M -20 4 V -11 Q 2 -22 24 -11 V 4" fill="none" stroke="{p["boat"]}" stroke-width="2.5"/><path d="M -25 -10 Q 2 -27 29 -10 Z" fill="{stripe}"/></g>')


def lamp(x, y, k, p, delay=0.0, wet=True):
    streak = f'<ellipse cy="13" rx="4.5" ry="15" fill="{p["glow"]}" opacity=".4"/>' if wet else ""
    return (f'<g transform="translate({x:.0f} {y:.0f}) scale({k:.2f})"><g class="lamp" style="animation-delay:-{delay:.1f}s">'
            f'<ellipse cy="-6" rx="25" ry="23" fill="url(#glow)"/>{streak}'
            f'<path d="M 0 -17 Q 6 -8 0 -3 Q -6 -8 0 -17 Z" fill="{p["flame"]}"/>'
            f'<path d="M -11 -4 Q 0 1 11 -4 Q 7 6 0 6 Q -7 6 -11 -4 Z" fill="{p["cloth"][1]}"/></g></g>')


def ripples(p, rng, n, x0, x1, y0, y1):
    s = ""
    for _ in range(n):
        y = y0 + (y1 - y0) * rng.random()
        d = (y - y0) / (y1 - y0)
        w = 12 + 48 * d * rng.random() + 8
        x = x0 + (x1 - x0) * rng.random()
        s += f'<path d="M {x:.0f} {y:.0f} q {w / 2:.0f} {-1 - 2 * d:.1f} {w:.0f} 0" fill="none" stroke="{p["ripple"]}" stroke-width="{.8 + 1.4 * d:.1f}" stroke-linecap="round" opacity="{.18 + .3 * rng.random():.2f}"/>'
    return s


def hero(mode):
    p, rng, W, H, R = PAL[mode], random.Random(11), 846, 420, 276
    night = [(rng.uniform(8, 838), rng.uniform(8, 170)) for _ in range(95)]
    stars = "" if mode == "light" else "".join(
        f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rng.choice([.7, .9, 1.3])}" fill="#FBF1DC" opacity="{rng.uniform(.35, .9):.2f}"/>' for x, y in night if not (x < 450 and 26 < y))
    city = "".join(house(x, 232, w, h, p["back"], p["window"], rng, .28) for x, w, h in
                   [(470, 44, 48), (520, 52, 78), (578, 40, 62), (626, 58, 104), (690, 46, 88), (742, 60, 122), (806, 50, 104)])
    city += temple(556, 232, 44, 128, p["back"], p["mid"], p["cloth"][0]) + temple(716, 232, 60, 186, p["back"], p["mid"], p["cloth"][1])
    near = "".join(house(x, 246, w, h, p["mid"], p["window"], rng, .5) for x, w, h in
                   [(514, 40, 34), (596, 52, 58), (676, 40, 46), (770, 84, 82)])
    near += temple(576, 246, 34, 84, p["mid"], p["front"], p["cloth"][1]) + temple(744, 246, 46, 128, p["mid"], p["front"], p["cloth"][0])
    steps = "".join(f'<path d="M {x} {y} H 860 V {y + 30} H {x - 9} Z" fill="{c}"/><path d="M {x} {y} H 860" stroke="{p["ripple"]}" stroke-width="1" opacity=".35"/>'
                    for x, y, c in zip((492, 470, 447, 421, 394), (231, 241, 251, 261, 271), p["step"]))
    shades = (parasol(540, 228, 15, p["cloth"][0], p["front"]) + parasol(630, 233, 18, p["cloth"][2], p["front"]) +
              parasol(664, 240, 16, p["cloth"][1], p["front"]) + parasol(790, 234, 20, p["cloth"][0], p["front"]) + parasol(498, 246, 13, p["cloth"][2], p["front"]))
    glint = "".join(f'<path d="M {206 - w / 2 + rng.uniform(-6, 6):.0f} {y} h {w}" stroke="{p["sun"]}" stroke-width="2.6" stroke-linecap="round" opacity=".6"/>'
                    for y, w in zip(range(284, 372, 9), (52, 38, 58, 30, 46, 24, 40, 20, 28, 14)))
    spots = [(58, 300), (118, 330), (92, 382), (286, 298), (322, 340), (262, 378), (372, 312), (404, 376), (440, 334), (478, 392), (520, 318),
             (566, 362), (640, 398), (676, 328), (730, 372), (786, 322), (808, 394)]
    assert len(spots) == PROJECTS
    lamps = "".join(lamp(x, y, .5 + (y - 290) / 130, p, rng.uniform(0, 5)) for x, y in sorted(spots, key=lambda s: s[1]))
    sun_y = 246 if mode == "light" else 226
    label = "Suryanshu Gautam Chandel, B.Tech, IIT (BHU) Varanasi. I build LLM systems and full-stack apps, and I measure how well they work. A painting of the Varanasi ghats with 17 lamps on the river, one for each project."
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">
<defs>{defs(p)}<clipPath id="page"><rect width="{W}" height="{H}" rx="10"/></clipPath></defs>
<style>
.lamp {{ animation: float 5s ease-in-out infinite }}
@keyframes float {{ 0%, 100% {{ transform: translateY(0); opacity: 1 }} 50% {{ transform: translateY(-2.5px); opacity: .86 }} }}
@media (prefers-reduced-motion: reduce) {{ .lamp {{ animation: none }} }}
</style>
<g clip-path="url(#page)">
<rect width="{W}" height="{R + 4}" fill="url(#sky)"/>{stars}
<circle cx="206" cy="{sun_y}" r="150" fill="url(#halo)"/><circle cx="206" cy="{sun_y}" r="33" fill="{p["sun"]}"/>
<g filter="url(#brush)">
<path d="M -10 {R + 6} V 262 Q 60 250 130 259 T 290 260 T 470 256 V {R + 6} Z" fill="{p["far"]}"/>
{city}{near}</g>
<rect y="{R}" width="{W}" height="{H - R}" fill="url(#water)"/>
<g filter="url(#brush)">{steps}{shades}
<path d="M 385 301 H 860 V 326 Q 700 334 560 318 T 385 301 Z" fill="{p["front"]}" opacity=".28"/>{glint}{ripples(p, rng, 80, 0, 820, 288, 414)}
{boat(456, 302, .62, p, p["cloth"][2])}{boat(186, 350, 1.0, p, p["cloth"][0])}</g>
{lamps}
<rect width="{W}" height="{H}" filter="url(#grain)" opacity=".2"/>
{text(36, 68, "Suryanshu Gautam", 45, p["title"], 700, 'letter-spacing="-.6"')}
{text(36, 115, "Chandel", 45, p["title"], 700, 'letter-spacing="-.6"')}
{text(37, 149, "B.Tech, IIT (BHU) Varanasi", 23, p["sub"], 700)}
</g></svg>
"""


# ---- one small scene per project, each drawn from what the project does ----
def finreason(p, rng):
    """Two hills with heights in the ratio 29 to 65."""
    s = f'<circle cx="62" cy="54" r="40" fill="url(#halo)"/><circle cx="62" cy="54" r="13" fill="{p["sun"]}"/>'
    for i, c in enumerate(p["step"]):
        d = i * 13
        s += f'<path d="M {-20 + d} 160 Q {66} {160 - 2 * (52 - d * .8):.0f} {152 - d} 160 Z M {88 + d} 160 Q 196 {160 - 2 * (117 - d * 1.7):.0f} {304 - d} 160 Z" fill="{c}"/>'
    return s + lamp(196, 47, .75, p, wet=False) + lamp(66, 110, .55, p, wet=False)


def weave(p, rng):
    """Threads from many hands crossing into one cloth."""
    cs = [p["cloth"][0], p["cloth"][1], p["cloth"][2], p["step"][1]]
    s = f'<rect width="278" height="160" fill="{p["front"]}"/>'
    for r in range(8):
        s += f'<rect y="{r * 20 + 3}" width="278" height="14" fill="{cs[(r * 3) % 4]}"/>'
    for c in range(14):
        for r in range(8):
            if (r + c) % 2:
                s += f'<rect x="{c * 20 + 3}" y="{r * 20 - 3}" width="14" height="26" fill="{cs[(c + 1) % 4]}"/><path d="M {c * 20 + 10} {r * 20 - 2} v 24" stroke="{p["front"]}" opacity=".25"/>'
    return s


def repolens(p, rng):
    """Shelves of files, with a lamp beside the one you need."""
    s = f'<rect width="278" height="160" fill="{p["front"]}"/>'
    cs = p["step"][:4] + [p["cloth"][2], p["far"]]
    for base in (64, 110, 156):
        x = 4
        while x < 272:
            w, h = rng.randint(7, 14), rng.randint(24, 36)
            if not (base == 110 and 150 < x + w and x < 205):
                s += f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{rng.choice(cs)}"/><path d="M {x + 2} {base - h + 6} h {w - 4}" stroke="{p["front"]}" opacity=".6"/>'
            x += w + 2
        s += f'<rect y="{base}" width="278" height="5" fill="{p["boat"]}"/>'
    return s + f'<rect x="156" y="70" width="14" height="40" fill="{p["cloth"][0]}"/><path d="M 159 78 h 8 M 159 83 h 8" stroke="{p["boat"]}" stroke-width="1.5"/>' + lamp(190, 104, 1.05, p, wet=False)


def tickforge(p, rng):
    """Buy and sell orders as a skyline and its reflection."""
    s = f'<rect y="84" width="278" height="80" fill="url(#water)"/><circle cx="139" cy="60" r="70" fill="url(#halo)"/><circle cx="139" cy="60" r="17" fill="{p["sun"]}"/>'
    for i in range(23):
        d = abs(i - 11) / 11
        up, down = 8 + 50 * d ** .8 + rng.uniform(-6, 6), 7 + 44 * d ** .8 + rng.uniform(-6, 6)
        s += f'<rect x="{i * 12 + 2}" y="{84 - up:.0f}" width="9" height="{up:.0f}" fill="{p["front"]}"/><rect x="{i * 12 + 2}" y="87" width="9" height="{down:.0f}" fill="{p["cloth"][1]}" opacity=".85"/>'
    return s + f'<path d="M 0 85.5 H 278" stroke="{p["ripple"]}" stroke-width="2"/>'


def citeguard(p, rng):
    """A gate at the top of the steps, open to supported answers."""
    s = f'<circle cx="139" cy="70" r="100" fill="url(#halo)"/><path d="M 40 130 V 44 H 62 V 34 H 216 V 44 H 238 V 130 Z" fill="{p["mid"]}"/>'
    s += f'<path d="M 34 44 h 34 l -17 -20 z M 210 44 h 34 l -17 -20 z" fill="{p["front"]}"/><path d="M 96 130 V 84 Q 98 58 139 46 Q 180 58 182 84 V 130 Z" fill="{p["window"]}"/>'
    s += f'<path d="M 96 130 V 84 Q 97 70 108 61 L 116 72 V 136 Z M 182 130 V 84 Q 181 70 170 61 L 162 72 V 136 Z" fill="{p["front"]}"/>'
    for i, c in enumerate(p["step"]):
        s += f'<rect x="{82 - i * 24}" y="{128 + i * 7}" width="{114 + i * 48}" height="9" fill="{c}"/>'
    return s + lamp(66, 126, .7, p, wet=False) + lamp(212, 126, .7, p, wet=False)


def jobpulse(p, rng):
    """Four boats on watch, one for each worker."""
    s = f'<rect y="70" width="278" height="94" fill="url(#water)"/><path d="M 0 72 Q 60 54 130 66 T 278 60 V 74 H 0 Z" fill="{p["far"]}"/>' + ripples(p, rng, 26, 0, 260, 80, 156)
    for x, y, k, c in ((206, 86, .42, 2), (84, 98, .52, 0), (196, 120, .68, 1), (82, 144, .8, 2)):
        s += boat(x, y, k, p, p["cloth"][c]) + lamp(x + 60 * k, y - 15 * k, k, p)
    return s


# name, what it does (two lines), result, what the result means
CARDS = {
    "finreason": ("FinReason", "A small language model trained to", "answer questions on financial reports", "29% to 65%", "accuracy on FinQA", finreason),
    "weave": ("Weave", "A shared document editor that keeps", "working offline", "39,500/s", "with 100 people typing", weave),
    "repolens": ("RepoLens", "Answers questions about a codebase", "and shows the files it used", "79%", "right file in the top 5", repolens),
    "tickforge": ("TickForge", "A stock exchange matching engine", "in C++20", "71 ns", "median per request", tickforge),
    "citeguard": ("CiteGuard", "Document search that cites its source", "or declines to answer", "88%", "off-topic questions refused", citeguard),
    "jobpulse": ("JobPulse", "Alerts you when a scheduled job or", "website stops working", "3.9x faster", "with 4 workers", jobpulse),
}
LEFT = [(4, 76), (20, 52), (50, 36), (90, 26), (139, 15)]
POINTS = LEFT + [(278 - x, y) for x, y in LEFT[-2::-1]]
ARCH = "M 4 158 V 76 " + " ".join(f"A {r} {r} 0 0 1 {x} {y}" for (x, y), r in zip(POINTS[1:], (20, 21, 26, 36, 36, 26, 21, 20))) + " V 158 Z"


def card(mode, key):
    p = PAL[mode]
    name, d1, d2, num, meaning, scene = CARDS[key]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="278" height="272" viewBox="0 0 278 272" role="img" aria-label="{escape(f'{name}. {d1} {d2}. {num} {meaning}')}">
<defs>{defs(p, 2.4)}<clipPath id="arch"><path d="{ARCH}"/></clipPath></defs>
<g clip-path="url(#arch)"><rect width="278" height="160" fill="url(#sky)"/><g filter="url(#brush)">{scene(p, random.Random(5))}</g>
<rect width="278" height="160" filter="url(#grain)" opacity=".2"/></g>
<path d="{ARCH}" fill="none" stroke="{p["num"]}" stroke-width="2.5" stroke-linejoin="round"/>
{text(4, 188, name, 23, p["ink"], 700)}
{text(4, 209, d1, 15, p["body"])}
{text(4, 227, d2, 15, p["body"])}
<text x="4" y="256" font-family='{SERIF}' fill="{p["num"]}"><tspan font-size="21" font-weight="700">{escape(num)}</tspan><tspan dx="7" font-size="15" fill="{p["body"]}">{escape(meaning)}</tspan></text>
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
    (OUT / f"ghat-{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
print(len(files), "images written,", max(len(s) for s in files.values()) // 1024, "KB largest")
