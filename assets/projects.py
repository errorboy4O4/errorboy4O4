"""Project illustrations, the demo strip, the skills section and the phone hero, drawn in Profilescape's aurora palette.

Each image comes in dark and light, plus a -narrow layout for phones.
Usage: python projects.py <output dir>
"""
import os
import sys
from xml.sax.saxutils import escape

OUT = sys.argv[1] if len(sys.argv) > 1 else "."
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Inter',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'JetBrains Mono','Cascadia Code',Consolas,Menlo,monospace"

# Tokens copied from the aurora theme (chethandvg/profilescape, src/core/themes.ts).
AURORA = {
    "dark": dict(bg="#0B0D14", panel="#11141D", alt="#161A26", border="#232838", text="#E6E8F0", muted="#8B93A7",
                 faint="#5C637A", a="#8B7CFF", b="#3EC6E0", ok="#3FB950", chip="#171B28", empty="#2A3042",
                 warm="#F78C6C", paper="#E6E8F0", ink="#8B93A7", glow=.22, on="#0B0D14"),
    "light": dict(bg="#FBFBFE", panel="#FFFFFF", alt="#F4F5FA", border="#E3E6EF", text="#0F172A", muted="#525B70",
                  faint="#8A92A6", a="#5B4BFF", b="#0E9DB8", ok="#1A7F37", chip="#F1F2F8", empty="#D9DDE9",
                  warm="#C2541E", paper="#FFFFFF", ink="#B4BBCB", glow=.12, on="#FFFFFF"),
}


def t(x, y, s, size, fill, w=400, anchor="start", cls="sans", extra=""):
    return (f'<text x="{x}" y="{y}" class="{cls}" font-size="{size}" font-weight="{w}" fill="{fill}" '
            f'text-anchor="{anchor}" {extra}>{escape(s)}</text>')


def r(x, y, w, h, rx, fill, stroke="none", sw=1, extra=""):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def c(x, y, rad, fill, stroke="none", sw=1, extra=""):
    return f'<circle cx="{x}" cy="{y}" r="{rad}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" {extra}/>'


def p(d, fill="none", stroke="none", sw=2, extra=""):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'


def tick(x, y, col, s=1, sw=3):
    return p(f"M{x - 6 * s} {y}l{4.5 * s} {5 * s}l{8 * s} {-10 * s}", stroke=col, sw=sw)


# ---------------------------------------------------------------- type: one style each for headings and labels

def fit(w):
    """Hold a line to a set width, so a wider fallback font cannot push it past a phone card's edge."""
    return f' textLength="{w}" lengthAdjust="spacingAndGlyphs"' if w else ""


def heading(x, y, s, size, k, width=None):
    return t(x, y, s, size, k["text"], 800, extra=f'letter-spacing="{-.018 * size:.2f}"' + fit(width))


def label(x, y, s, size, k):
    return t(x, y, s.upper(), size, k["a"], 600, cls="mono", extra=f'letter-spacing="{.08 * size:.2f}"')


def halftone(x, y, cols, rows, step, k, op=".38"):
    """Printed-dot accent growing into the bottom right corner (x, y). Used twice: the demo strip and the skills section, on wide screens."""
    s = ""
    for i in range(cols):
        for j in range(rows):
            rad = step * .42 * (1 - ((i / cols) ** 2 + (j / rows) ** 2) ** .5)
            if rad > .6:
                s += f'<circle cx="{x - step * (i + .5):g}" cy="{y - step * (j + .5):g}" r="{rad:.1f}"/>'
    return f'<g clip-path="url(#card)" fill="{k["b"]}" opacity="{op}">{s}</g>'


def arrow(x, y, rad, k, ink=None):
    a = rad * .3
    return c(x, y, rad, k["chip"], k["border"], 1.5) + p(f"M{x - a:g} {y + a:g}L{x + a:g} {y - a:g}M{x - a * .7:g} {y - a:g}H{x + a:g}V{y + a * .7:g}", stroke=ink or k["a"], sw=rad * .12)


# ---------------------------------------------------------------- scenes, each drawn in a 600 x 260 box

