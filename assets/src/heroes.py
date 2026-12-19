"""Three hero directions, each in light/dark and wide/narrow.

A  runs     every graded conversation from the support-agent evaluation, as a dot
B  weight   the name alone, with a wave of font weight moving through it
C  layers   the support system drawn as stacked planes a message drops through
"""
import json, math, os, sys
from lib import *

OUT = sys.argv[1]; EVAL = sys.argv[2]
os.makedirs(OUT, exist_ok=True)
NAME = "Kaushik Gaur"
LINE = "I build AI systems, then test whether they work."
ROLES = ["AI engineering", "GenAI", "data"]
RUNS = [("single", ["20261210-132344-single", "20261211-100103-single", "20261212-131115-single"]),
        ("router", ["20261211-081545-router", "20261212-125025-router", "20261213-095627-router"])]
CLEARED = {("20261211-081545-router", "re-08")}  # reviewed and cleared to a pass in evals/suite/reviews.yaml


def grid():
    out = {}
    order = None
    for arch, runs in RUNS:
        rows = []
        for r in runs:
            t = {x["test_id"]: x["status"] for x in json.load(open(f"{EVAL}/{r}.json", encoding="utf8"))["tests"]}
            order = order or list(t)
            rows.append(["pass" if (r, i) in CLEARED else t[i] for i in order])
        out[arch] = rows
    flat = [s for rows in out.values() for row in rows for s in row]
    assert (flat.count("pass"), flat.count("fail"), flat.count("error")) == (275, 24, 1)
    return out


def roles(x, y, size, c, wght=600, wdth=100, anchor="start"):
    """'Looking for ___ roles, remote' with the middle word changing."""
    css = ("@keyframes role{0%{opacity:0;transform:translateY(.5em)}4%,30%{opacity:1;transform:none}"
           "34%,100%{opacity:0;transform:translateY(-.5em)}}"
           f".r{{font-size:{size}px;opacity:0;animation:role 9s cubic-bezier(.2,.7,.2,1) infinite}}"
           "@media (prefers-reduced-motion:reduce){.r0{opacity:1}}")
    pre = "Looking for remote roles in "
    w = width(pre + " ", size, 400, 100)
    b = text(pre, x, y, size, c["mute"])
    for i, r in enumerate(ROLES):
        b += f'<g class="r r{i}" style="animation-delay:{i * 3}s">' + text(r, x + w, y, size, c["a"], wght, wdth) + "</g>"
    return css, b


def name_settle(x, y, size, fill, dur=2.4, lo=220, hi=780, wdth=125):
    """Letters gain weight from left to right, once, then stay. The d attribute is the final state."""
    steps = 10; shp = len(NAME); frames = []
    for k in range(steps + 1):
        t = k / steps; ws = []
        for i in range(shp):
            p = min(1, max(0, t * 1.9 - i / shp * 0.9)); p = p * p * (3 - 2 * p)
            ws.append(lo + (hi - lo) * p)
        frames.append(ws)
    return morph(x, y, size, fill, frames, wdth, f'dur="{dur}s" fill="freeze"', final=frames[-1])


def morph(x, y, size, fill, frames, wdth, timing, final, fit=None):
    per = [[] for _ in NAME]; last = []
    for ws in frames + [final]:
        advs = [shape(ch, w, wdth)[0] for ch, w in zip(NAME, ws)]
        tot = sum(a[1] for a in advs) * size / UPM
        sx = (fit / tot) if fit else 1
        cx = x
        for i, ((gid, adv, _), w) in enumerate(zip(advs, ws)):
            d = glyph(gid, w, wdth, size, cx, y)
            (per[i] if len(per[i]) < len(frames) else last).append(d)
            cx += adv * size / UPM * sx
    b = ""
    for i, ch in enumerate(NAME):
        if ch == " ":
            continue
        b += (f'<path fill="{fill}" d="{last[i]}"><animate attributeName="d" {timing} '
              f'values="{";".join(per[i])}"/></path>')
    return b


