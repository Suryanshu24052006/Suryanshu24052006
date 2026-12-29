"""Build the profile images. Usage: python assets/build.py <path to a clone of Furina-he/gitskins>

Colours and halftone dots come from the GitSkins "riso-duotone" theme (MIT). Layout, mascot and words are my own.
"""
import importlib.util
import json
import sys
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
THEME = Path(sys.argv[1]) / "themes" / "riso-duotone"
spec = importlib.util.spec_from_file_location("riso", THEME / "generator.py")
gs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gs)
TOKENS = json.loads((THEME / "meta.json").read_text(encoding="utf-8"))["tokens"]
BIG = '"Segoe UI Black", "Arial Black", "Inter", system-ui, sans-serif'
SANS = '"Inter", -apple-system, "Segoe UI", Helvetica, Arial, sans-serif'
DARK, CREAM = "#17203B", "#FDFBF5"


def text(x, y, s, size, fill, weight=500, font=SANS, extra=""):
    return (f"<text x=\"{x}\" y=\"{y}\" font-family='{font}' font-size=\"{size}\" font-weight=\"{weight}\" "
            f'fill="{fill}" {extra}>{escape(s)}</text>')


def misprint(x, y, s, size, ink, plate):
    """Big type with a second ink plate printed slightly off."""
    e = 'letter-spacing="-1"'
    return text(x + 3.5, y + 3.5, s, size, plate, 900, BIG, e) + text(x, y, s, size, ink, 900, BIG, e)


def hero(mode):
    t = TOKENS[mode]
    facts = "29% → 65% on FinQA   ✶   71 ns per order   ✶   17 projects   ✶   14 online demos   ✶   0 made-up numbers   ✶   "
    w = 980
    ticker = "".join(text(i * w, 330, facts, 17, DARK, 800, SANS, f'textLength="{w - 14}" xml:space="preserve"')
                     for i in range(2))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="846" height="346" viewBox="0 0 846 346" role="img" aria-label="Suryanshu Gautam Chandel, IIT (BHU) Varanasi. My AI is allowed to say I don't know. Yours just makes stuff up.">