def support(k):
    # Everything stays on screen. Motion only marks the current step, so any frame tells the whole story.
    css = "".join(f"@keyframes s{i}{{0%,{at}%{{opacity:0}}{at + 4}%,{at + 12}%{{opacity:1}}{at + 18}%,100%{{opacity:0}}}}.s{i}{{animation:s{i} 10s ease-in-out infinite}}"
                  for i, at in ((1, 14), (2, 26), (3, 38), (4, 52)))
    css += ("@keyframes ap{0%,14%{opacity:1}18%,66%{opacity:0}69%,100%{opacity:1}}.ap{animation:ap 10s linear infinite}"
            "@keyframes trav{0%,44%{offset-distance:0%;opacity:0}47%{opacity:1}54%,100%{offset-distance:100%;opacity:0}}"
            ".trav{offset-path:path('M330 206C372 206 364 130 404 130');animation:trav 10s ease-in-out infinite}"
            "@keyframes cur{0%,14%{transform:none}26%,52%{transform:translate(14px,24px)}64%,100%{transform:none}}.cur{animation:cur 10s ease-in-out infinite}")
    ring = lambda n, x, y, w, h, rx: r(x, y, w, h, rx, "none", k["b"], 3, f'class="s{n}" opacity="0"')
    s = r(0, 6, 330, 248, 20, k["alt"], k["border"], 1.5)
    s += f'{r(92, 26, 222, 48, 18, "url(#acc)")}{t(203, 57, "Can I get a refund?", 21, k["on"], 600, "middle")}{ring(1, 88, 22, 230, 56, 22)}'
    s += (f'{c(34, 108, 15, k["a"])}{r(25, 102, 18, 12, 4, k["on"])}{c(30.5, 108, 2, k["a"])}{c(37.5, 108, 2, k["a"])}'
          f'{p("M34 93v-7", stroke=k["a"], sw=2.5)}{c(34, 84, 3, k["b"])}'
          f'{r(58, 88, 196, 82, 18, k["panel"], k["border"], 1.5)}{tick(81, 114, k["ok"])}{t(98, 121, "Order found", 20, k["text"], 500)}'
          f'{tick(81, 145, k["ok"])}{t(98, 152, "Policy checked", 20, k["text"], 500)}{ring(2, 58, 88, 196, 82, 18)}')
    s += f'{r(58, 184, 252, 48, 18, k["panel"], k["border"], 1.5)}{t(76, 215, "Sent for approval", 20, k["text"], 500)}{c(286, 208, 6, k["warm"])}{ring(3, 58, 184, 252, 48, 18)}'
    s += p("M330 206C372 206 364 130 404 130", stroke=k["border"], sw=3, extra='stroke-dasharray="2 8"')
    s += c(0, 0, 7, k["b"], extra='class="trav"')
    s += (f'{r(404, 34, 192, 192, 20, k["alt"], k["border"], 1.5)}{ring(4, 404, 34, 192, 192, 20)}'
          f'{c(500, 82, 17, k["b"])}{p("M470 124a30 24 0 0 1 60 0Z", fill=k["b"])}'
          f'{t(500, 152, "A person decides", 19, k["muted"], 500, "middle")}'
          f'{r(430, 168, 140, 40, 20, k["a"])}{t(500, 195, "Approve", 20, k["on"], 700, "middle")}'
          f'<g class="ap">{r(430, 168, 140, 40, 20, k["ok"])}{tick(451, 188, k["on"], .9)}{t(510, 194.5, "Approved", 18.5, k["on"], 700, "middle")}</g>'
          f'<g class="cur">{p("M556 196l0 26l7 -6l5 11l6 -3l-5 -10l9 -1Z", fill=k["text"], stroke=k["panel"], sw=1.5)}</g>')
    return css, s


