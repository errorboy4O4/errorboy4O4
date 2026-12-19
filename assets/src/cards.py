"""Project cards. Every figure is taken from the project's own README or test run."""
import os, sys
from lib import *
OUT = sys.argv[1]
EASE = "cubic-bezier(.3,.7,.2,1)"


def frame(c, W, H, title, lines, narrow):
    defs = (f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["panel"]}"/>'
            f'<stop offset="1" stop-color="{c["panel2"]}"/></linearGradient>')
    b = f'<rect width="{W}" height="{H}" rx="16" fill="url(#bg)"/>'
    x = 22 if narrow else 32
    b += text(title, x - 1, 42 if narrow else 78, (21.5 if len(title) > 22 else 24) if narrow else 26, c["ink"], 740, 116)
    for i, s in enumerate(lines):
        b += text(s, x, (72 if narrow else 111) + i * (23 if narrow else 23), 17 if narrow else 16, c["mute"], 420)
    return defs, b


def support(c, nr):
    W, H = (400, 262) if nr else (840, 190)
    defs, b = frame(c, W, H, "Multi-Agent Customer Support", ["Agents write the refund request.", "A person approves the money."], nr)
    x0, x1, y = (34, 366, 186) if nr else (500, 786, 92)
    xs = [x0 + (x1 - x0) * t for t in (0, .5, 1)]
    gate = xs[1]
    b += f'<path d="M{x0} {y}H{x1}" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/>'
    stop, end = gate - x0 - 24, x1 - x0
    css = (f"@keyframes go{{0%{{transform:translateX(0);opacity:0}}6%{{opacity:1}}26%,56%{{transform:translateX({n(stop)}px)}}"
           f"80%,94%{{transform:translateX({n(end)}px);opacity:1}}100%{{transform:translateX({n(end)}px);opacity:0}}}}")
    css += f".t{{animation:go 8s {EASE} infinite}}"
    css += ("@keyframes open{0%,46%{transform:none}54%,84%{transform:scaleY(0)}94%,100%{transform:none}}"
            ".bar{transform-box:fill-box;transform-origin:top;animation:open 8s ease-in-out infinite}"
            "@keyframes tick{0%,46%{opacity:.25}54%,84%{opacity:1}94%,100%{opacity:.25}}.tick{animation:tick 8s ease-in-out infinite}")
    b += f'<circle cx="{x0}" cy="{y}" r="7" fill="{c["a"]}"/><circle cx="{x1}" cy="{y}" r="7" fill="{c["panel"]}" stroke="{c["a"]}" stroke-width="3"/>'
    b += f'<rect class="bar" x="{n(gate - 3)}" y="{y - 30}" width="6" height="60" rx="3" fill="{c["fail"]}"/>'
    b += f'<g class="tick"><circle cx="{n(gate)}" cy="{y - 42}" r="11" fill="{c["fail"]}"/><path d="M{n(gate - 5)} {y - 42}l3.5 3.8l6.5 -7.4" fill="none" stroke="{c["panel"]}" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></g>'
    b += f'<circle class="t" cx="{x0}" cy="{y}" r="10" fill="{c["b"]}"/>'
    fs = 16 if nr else 14.5
    for s, x, an in (("Request", x0 - 8, "start"), ("Person approves", gate, "middle"), ("Code pays", x1 + 8, "end")):
        b += text(s, x, y + (52 if nr else 54), fs, c["ink"], 520, anchor=an)
    return W, H, "Multi-Agent Customer Support. Agents write a refund request, a person approves it, and plain code records the payout.", b, css, defs


def teacher(c, nr):
    W, H = (400, 284) if nr else (840, 190)
    defs, b = frame(c, W, H, "Teacher AI Platform", ["One textbook chapter in. Lesson plan,", "teacher guide and assessments out."], nr)
    x0, w, y = (22, 356, 156) if nr else (440, 368, 64)
    k = w / 50  # axis runs 0 to 50%
    css = f"@keyframes grow{{from{{transform:scaleX(0)}}}}.g{{transform-box:fill-box;transform-origin:left;animation:grow 1.6s {EASE} .3s both}}"
    fs = 16 if nr else 14.5
    for i, (nm, v, ok) in enumerate((("Science sample", 21, True), ("History sample", 36, False))):
        yy = y + i * (46 if nr else 52)
        b += text(nm, x0, yy - 8, fs, c["ink"], 520)
        b += text(("Passed" if ok else "Failed") + f", {v}%", x0 + w, yy - 8, fs, c["a"] if ok else c["fail"], 680, anchor="end")
        b += f'<rect x="{x0}" y="{yy}" width="{w}" height="10" rx="5" fill="{c["line"]}"/>'
        b += f'<rect class="g" x="{x0}" y="{yy}" width="{n(v * k)}" height="10" rx="5" fill="{c["a"] if ok else c["fail"]}"/>'
    lx = x0 + 25 * k; yb = y + (46 if nr else 52) + 18
    b += f'<path d="M{n(lx)} {y - 4}V{yb}" stroke="{c["ink"]}" stroke-width="2" stroke-dasharray="3 4"/>'
    b += text("Claims not matched to the source, limit 25%", x0 if nr else x0 + w, yb + 20, 15 if nr else 13.5, c["mute"], 420, anchor="start" if nr else "end")
    return W, H, "Teacher AI Platform. Share of claims not matched to the source, limit 25 percent: Science sample 21 percent, passed. History sample 36 percent, failed.", b, css, defs