<defs>{gs.halftone_pattern("dots", t["secondary"], 0.5, 9, 1.9)}<clipPath id="card"><rect width="846" height="346" rx="18"/></clipPath></defs>
<style>
.tick {{ animation: tick 26s linear infinite }}
.look {{ animation: look 6s ease-in-out infinite }}
.lid {{ animation: lid 6s ease-in-out infinite; transform-box: fill-box; transform-origin: top }}
@keyframes tick {{ to {{ transform: translateX(-{w}px) }} }}
@keyframes look {{ 0%, 38%, 100% {{ transform: translateX(-9px) }} 48%, 88% {{ transform: translateX(9px) }} }}
@keyframes lid {{ 0%, 41%, 46%, 100% {{ transform: scaleY(1) }} 43.5% {{ transform: scaleY(2.35) }} }}
@media (prefers-reduced-motion: reduce) {{ .tick, .look, .lid {{ animation: none !important }} }}
</style>
<g clip-path="url(#card)">
<rect width="846" height="346" fill="{t["surface"]}"/>
<circle cx="716" cy="150" r="190" fill="url(#dots)"/>
{text(34, 50, "Suryanshu Gautam Chandel", 21, t["ink"], 800)}
{text(34, 73, "B.Tech, IIT (BHU) Varanasi", 15, t["sub"], 500)}
{misprint(32, 137, "My AI is allowed", 50, t["ink"], t["secondary"])}
{misprint(32, 192, "to say “I don’t", 50, t["ink"], t["secondary"])}
{misprint(32, 247, "know.”", 50, t["ink"], t["secondary"])}
{text(226, 246, "Yours just makes stuff up.", 20, t["ink"], 600)}
<g transform="rotate(5 700 150)">
<path d="M 628 72 h 144 a 34 34 0 0 1 34 34 v 74 a 34 34 0 0 1 -34 34 h -72 l -44 40 v -40 h -28 a 34 34 0 0 1 -34 -34 v -74 a 34 34 0 0 1 34 -34 z" fill="{t["accent"]}" transform="translate(7 7)"/>
<path d="M 628 72 h 144 a 34 34 0 0 1 34 34 v 74 a 34 34 0 0 1 -34 34 h -72 l -44 40 v -40 h -28 a 34 34 0 0 1 -34 -34 v -74 a 34 34 0 0 1 34 -34 z" fill="{t["secondary"]}" stroke="{DARK}" stroke-width="4" stroke-linejoin="round"/>
<circle cx="662" cy="132" r="25" fill="{CREAM}" stroke="{DARK}" stroke-width="4"/><circle cx="738" cy="132" r="25" fill="{CREAM}" stroke="{DARK}" stroke-width="4"/>
<g class="look"><circle cx="662" cy="139" r="10" fill="{DARK}"/><circle cx="738" cy="139" r="10" fill="{DARK}"/></g>
<g class="lid"><path d="M 637 130 a 25 25 0 0 1 50 0 z M 713 130 a 25 25 0 0 1 50 0 z" fill="{t["secondary"]}" stroke="{DARK}" stroke-width="4" stroke-linejoin="round"/></g>
<path d="M 632 95 l 48 10 M 716 98 l 44 -14" stroke="{DARK}" stroke-width="6" stroke-linecap="round"/>
<path d="M 676 186 q 26 -2 48 -13" fill="none" stroke="{DARK}" stroke-width="5" stroke-linecap="round"/>
</g>
<rect y="304" width="846" height="42" fill="{t["highlight"]}"/>
<g class="tick" transform="translate(0 0)">{ticker}</g>
</g></svg>
"""


# name, joke (two lines), number, what the number means (two lines), colour
CARDS = {
    "finreason": ("FinReason", "Made a tiny AI do finance", "homework. On a laptop.", "29% → 65%", "accuracy on FinQA,", "before and after training", "secondary"),
    "weave": ("Weave", "Wi-Fi died? Keep typing.", "It sorts itself out later.", "39,500/s", "edits delivered with", "100 people in one doc", "accent"),
    "repolens": ("RepoLens", "Answers questions about", "code. Brings receipts.", "79%", "right file in the top 5", "(plain BM25: 64%)", "highlight"),
    "tickforge": ("TickForge", "Matches stock orders. You", "blinked and missed a lot.", "71 ns", "median per request,", "in C++20", "tertiary"),
    "citeguard": ("CiteGuard", "Quotes the source or says", "no. Very healthy habit.", "88%", "off-topic questions refused", "(plain RAG: 0%)", "secondary"),
    "jobpulse": ("JobPulse", "Your cron job died quietly.", "This one tells on it.", "3.9x", "faster checks with", "4 workers instead of 1", "accent"),
}
INK_ON = {"secondary": DARK, "accent": CREAM, "highlight": DARK, "tertiary": DARK}


def card(mode, key):
    t = TOKENS[mode]
    name, j1, j2, num, m1, m2, c = CARDS[key]
    fg = DARK if mode == "dark" else INK_ON[c]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="278" height="252" viewBox="0 0 278 252" role="img" aria-label="{escape(f'{name}. {j1} {j2} {num}: {m1} {m2}')}">
<defs>{gs.halftone_pattern("d", fg, 0.16, 8, 1.6)}</defs>
<rect x="7" y="7" width="268" height="242" rx="16" fill="{t["ink"]}"/>
<rect x="2" y="2" width="268" height="242" rx="16" fill="{t["surface"]}" stroke="{t["ink"]}" stroke-width="3"/>
<path d="M 3.5 128 H 268.5 V 228 a 14.5 14.5 0 0 1 -14.5 14.5 H 18 a 14.5 14.5 0 0 1 -14.5 -14.5 z" fill="{t[c]}"/>
<path d="M 3.5 128 H 268.5 V 228 a 14.5 14.5 0 0 1 -14.5 14.5 H 18 a 14.5 14.5 0 0 1 -14.5 -14.5 z" fill="url(#d)"/>
<path d="M 2 128 H 270" stroke="{t["ink"]}" stroke-width="3"/>
{text(20, 44, name, 25, t["ink"], 900, BIG, 'letter-spacing="-0.5"')}
{text(20, 78, j1, 16, t["sub"], 600)}
{text(20, 101, j2, 16, t["sub"], 600)}
{text(20, 176, num, 36, fg, 900, BIG, 'letter-spacing="-1"')}
{text(20, 203, m1, 14.5, fg, 700)}
{text(20, 222, m2, 14.5, fg, 700)}
</svg>
"""


def button(mode, label, w, c):
    t = TOKENS[mode]
    fg = DARK if mode == "dark" else INK_ON[c]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="46" viewBox="0 0 {w} 46" role="img" aria-label="{escape(label)}">
<rect x="6" y="6" width="{w - 7}" height="38" rx="19" fill="{t["ink"]}"/>
<rect x="1.5" y="1.5" width="{w - 7}" height="38" rx="19" fill="{t[c]}" stroke="{t["ink"]}" stroke-width="3"/>
{text((w - 4) / 2, 26, label, 15.5, fg, 800, SANS, 'text-anchor="middle"')}
</svg>
"""


files = {}
for m in ("light", "dark"):
    files[f"hero-{m}"] = hero(m)
    files[f"btn-3d-{m}"] = button(m, "Spin my projects in 3D", 216, "highlight")
    files[f"btn-linkedin-{m}"] = button(m, "LinkedIn, where I behave", 226, "accent")
    for k in CARDS:
        files[f"card-{k}-{m}"] = card(m, k)
for old in OUT.glob("*.svg"):
    old.unlink()
for name, svg in files.items():
    ET.fromstring(svg)
    (OUT / f"riso-{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
print(len(files), "images written")