def teacher(k):
    css = ("@keyframes hl{0%{transform:scaleX(0)}18%,88%{transform:scaleX(1)}100%{transform:scaleX(1);opacity:0}}"
           ".hl{transform-box:fill-box;transform-origin:left;animation:hl 9s ease-in-out infinite}"
           "@keyframes bob{50%{transform:translateY(-6px)}}.bob{animation:bob 5s ease-in-out infinite}"
           "@keyframes dash{to{stroke-dashoffset:-40}}.dash{animation:dash 2.4s linear infinite}"
           "@keyframes tk{0%,30%{opacity:0}36%,100%{opacity:1}}.tk{animation:tk 9s linear infinite}")
    line = lambda x, y, w, col, o=1: r(x, y, w, 6, 3, col, extra=f'opacity="{o}"')
    s = f'<ellipse cx="142" cy="226" rx="140" ry="12" fill="{k["text"]}" opacity=".07"/>'
    s += p("M0 62Q70 36 142 62Q214 36 284 62V216Q214 192 142 218Q70 192 0 216Z", fill=k["a"])
    s += p("M10 54Q76 28 142 54V206Q76 180 10 206Z", fill=k["paper"], stroke=k["border"], sw=1.5)
    s += p("M142 54Q208 28 274 54V206Q208 180 142 206Z", fill=k["paper"], stroke=k["border"], sw=1.5)
    s += p("M142 54V206", stroke=k["ink"], sw=2, extra='opacity=".5"')
    # left page: a leaf diagram
    s += p("M74 138C40 128 40 84 78 68C108 84 112 124 74 138Z", fill=k["ok"], extra='opacity=".85"')
    s += p("M76 80V150M76 104l-14 -10M76 116l16 -12", stroke=k["paper"], sw=3)
    s += line(34, 164, 84, k["ink"], .8)
    # right page: text, with the lines the materials cite
    for y, w, hl in ((66, 92, None), (84, 104, k["a"]), (102, 86, None), (120, 104, k["b"]), (138, 96, None), (156, 70, k["warm"])):
        s += line(158, y, w, k["ink"], .55)
        if hl:
            s += r(155, y - 5, w + 6, 16, 5, hl, extra='opacity=".45" class="hl"')
    # cited lines lead to the three documents
    for y, x2, y2, col in ((87, 322, 76, k["a"]), (123, 322, 130, k["b"]), (159, 322, 190, k["warm"])):
        s += p(f"M266 {y}C296 {y} 292 {y2} {x2} {y2}", stroke=col, sw=3, extra='stroke-dasharray="6 8" class="dash"')
    docs = (("Lesson plan", k["a"], 34), ("Teacher guide", k["b"], 102), ("Assessment", k["warm"], 170))
    for i, (nm, col, y) in enumerate(docs):
        s += (f'<g class="bob" style="animation-delay:-{i * 1.4}s">{r(328, y, 264, 58, 14, k["alt"], k["border"], 1.5)}'
              f'{r(342, y + 11, 28, 36, 5, col)}{p(f"M349 {y + 22}h14M349 {y + 29}h14M349 {y + 36}h9", stroke=k["on"], sw=2.4)}'
              f'{t(384, y + 37, nm, 22, k["text"], 600)}<g class="tk" style="animation-delay:{i * .5}s">{c(566, y + 29, 13, k["ok"])}{tick(565, y + 29, k["on"], .9)}</g></g>')
    return css, s