def innovator(c, nr):
    W, H = (400, 300) if nr else (840, 200)
    defs, b = frame(c, W, H, "AI Innovator", ["Sourced company briefs from documents", "with planted traps."], nr)
    x0, w, y = (22, 356, 164) if nr else (440, 368, 66)
    fs = 16 if nr else 14.5
    css = f"@keyframes in{{from{{transform:translateX(-40px);opacity:0}}}}.d{{animation:in 1.2s {EASE} both}}"
    # means over repeated runs, README section 4: traps handled out of 13 and 12
    for i, (nm, tot, base, full) in enumerate((("Cables company", 13, 7.3, 8.0), ("Chemicals company", 12, 6.7, 6.5))):
        yy = y + i * (50 if nr else 56); X = lambda v: x0 + 8 + (w - 16) * v / tot
        b += text(nm, x0, yy - 12, fs, c["ink"], 520)
        b += text(f"{base} and {full:.1f} of {tot}", x0 + w, yy - 12, fs, c["mute"], 480, anchor="end")
        b += f'<path d="M{x0 + 8} {yy + 4}H{x0 + w - 8}" stroke="{c["line"]}" stroke-width="3" stroke-linecap="round"/>'
        for t in range(tot + 1):
            b += f'<circle cx="{n(X(t))}" cy="{yy + 4}" r="2.4" fill="{c["line"]}"/>'
        b += f'<circle class="d" cx="{n(X(full))}" cy="{yy + 4}" r="8" fill="{c["a"]}"/>'
        b += f'<circle class="d" style="animation-delay:.25s" cx="{n(X(base))}" cy="{yy + 4}" r="8" fill="none" stroke="{c["fail"]}" stroke-width="3"/>'
    ky = y + (50 if nr else 56) + 38; kx = x0 + 8
    b += f'<circle cx="{kx}" cy="{ky - 4}" r="5.5" fill="none" stroke="{c["fail"]}" stroke-width="2.4"/>' + text("Single prompt", kx + 13, ky, 15 if nr else 13.5, c["mute"])
    k2 = kx + 13 + width("Single prompt", 15 if nr else 13.5) + 24
    b += f'<circle cx="{n(k2)}" cy="{ky - 4}" r="6" fill="{c["a"]}"/>' + text("Full pipeline", k2 + 13, ky, 15 if nr else 13.5, c["mute"])
    b += text("Traps handled", x0 + w, ky, 15 if nr else 13.5, c["mute"], anchor="end")
    return W, H, "AI Innovator. Traps handled, mean of repeated runs. Cables company: single prompt 7.3, full pipeline 8.0, of 13. Chemicals company: single prompt 6.7, full pipeline 6.5, of 12.", b, css, defs


def dineflow(c, nr):
    W, H = (400, 268) if nr else (840, 190)
    defs, b = frame(c, W, H, "DineFlow", ["Restaurant ordering for customers,", "chefs, waiters and managers."], nr)
    x0, w, y = (22, 356, 118) if nr else (500, 308, 34)
    cols = 6; cell = w / cols; s = 34 if nr else 36; rowh = 50 if nr else 52
    cyc = [("none", c["mute"]), (c["a"], c["a"]), (c["b"], c["b"]), (c["fail"], c["fail"])]  # free, occupied, waiting, ready
    css = "@keyframes st{" + "".join(f"{i * 25}%,{i * 25 + 21}%{{fill:{f if f != 'none' else c['panel']};stroke:{k}}}" for i, (f, k) in enumerate(cyc)) + f"100%{{fill:{c['panel']};stroke:{c['mute']}}}}}.tb{{animation:st 16s linear infinite}}"
    phase = [3, 9, 14, 6, 1, 11, 12, 5, 8, 2, 15, 7]
    for i in range(12):
        cx = x0 + cell * (i % cols + .5); cy = y + s / 2 + (i // cols) * rowh
        f, k = cyc[int(phase[i] / 4) % 4]
        b += (f'<rect class="tb" style="animation-delay:-{phase[i]}s" x="{n(cx - s / 2)}" y="{n(cy - s / 2)}" width="{s}" height="{s}" rx="{s / 2 if i % 3 == 1 else 8}" '
              f'fill="{c["panel"] if f == "none" else f}" stroke="{k}" stroke-width="2"/>')
    ky = y + rowh * 2 + 18; fs = 15 if nr else 13.5
    items = ["Free", "Occupied", "Waiting", "Ready"]
    tot = sum(width(t, fs) + 15 for t in items); gap = (w - 12 - tot) / 3; x = x0 + 6
    for t, (f, k) in zip(items, cyc):
        b += f'<circle cx="{n(x + 5)}" cy="{ky - 4}" r="5" fill="{f}" stroke="{k}" stroke-width="1.8"/>' + text(t, x + 15, ky, fs, c["mute"])
        x += width(t, fs) + 15 + gap
    return W, H, "DineFlow. Restaurant ordering for customers, chefs, waiters and managers. Illustration of the live table view: free, occupied, waiting and ready.", b, css, defs


for key, fn in (("support", support), ("teacher", teacher), ("innovator", innovator), ("dineflow", dineflow)):
    for th, c in THEMES.items():
        for nr in (False, True):
            open(f"{OUT}/card-{key}-{th}{'-narrow' if nr else ''}.svg", "w", encoding="utf8", newline="\n").write(svg(*fn(c, nr)))