def hero_a(theme, narrow):
    c = THEMES[theme]; g = grid()
    W = 400 if narrow else 840
    css, body = "", ""
    if narrow:
        ns, ny, ls, ly, rs, ry, gy = 53.5, 46, 23, 92, 17, 158, 224
    else:
        ns, ny, ls, ly, rs, ry, gy = 112, 88, 27, 144, 18, 182, 262
    body += name_settle(-7 if not narrow else -3, ny, ns, c["ink"])
    if narrow:
        body += text("I build AI systems,", 0, ly, ls, c["ink"], 500) + text("then test whether they work.", 0, ly + 29, ls, c["ink"], 500)
    else:
        body += text(LINE, 0, ly, ls, c["ink"], 500)
    rc, rb = roles(0, ry, rs, c); css += rc; body += rb
    pitch = W / 50; r = pitch * (0.33 if narrow else 0.32); rowp = 15 if narrow else 19
    css += ("@keyframes on{0%{opacity:.14}100%{opacity:1}}"
            ".c{animation:on .5s ease-out both}"
            "@keyframes pop{0%{transform:scale(0)}60%{transform:scale(1.5)}100%{transform:scale(1)}}"
            ".f{transform-box:fill-box;transform-origin:center;animation:pop .6s ease-out both}")
    defs = (f'<linearGradient id="g" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W}" y2="0" spreadMethod="repeat">'
            f'<stop offset="0" stop-color="{c["a"]}"/><stop offset=".42" stop-color="{c["a"]}"/><stop offset=".5" stop-color="{c["b"]}"/>'
            f'<stop offset=".58" stop-color="{c["a"]}"/><stop offset="1" stop-color="{c["a"]}"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{W} 0" begin="3s" dur="11s" repeatCount="indefinite"/></linearGradient>')
    y = gy
    cols = [["", []] for _ in range(50)]
    for arch, label, score in (("single", "One agent with every tool", "92.6%"), ("router", "Router with two specialists", "91.3%")):
        fs = 16 if narrow else 15
        body += text(label, 0, y - (14 if narrow else 18), fs, c["mute"], 450)
        body += text(score, W, y - (14 if narrow else 18), fs, c["ink"], 650, anchor="end")
        for ri, row in enumerate(g[arch]):
            cy = y + ri * rowp
            for i, s in enumerate(row):
                cx = pitch * (i + .5)
                if s == "pass":
                    cols[i][0] += f'M{n(cx - r)} {n(cy)}a{n(r)} {n(r)} 0 1 0 {n(2 * r)} 0a{n(r)} {n(r)} 0 1 0 -{n(2 * r)} 0Z'
                else:
                    cols[i][1].append((cx, cy, s))
        y += rowp * 2 + (48 if narrow else 62)
    for i, (d, bad) in enumerate(cols):
        dl = .25 + i * .042
        body += f'<path class="c" style="animation-delay:{dl:.2f}s" fill="url(#g)" d="{d}"/>'
        for cx, cy, s in bad:
            sw = 1.5 if narrow else 2.3
            if s == "fail":
                body += f'<circle class="f" style="animation-delay:{dl + .15:.2f}s" cx="{n(cx)}" cy="{n(cy)}" r="{n(r * 1.04)}" fill="none" stroke="{c["fail"]}" stroke-width="{sw}"/>'
            else:
                body += f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r * .35)}" fill="{c["mute"]}"/>'
    cy = y - (19 if narrow else 23)
    if narrow:
        a = ["300 test conversations with my support agents.", "Rings failed, the speck is a provider error.", "No measurable difference."]
        for k, s in enumerate(a):
            body += text(s, 0, cy + 4 + k * 21, 15.5, c["mute"])
        H = cy + 54
    else:
        body += text("300 test conversations with my support agents. Rings failed, the speck is a provider error. No measurable difference.", 0, cy, 15, c["mute"])
        H = cy + 12
    alt = ("Kaushik Gaur. I build AI systems, then test whether they work. Looking for remote roles in AI engineering, GenAI and data. "
           "Dot chart of 300 test conversations: one agent passed 92.6 percent, a router with two specialists 91.3 percent, no measurable difference.")
    return svg(W, round(H), alt, body, css, defs)