def innovator(k):
    css = ("@keyframes scan{0%{transform:translateX(0);opacity:0}6%{opacity:1}52%{opacity:1}58%,100%{transform:translateX(392px);opacity:0}}"
           ".scan{animation:scan 9s linear infinite}")
    # Labels and brief always stay on screen. The scan outlines each catch as it passes, then the brief.
    css += "".join(f"@keyframes {n}{{0%,{at}%{{opacity:0}}{at + 4}%,{at + 16}%{{opacity:1}}{at + 24}%,100%{{opacity:0}}}}.{n}{{animation:{n} 9s ease-in-out infinite}}"
                   for n, at in (("cg0", 12), ("cg1", 36), ("br", 58)))
    s = ""
    for i, nm in enumerate(("Stale data", "Wrong company", "Figures clash", "Hidden prompt")):
        x, y = (i % 2) * 202, 10 + (i // 2) * 124
        s += p(f"M{x + 14} {y}H{x + 160}L{x + 190} {y + 30}V{y + 98}a14 14 0 0 1 -14 14H{x + 14}a14 14 0 0 1 -14 -14V{y + 14}a14 14 0 0 1 14 -14Z",
               fill=k["alt"], stroke=k["border"], sw=1.5)
        s += p(f"M{x + 160} {y}V{y + 30}H{x + 190}", stroke=k["border"], sw=1.5)
        for j, w in enumerate((104, 134, 80)):
            s += r(x + 18, y + 20 + j * 16, w, 6, 3, k["empty"])
        s += (f'{r(x + 10, y + 64, 170, 38, 12, k["warm"], extra='opacity=".16"')}'
              f'{p(f"M{x + 27} {y + 73}l10 18h-20Z", fill=k["warm"], stroke=k["warm"], sw=3)}{p(f"M{x + 27} {y + 79}v5", stroke=k["on"], sw=2.4)}{c(x + 27, y + 88.4, 1.4, k["on"])}'
              f'{t(x + 43, y + 89.5, nm, 17, k["text"], 600)}'
              f'{r(x + 10, y + 64, 170, 38, 12, "none", k["warm"], 3, f'class="cg{i % 2}" opacity="0"')}')
    s += (f'<g class="scan">{r(-3, 0, 6, 256, 3, "url(#accv)")}{r(-46, 0, 46, 256, 0, "url(#beam)")}</g>')
    s += p("M404 132h26M421 122l11 10l-11 10", stroke=k["b"], sw=3.5)
    s += f'{r(444, 14, 152, 232, 16, k["alt"], "url(#acc)", 2.5)}{t(464, 50, "Brief", 24, k["text"], 700)}'
    for j, (w, q) in enumerate(((78, 1), (66, 2), (82, 3), (58, 4))):
        yy = 76 + j * 32
        s += r(464, yy, w, 8, 4, k["faint"], extra='opacity=".7"') + r(556, yy - 7, 24, 22, 7, k["a"]) + t(568, yy + 9.5, str(q), 15, k["on"], 700, "middle")
    s += c(478, 220, 12, k["ok"]) + tick(477, 220, k["on"], .85) + t(498, 227, "Cited", 20, k["text"], 600)
    s += r(444, 14, 152, 232, 16, "none", k["b"], 5, 'class="br" opacity="0"')
    return css, s


def person(x, y, shirt, skin, hair, k, hat=False, look=1, apron=None):
    """A seated or standing figure from the waist up; (x, y) is the chin."""
    s = p(f"M{x - 27} {y + 52}C{x - 28} {y + 14} {x - 14} {y + 5} {x} {y + 5}S{x + 28} {y + 14} {x + 27} {y + 52}Z", fill=shirt)
    if apron:
        s += p(f"M{x - 13} {y + 52}V{y + 18}H{x + 13}V{y + 52}Z", fill=apron)
    s += r(x - 6, y - 8, 12, 17, 5, skin) + c(x, y - 18, 20, skin)
    if hat:
        s += p(f"M{x - 19} {y - 28}V{y - 42}C{x - 36} {y - 46} {x - 28} {y - 68} {x - 12} {y - 62}C{x - 6} {y - 74} {x + 8} {y - 74} {x + 12} {y - 62}C{x + 28} {y - 68} {x + 36} {y - 46} {x + 19} {y - 42}V{y - 28}Z", fill="#FFFFFF", stroke=k["border"], sw=1.5)
    else:
        s += p(f"M{x - 21} {y - 17}C{x - 24} {y - 46} {x + 24} {y - 46} {x + 21} {y - 17}C{x + 15} {y - 29} {x - 4 * look} {y - 31} {x - 21} {y - 17}Z", fill=hair)
    s += c(x - 6 + 3 * look, y - 17, 2.3, "#2B2233") + c(x + 7 + 3 * look, y - 17, 2.3, "#2B2233")
    s += p(f"M{x - 4 + 3 * look} {y - 9}q5 5 10 0", stroke="#2B2233", sw=2.2)
    s += c(x - 11 + 3 * look, y - 11, 3.2, k["warm"], extra='opacity=".45"') + c(x + 12 + 3 * look, y - 11, 3.2, k["warm"], extra='opacity=".45"')
    return s


def dineflow(k):
    css = ("@keyframes st{0%{transform:translateY(5px);opacity:0}40%{opacity:.8}100%{transform:translateY(-11px);opacity:0}}.st{animation:st 3.2s ease-out infinite}"
           "@keyframes wk{0%,8%{transform:translateX(8px)}46%,58%{transform:translateX(44px)}96%,100%{transform:translateX(8px)}}.wk{animation:wk 9s ease-in-out infinite}"
           "@keyframes hop{50%{transform:translateY(-3px)}}.hop{animation:hop .75s ease-in-out infinite}"
           "@keyframes sw{0%,100%{transform:rotate(-2.5deg)}50%{transform:rotate(2.5deg)}}.sw{transform-origin:var(--o) 40px;animation:sw 5s ease-in-out infinite}"
           "@keyframes ord{0%,6%{opacity:0;transform:scale(.6)}12%,60%{opacity:1;transform:none}66%,100%{opacity:0;transform:none}}.ord{transform-box:fill-box;transform-origin:left bottom;animation:ord 9s ease-out infinite}"
           "@keyframes nod{50%{transform:translateY(2.5px)}}.nod{animation:nod 2.6s ease-in-out infinite}")
    wood, cream = ("#5A3A36", "#FFE9DC") if k["on"] == "#0B0D14" else ("#8A4B36", "#FFF9F4")
    wall = "#1D1A2B" if k["on"] == "#0B0D14" else "#FBE3D3"
    s = f'<clipPath id="room"><rect x="0" y="0" width="600" height="260" rx="20"/></clipPath><g clip-path="url(#room)">'
    s += r(0, 0, 600, 260, 0, wall) + r(0, 204, 600, 56, 0, wood, extra='opacity=".55"') + p("M0 204H600", stroke=wood, sw=3)
    # kitchen window with the chef
    s += r(214, 50, 172, 94, 12, k["alt"], wood, 5)
    s += f'<clipPath id="win"><rect x="217" y="36" width="166" height="106"/></clipPath><g clip-path="url(#win)"><g class="nod">{person(262, 128, "#FFFFFF", "#C98B62", "", k, hat=True, look=0)}</g></g>'
    s += r(206, 140, 188, 12, 5, wood)
    for x in (310, 326, 342):
        s += r(x - 6, 122, 12, 18, 2, cream)
    s += ""
    # awning
    for i in range(12):
        s += p(f"M{i * 50} 0H{i * 50 + 50}V28a25 17 0 0 1 -50 0Z", fill=k["warm"] if i % 2 == 0 else cream)
    # lamps
    for x in (112, 488):
        s += (f'<g class="sw" style="--o:{x}px">{p(f"M{x} 40V66", stroke=k["muted"], sw=2.5)}'
              f'{p(f"M{x - 70} 180L{x - 18} 84H{x + 18}L{x + 70} 180Z", fill="url(#lamp)")}'
              f'{p(f"M{x - 22} 84a22 20 0 0 1 44 0Z", fill=k["a"])}{c(x, 86, 6, "#FFD9A0")}</g>')
    # guests and tables
    s += person(80, 158, k["a"], "#E0A57E", "#3A2430", k, look=1) + person(528, 158, k["b"], "#A96B48", "#241A24", k, look=-1)
    s += (f'<g class="ord">{p("M112 88h74a12 12 0 0 1 12 12v22a12 12 0 0 1 -12 12h-58l-14 12v-12a12 12 0 0 1 -12 -12v-22a12 12 0 0 1 10 -12Z", fill=k["panel"], stroke=k["border"], sw=1.5)}'
          f'{t(150, 118, "Biryani?", 19, k["text"], 700, "middle")}</g>')
    for x in (120, 488):
        s += r(x - 5, 204, 10, 40, 3, wood) + f'<ellipse cx="{x}" cy="246" rx="34" ry="6" fill="{wood}"/>'
        s += p(f"M{x - 78} 198H{x + 78}L{x + 70} 224q-9 8 -17.5 0t-17.5 0t-17.5 0t-17.5 0t-17.5 0t-17.5 0t-17.5 0t-17.5 0Z", fill=cream)
        s += f'<ellipse cx="{x}" cy="198" rx="78" ry="11" fill="{cream}" stroke="{k["warm"]}" stroke-width="2"/>'
    # biryani bowl, and a slice of cake
    s += p("M100 184h56a28 18 0 0 1 -56 0Z", fill=k["a"]) + p("M103 184a25 15 0 0 1 50 0Z", fill="#F2B950") + c(120, 177, 3, k["ok"]) + c(134, 174, 3, k["warm"]) + c(128, 180, 2.5, k["ok"])
    s += f'<ellipse cx="464" cy="197" rx="28" ry="6" fill="#FFFFFF" stroke="{k["border"]}"/>' + p("M446 194V176L482 168V194Z", fill="#F2B950") + p("M446 176L482 168V174L446 182Z", fill=k["warm"]) + c(472, 165, 4.5, k["warm"])
    for i, x in enumerate((116, 128, 140)):
        s += p(f"M{x} 164q5 -6 0 -12t0 -12", stroke=k["text"], sw=2.6, extra=f'class="st" opacity=".6" style="animation-delay:-{i * 1.1}s"')
    # waiter carrying a cloche
    s += (f'<g class="wk"><g class="hop">{r(284, 212, 11, 34, 5, "#2B2D42")}{r(304, 212, 11, 34, 5, "#2B2D42")}'
          f'{person(300, 172, "#2B2D42", "#D79A70", "#4A2A22", k, look=1, apron=cream)}{p("M300 182l-8 -5v10Zl8 -5v10Z", fill=k["warm"])}'
          f'{p("M322 190Q346 194 350 176", stroke="#2B2D42", sw=11)}{c(350, 173, 6.5, "#D79A70")}'
          f'<ellipse cx="354" cy="166" rx="31" ry="5" fill="{k["muted"]}"/>{p("M330 163a24 21 0 0 1 48 0Z", fill=k["b"])}{c(354, 140, 3.5, k["b"])}{p("M338 156a17 15 0 0 1 9 -9", stroke="#FFFFFF", sw=2.5)}</g></g>')
    return css, s + "</g>"


CARDS = {
    "support": ("Multi-Agent Customer Support", ["Agents look up orders, check policy", "and write refund requests.", "A person approves every payout."],
                ["Over 91% pass rate", "50 test chats × 3 runs"], support),
    "teacher": ("Teacher AI Platform", ["Turns a textbook chapter into a", "lesson plan, teacher guide and", "assessment, checked against the source."],
                ["187 tests", "10-stage pipeline"], teacher),
    "innovator": ("AI Innovator", ["Writes a cited company brief from", "messy documents. Every fact needs a", "quote found in the source."],
                  ["546 tests", "7-stage pipeline"], innovator),
    "dineflow": ("DineFlow", ["Restaurant ordering for guests, chefs,", "waiters and managers. Describe a craving", "and AI builds a dish from what's in stock."],
                 ["216 tests", "Team of four"], dineflow),
}


def wrap(W, H, title, desc, css, body, k, rx, view=None):
    vx, vy, vw, vh = view or (0, 0, W, H)
    defs = (f'<clipPath id="card"><rect width="{W}" height="{H}" rx="{rx}"/></clipPath>'
            f'<linearGradient id="acc"><stop stop-color="{k["a"]}"/><stop offset="1" stop-color="{k["b"]}"/></linearGradient>'
            f'<linearGradient id="accv" x2="0" y2="1"><stop stop-color="{k["a"]}"/><stop offset="1" stop-color="{k["b"]}"/></linearGradient>'
            f'<linearGradient id="beam"><stop stop-color="{k["b"]}" stop-opacity="0"/><stop offset="1" stop-color="{k["b"]}" stop-opacity=".28"/></linearGradient>'
            f'<linearGradient id="lamp" x2="0" y2="1"><stop stop-color="#FFD9A0" stop-opacity=".45"/><stop offset="1" stop-color="#FFD9A0" stop-opacity="0"/></linearGradient>'
            f'<radialGradient id="g1" cx="0" cy="0" r=".7"><stop stop-color="{k["a"]}" stop-opacity="{k["glow"]}"/><stop offset="1" stop-color="{k["a"]}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="g2" cx="1" cy="1" r=".6"><stop stop-color="{k["b"]}" stop-opacity="{k["glow"]}"/><stop offset="1" stop-color="{k["b"]}" stop-opacity="0"/></radialGradient>')
    base = (f'.sans{{font-family:{SANS}}}.mono{{font-family:{MONO}}}{css}'
            "@media (prefers-reduced-motion:reduce){*{animation:none!important}}")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{vw}" height="{vh}" viewBox="{vx} {vy} {vw} {vh}" role="img" aria-labelledby="t d">'
            f'<title id="t">{escape(title)}</title><desc id="d">{escape(desc)}</desc><style>{base}</style><defs>{defs}</defs>'
            f'<g clip-path="url(#card)"><rect width="{W}" height="{H}" fill="{k["panel"]}"/><rect width="{W}" height="{H}" fill="url(#g1)"/><rect width="{W}" height="{H}" fill="url(#g2)"/></g>'
            f'<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="{rx - .75}" fill="none" stroke="{k["border"]}" stroke-width="1.5"/>{body}</svg>\n')


