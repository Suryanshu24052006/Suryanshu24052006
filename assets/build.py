"""Build the profile images. Usage: python assets/build.py <path to a clone of Furina-he/gitskins>

Colours, grid, section bars and buttons come from the GitSkins "blueprint-cad" theme (MIT).
"""
import importlib.util
import sys
import xml.etree.ElementTree as ET
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location(
    "blueprint", Path(sys.argv[1]) / "themes" / "blueprint-cad" / "generator.py")
gs = importlib.util.module_from_spec(spec)
spec.loader.exec_module(gs)
SANS, MONO = gs.FONT_SANS, gs.FONT_MONO


def text(x, y, s, size, fill, weight=400, font=SANS, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-family=\'{font}\' font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def block(cx, cy, w, h, t, color):
    """An isometric block whose top face is centred on (cx, cy)."""
    d = w / 2
    top = f"{cx},{cy - d} {cx + w},{cy} {cx},{cy + d} {cx - w},{cy}"
    left = f"{cx - w},{cy} {cx},{cy + d} {cx},{cy + d + h} {cx - w},{cy + h}"
    right = f"{cx + w},{cy} {cx},{cy + d} {cx},{cy + d + h} {cx + w},{cy + h}"
    return (f'<g stroke="{color}" stroke-width="1.3" stroke-linejoin="round">'
            f'<polygon points="{left}" fill="{t["bg"]}"/><polygon points="{right}" fill="{t["schematic_bg"]}"/>'
            f'<polygon points="{top}" fill="{t["panel"]}"/>'
            f'<polygon points="{top}" fill="{color}" fill-opacity="0.22"/></g>')


def hero(mode):
    t = gs.THEMES[mode]
    steps = [(622, 92, 22, "Retrieve", t["cyan"]), (694, 128, 34, "Reason", t["accent"]),
             (766, 164, 22, "Verify", t["teal"])]
    path = "M 622 92 L 694 128 L 766 164"
    art = f'<path d="{path}" fill="none" stroke="{t["line_soft"]}" stroke-width="2" stroke-dasharray="4 4"/>'
    for x, y, h, label, color in steps:
        art += block(x, y, 24, h, t, color)
        art += text(x + 32, y - 10, label, 13, t["text"], 700)
    cols = [(28, "EDUCATION", "B.Tech, IIT (BHU) Varanasi", t["text"]),
            (300, "I BUILD", "LLM systems, full-stack apps", t["accent"]),
            (580, "PROJECTS", "17", t["text"]), (700, "ONLINE DEMOS", "14", t["teal"])]
    foot = "".join(text(x, 246, a, 10.5, t["text_muted"], 600, MONO) + text(x, 270, b, 17, c, 700)
                   for x, a, b, c in cols)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="846" height="290" viewBox="0 0 846 290" role="img" aria-label="Suryanshu Gautam Chandel. LLM systems and full-stack apps, measured and tested.">
{gs.grid_defs("hero-" + mode, t["grid_minor"], t["grid_major"])}
<style>
.dot {{ offset-path: path("{path}"); animation: go 4.5s ease-in-out infinite; }}
@keyframes go {{ 0% {{ offset-distance: 0%; opacity: 0 }} 12% {{ opacity: 1 }} 88% {{ opacity: 1 }} 100% {{ offset-distance: 100%; opacity: 0 }} }}
@media (prefers-reduced-motion: reduce) {{ .dot {{ animation: none !important; opacity: 0 }} }}
</style>
<rect x="0.5" y="0.5" width="845" height="289" fill="{t["bg"]}"/>
<rect x="1" y="1" width="844" height="288" fill="url(#gmaj-hero-{mode})"/>
<rect x="0.5" y="0.5" width="845" height="289" fill="none" stroke="{t["line"]}" stroke-width="1.2"/>
{text(26, 84, "Suryanshu", 50, t["text"], 800, extra='letter-spacing="-0.5"')}
{text(26, 134, "Gautam Chandel", 50, t["text"], 800, extra='letter-spacing="-0.5"')}
{text(28, 170, "I build LLM systems and full-stack apps,", 17, t["text_sub"], 600)}
{text(28, 193, "then measure how well they really work.", 17, t["text_sub"], 600)}
{art}
<circle class="dot" r="5" fill="{t["amber"]}"/>
<rect x="1" y="222" width="844" height="67" fill="{t["panel"]}"/>
<line x1="0.5" y1="221.5" x2="845.5" y2="221.5" stroke="{t["line"]}"/>
{foot}
</svg>
"""


# name, what it is (two lines), big number, what the number means, stack
CARDS = {
    "finreason": ("FinReason", "A 1.7B model fine-tuned on a laptop GPU to", "answer questions on financial reports.",
                  "29% → 65%", "FinQA test accuracy", "PyTorch · QLoRA · GRPO · FastAPI"),
    "weave": ("Weave", "Collaborative editor that works offline,", "on a CRDT written from scratch.",
              "39,500/s", "deliveries, 100 people typing", "TypeScript · React · WebSockets"),
    "repolens": ("RepoLens", "Answers questions about a codebase and", "checks every file:line citation.",
                 "79% vs 64%", "right file in top 5, vs BM25", "Python · Embeddings · AST graph"),
    "tickforge": ("TickForge", "Limit-order-book matching engine, tested", "on 500,000 random orders.",
                  "71 ns", "median per request", "C++20 · Lock-free queues · Fuzzing"),
    "citeguard": ("CiteGuard", "Document Q&A that shows an exact quote", "or refuses to answer.",
                  "88% vs 0%", "off-topic refused, vs plain RAG", "FastAPI · Qdrant · Cross-encoder"),
    "jobpulse": ("JobPulse", "Tells you when a cron job or website", "quietly stops working.",
                 "3.9x", "throughput with 4 workers", "FastAPI · PostgreSQL · Redis · React"),
}


def card(mode, key):
    t = gs.THEMES[mode]
    name, l1, l2, num, meaning, stack = CARDS[key]
    uid = f"{key}-{mode}"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="417" height="206" viewBox="0 0 417 206" role="img" aria-label="{escape(f'{name}: {l1} {l2} {num} {meaning}.')}">
{gs.grid_defs(uid, t["grid_minor"], t["grid_major"])}
<rect x="0.5" y="0.5" width="416" height="205" fill="{t["bg"]}"/>
<rect x="1" y="98" width="415" height="70" fill="url(#gmaj-{uid})"/>
{text(20, 37, name, 22, t["text"], 800)}
{text(397, 36, "↗", 17, t["accent"], 700, MONO, "end")}
{text(20, 62, l1, 14, t["text_sub"])}
{text(20, 82, l2, 14, t["text_sub"])}
<line x1="0.5" y1="97.5" x2="416.5" y2="97.5" stroke="{t["line_soft"]}"/>
{text(20, 143, num, 30, t["accent"], 800)}
{text(397, 141, meaning, 13, t["text"], 600, anchor="end")}
<line x1="0.5" y1="168.5" x2="416.5" y2="168.5" stroke="{t["line_soft"]}"/>
{text(20, 191, stack, 12, t["text_muted"], 600, MONO)}
<rect x="0.5" y="0.5" width="416" height="205" fill="none" stroke="{t["line"]}" stroke-width="1.1"/>
</svg>
"""


def section(mode, title, note):
    t = gs.THEMES[mode]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="846" height="40" viewBox="0 0 846 40" role="img" aria-label="{escape(title)}">
<polygon points="7,14 13,20 7,26 1,20" fill="{t["accent"]}"/>
{text(24, 26, title, 18, t["text"], 800)}
{text(846, 25, note, 12, t["text_muted"], 600, MONO, "end")}
<line x1="0" y1="39.5" x2="846" y2="39.5" stroke="{t["line_soft"]}"/>
</svg>
"""


files = {}
for m in ("light", "dark"):
    files[f"hero-{m}"] = hero(m)
    files[f"btn-3d-{m}"] = gs.build_button(m, "01", "Projects in 3D", 172, primary=True)
    files[f"btn-linkedin-{m}"] = gs.build_button(m, "02", "LinkedIn", 130)
    files[f"sec-featured-{m}"] = section(m, "Featured projects", "click a card for the code")
    files[f"sec-more-{m}"] = section(m, "More projects", "every number is in its repo")
    files[f"sec-3d-{m}"] = section(m, "How they work", "animated 3D diagrams")
    for k in CARDS:
        files[f"card-{k}-{m}"] = card(m, k)
for name, svg in files.items():
    ET.fromstring(svg)
    (OUT / f"{name}.svg").write_text(svg, encoding="utf-8", newline="\n")
print(len(files), "images written")