def hero_b(theme, narrow):
    c = THEMES[theme]
    W, H = (400, 190) if narrow else (840, 300)
    size = 60 if narrow else 128
    K = 16; L = len(NAME); frames = []
    for k in range(K + 1):
        frames.append([540 + 340 * math.cos(2 * math.pi * (k / K - i / L)) for i in range(L)])
    ks = ' calcMode="linear" dur="7s" repeatCount="indefinite"'
    y = 70 if narrow else 130
    defs = (f'<linearGradient id="n" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="{W * 1.6:.0f}" y2="0" spreadMethod="reflect">'
            f'<stop offset="0" stop-color="{c["ink"]}"/><stop offset=".5" stop-color="{c["a"]}"/><stop offset="1" stop-color="{c["b"]}"/>'
            f'<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="{W * 3.2:.0f} 0" dur="21s" repeatCount="indefinite"/></linearGradient>')
    body = morph(0, y, size * .94, "url(#n)", frames, 100, ks, frames[0], fit=W)
    body += text(LINE, 0, y + (42 if narrow else 66), 16.5 if narrow else 27, c["ink"], 450)
    css, rb = roles(0, y + (72 if narrow else 106), 13.5 if narrow else 18, c)
    return svg(W, H, "Kaushik Gaur. I build AI systems, then test whether they work. Looking for remote roles in AI engineering, GenAI and data.", body + rb, css, defs)


def hero_c(theme, narrow):
    c = THEMES[theme]
    W, H = (400, 520) if narrow else (840, 400)
    layers = ["Customer message", "Router", "Specialist agent", "Policy check, in code", "A person approves"]
    ox, oy = (135, 190) if narrow else (566, 64)
    a, b, gap = (118, 46, 62) if narrow else (122, 48, 66)
    css = "@keyframes fl{0%,100%{transform:translateY(0)}50%{transform:translateY(-5px)}}.p{animation:fl 6s ease-in-out infinite}"
    body = text(NAME, -1, 46 if narrow else 120, 53.5 if narrow else 54, c["ink"], 760, 125)
    if narrow:
        body += text(LINE, 0, 82, 16.5, c["ink"], 500); rc, rb = roles(0, 110, 13.5, c)
    else:
        body += text("I build AI systems,", 0, 172, 25, c["ink"], 500) + text("then test whether they work.", 0, 204, 25, c["ink"], 500)
        rc, rb = roles(0, 246, 17, c)
    css += rc; body += rb
    defs = (f'<linearGradient id="p" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["b"]}"/><stop offset="1" stop-color="{c["a"]}"/></linearGradient>')
    for i in range(len(layers) - 1, -1, -1):
        y = oy + i * gap; op = .92 if i in (3, 4) else .78
        top = f"M{ox} {y - b}L{ox + a} {y}L{ox} {y + b}L{ox - a} {y}Z"
        side = f"M{ox - a} {y}L{ox} {y + b}L{ox + a} {y}v9L{ox} {y + b + 9}L{ox - a} {y + 9}Z"
        body += (f'<g class="p" style="animation-delay:{-i * .7:.1f}s"><path d="{side}" fill="{c["a"]}"/>'
                 f'<path d="{top}" fill="{c["panel2"] if i != 4 else "url(#p)"}" fill-opacity="{op}" stroke="{c["b"]}" stroke-width="1.2"/></g>')
    ys = [oy + i * gap for i in range(5)]
    vals = ";".join(f"{v}" for y in ys for v in (y - 6, y - 6)); kt = ";".join(f"{v:.3f}" for i in range(5) for v in (i / 5, i / 5 + .12))
    body += (f'<circle cx="{ox}" cy="{ys[0] - 6}" r="8" fill="{c["fail"]}"><animate attributeName="cy" dur="7s" repeatCount="indefinite" '
             f'calcMode="linear" values="{vals};{ys[-1] - 6}" keyTimes="{kt};1"/></circle>')
    for i, s in enumerate(layers):
        body += text(s, ox + a + 14 if not narrow else ox + a + 12, ys[i] + 5, 13 if not narrow else 11.5, c["mute"], 500)
    return svg(W, H, "Kaushik Gaur. I build AI systems, then test whether they work. Diagram: a customer message passes a router, an agent and a policy check before a person approves.", body, css, defs)


if __name__ == "__main__":
    for key, fn in (("runs", hero_a), ("weight", hero_b), ("layers", hero_c)):
        for th in THEMES:
            for nr in (False, True):
                p = f"{OUT}/{key}-{th}{'-narrow' if nr else ''}.svg"
                open(p, "w", encoding="utf8", newline="\n").write(fn(th, nr))
                print(os.path.basename(p), os.path.getsize(p) // 1024, "KB")