def chips(x, y, labels, k, size, h, em=.53, pad=1.7):
    s = ""
    for lab in labels:
        w = round(len(lab) * size * em + size * pad)
        s += r(x, y, w, h, h / 2, k["chip"], k["border"], 1.5) + t(x + w / 2, y + h / 2 + size * .35, lab, size, k["text"], 600, "middle")
        x += w + size * .6
    return s


def card(key, mode, narrow):
    k = AURORA[mode]
    title, lines, facts, scene = CARDS[key]
    css, art = scene(k)
    desc = " ".join(lines) + " " + ", ".join(facts) + "."
    if narrow:
        W, H = 400, 372
        body = f'<g transform="translate(18 18) scale(.6067)">{art}</g>'
        body += heading(22, 214, title, 23.5, k, 350 if key == "support" else None)
        for i, s in enumerate(lines):
            body += t(22, 244 + i * 24, s, 17.5, k["muted"])
        body += chips(22, 318, facts, k, 15, 34, .5, 1.3)
        return wrap(W, H, title, desc, css, body, k, 18)
    W, H = 1200, 320
    body = heading(56, 92, title, 31, k)
    for i, s in enumerate(lines):
        body += t(56, 134 + i * 31, s, 22, k["muted"])
    body += chips(56, 226, facts, k, 19, 42)
    body += f'<g transform="translate(572 35) scale(.962)">{art}</g>'
    return wrap(W, H, title, desc, css, body, k, 20)


DEMOS = {
    "support": ("Multi-Agent Customer Support", "Pick a demo customer and start a chat.", "Takes a minute or two to wake."),
    "teacher": ("Teacher AI Platform", "See two real runs, checked against the source.", ""),
}


# The strip has its own look, so it reads as something to open and not as another project card.
DEMO = dict(panel="url(#demo)", border="rgba(255,255,255,.18)", text="#FFFFFF", muted="#E9EAFF", a="#FFFFFF", b="#FFFFFF", ok="#86F7A8", chip="#FFFFFF", glow=0)
DEMO_FILL = ('<linearGradient id="demo" x2="1" y2=".12"><stop stop-color="#4A35E8"/><stop offset=".5" stop-color="#3A4BD0"/>'
             '<stop offset="1" stop-color="#0B6F88"/></linearGradient>')


# The strip is drawn 1200 wide and cut into two images at x=600, because GitHub gives each image one link.
def demo(key, mode, narrow):
    k = {**AURORA[mode], **DEMO}
    title, line, note = DEMOS[key]
    last = key == "teacher"
    desc = f"Live demo. {line} {note}".strip()
    if narrow:
        H, gap = (154 if note else 128), (0 if last else 9)
        b = c(28, 35, 5, k["ok"]) + label(42, 40, "Live demo", 15, k) + arrow(364, 34, 13, k, "#4A3AE0")
        b += heading(22, 77, title, 23.5, k, None if last else 350) + t(22, 103, line, 17.5, k["muted"], extra=fit(354 if last else None))
        b += t(22, 129, note, 16.5, k["muted"]) if note else ""
        return wrap(400, H, title, desc, "", DEMO_FILL + b, k, 18, view=(0, 0, 400, H + gap))
    H, x = 220, 656 if last else 56
    b = halftone(1200, H, 12, 5, 13, k, ".3") if last else p(f"M600 40V{H - 40}", stroke="#FFFFFF", sw=1.5, extra='opacity=".28"')
    b += c(x + 7, 56, 6.5, k["ok"]) + label(x + 24, 62, "Live demo", 18, k) + arrow(x + 470, 56, 18, k, "#4A3AE0")
    b += heading(x, 110, title, 31, k) + t(x, 146, line, 22, k["muted"])
    b += t(x, 177, note, 19, k["muted"]) if note else ""
    return wrap(1200, H, title, desc, "", DEMO_FILL + b, k, 20, view=(600 if last else 0, 0, 600, H))


def hero_narrow(mode):
    """Profilescape's hero is 1200 px wide, so its text is unreadable on a phone. Same content, phone layout."""
    k = AURORA[mode]
    W, H = 400, 300
    css = ("@keyframes d1{to{transform:translate(50px,20px)}}.o1{animation:d1 16s ease-in-out infinite alternate}"
           "@keyframes pu{50%{opacity:.35}}.pu{animation:pu 2.4s ease-in-out infinite}")
    body = c(32, 40, 5, k["ok"], extra='class="pu"') + t(45, 46, "Open to remote roles", 15, k["muted"], cls="mono")
    body += t(22, 98, "Kaushik Gaur", 50, "url(#acc)", 800, extra='letter-spacing="-1.6"')
    body += t(22, 130, "AI Engineer", 22, k["text"], 600)
    body += t(22, 160, "I build AI systems,", 18, k["muted"]) + t(22, 183, "then test whether they work.", 18, k["muted"])
    body += chips(22, 206, ["Python", "LLM Agents & Evaluation"], k, 15, 34, .5, 1.8) + chips(22, 248, ["RAG", "SQL"], k, 15, 34, .5, 1.8)
    return wrap(W, H, "Kaushik Gaur, AI Engineer", "I build AI systems, then test whether they work.", css, body, k, 18)


# Skills: category, then (skill, detail lines). Sources are listed in assets/README.md.
SKILLS = [
    ("AI / GenAI", [("Agent design", "LangGraph, multi-agent systems,|router and specialist patterns"),
                    ("LLM evaluation", "Test sets, pass rates|and failure analysis"),
                    ("Guardrails", "Human approval, hallucination|and grounding checks"),
                    ("RAG", "ChromaDB, embeddings|and vector search"),
                    ("LLM APIs", "Claude, Gemini"),
                    ("Prompt engineering", "Structured outputs")]),
    ("ML / Data", [("Python", "Pandas, NumPy,|scikit-learn"), ("SQL", "PostgreSQL,|SQLite"),
                   ("Data analysis", "Statistics"), ("Dashboards", "Plotly, Streamlit,|Power BI, Excel")]),
    ("Engineering", [("Backend", "Flask, FastAPI,|SQLAlchemy, REST APIs"), ("Testing", "pytest, suites of|up to 1,106 tests"),
                     ("Git and CI", "GitHub,|GitHub Actions"), ("Deployment", "Vercel, Render")]),
    ("Working|familiarity", [("LangChain", "Chat models,|tool calling"), ("Hugging Face", "Sentence Transformers|embeddings")]),
]


def skills(mode, narrow):
    """Type and spacing only: the AI group is set larger, hairlines separate the groups, nothing moves."""
    k = AURORA[mode]
    b = ""
    W, m = (400, 22) if narrow else (1200, 56)
    y = 44 if narrow else 68
    for gi, (group, items) in enumerate(SKILLS):
        lead = gi == 0
        if narrow:
            cols, x0, cw = (1, m, W - 2 * m) if lead else (2, m, 184)
            ts, ds, lh = (20, 16, 22) if lead else (17.5, 16, 21)
            b += label(m, y, group.replace("|", " "), 15, k)
            y += 34
        else:
            cols, x0 = (3, m + 188) if lead else (4, m + 188)
            cw = (W - m - x0 + 20) / cols
            ts, ds, lh = (26, 19, 26) if lead else (21, 19, 25)
            for n, line in enumerate(group.split("|")):
                b += label(m, y + n * (lh - 1), line, 18, k)
        for i in range(0, len(items), cols):
            depth = 0
            for j, (name, detail) in enumerate(items[i:i + cols]):
                x = round(x0 + j * cw, 1)
                lines = [detail.replace("|", " ")] if narrow and lead and len(detail) < 46 else detail.split("|")
                b += t(x, y, name, ts, k["text"], 700, extra=f'letter-spacing="{-.012 * ts:.2f}"')
                for n, line in enumerate(lines):
                    b += t(x, y + lh + 2 + n * lh, line, ds, k["muted"])
                depth = max(depth, len(lines))
            last = y + 2 + depth * lh
            y += depth * lh + ((38 if lead else 34) if narrow else (56 if lead else 50))
        if gi == len(SKILLS) - 1:
            break
        y += ((-12 if lead else -8) if narrow else (-20 if lead else -14))
        b += p(f"M{m} {y}H{W - m}", stroke=k["border"], sw=1.5)
        y += 32 if narrow else 48
    H = round(last + (26 if narrow else 40))
    desc = ". ".join(f"{g.replace('|', ' ')}: " + "; ".join(f"{n} ({d.replace('|', ' ')})" for n, d in it) for g, it in SKILLS) + "."
    if not narrow:
        b = halftone(W, H, 26, 8, 13, k) + b  # fills the empty corner; phones have none
    return wrap(W, H, "Skills", desc, "", b, k, 18 if narrow else 20)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for mode in AURORA:
        for key in CARDS:
            for nr in (False, True):
                with open(f"{OUT}/{key}-{mode}{'-narrow' if nr else ''}.svg", "w", encoding="utf8", newline="\n") as f:
                    f.write(card(key, mode, nr))
        for key in DEMOS:
            for nr in (False, True):
                with open(f"{OUT}/demo-{key}-{mode}{'-narrow' if nr else ''}.svg", "w", encoding="utf8", newline="\n") as f:
                    f.write(demo(key, mode, nr))
        for nr in (False, True):
            with open(f"{OUT}/skills-{mode}{'-narrow' if nr else ''}.svg", "w", encoding="utf8", newline="\n") as f:
                f.write(skills(mode, nr))
        with open(f"{OUT}/hero-{mode}-narrow.svg", "w", encoding="utf8", newline="\n") as f:
            f.write(hero_narrow(mode))
