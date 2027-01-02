"""Draws every picture on the profile. Standard library only.

python assets/draw.py          the hero, links, projects and skills
python assets/draw.py year     the contribution city (needs GITHUB_TOKEN; run hourly by the workflow)
"""
import json, os, pathlib, re, sys, urllib.request
from datetime import date

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from lettering import FONT, outlines, text, width

HERE = pathlib.Path(__file__).parent
# name: (day, night). Drawn as "@name"; svg() writes the day colour and lets the night one take over.
COLORS = dict(
    sky=("#FFB9CB", "#143A2E"), name=("#1F4D3D", "#FFB9CB"), shelf=("#1F4D3D", "#0A2019"), dot=("#FFD84D", "#FFE9CF"),
    panel=("#E8F1EB", "#18352A"), title=("#1F4D3D", "#FFB9CB"), body=("#36433E", "#DDE5DF"), fact=("#AD3D17", "#FFB56B"),
    yellow=("#FFD84D", "#D9A92B"), green=("#2C7358", "#27664E"), coral=("#FF9E8C", "#C9604F"), blue=("#9FD3E6", "#3E7F99"),
    top=("#3C8A6C", "#FFD6E0"), left=("#1F4D3D", "#FFB9CB"), right=("#143A2E", "#DB8199"), plate=("#F79DB4", "#0E2C23"), plate2=("#E486A0", "#071A14"))
CREAM, ROSE = "#FFE9CF", "#FFB9CB"
FUR, STRIPE, BIB, PINK, NOSE, INK, IRIS = "#F28C38", "#C9601A", "#FFE9CF", "#F7A8A0", "#E4646A", "#1B1A24", "#FFE36E"
PAPER, LINE, RED, SKIN, SKIN2 = "#FFF8EC", "#D9CDB8", "#D23B2F", "#A9683F", "#8A5230"

BASE = """.a{animation-duration:10s;animation-iteration-count:infinite;animation-timing-function:ease-in-out}
.tail{animation:sway 5s ease-in-out infinite}@keyframes sway{50%{transform:rotate(-7deg)}}
.lid{transform:scaleY(0);animation:blink 7s linear infinite}@keyframes blink{0%,61%,65%,100%{transform:scaleY(0)}62.5%,63.5%{transform:scaleY(1)}}
"""
STILL = "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"


def svg(w, h, body, css=""):
    """The theme switch is inside the picture, because it then follows the theme picked on GitHub too, not only the system's."""
    used = set()

    def tag(m):
        t, extra = m[0], []
        for prop, name in re.findall(r'(fill|stroke)="@(\w+)"', t):
            cls = name if prop == "fill" else name + "-s"
            used.add((cls, prop, name)); extra.append(cls)
            t = t.replace(f'{prop}="@{name}"', f'{prop}="{COLORS[name][0]}"')
        if extra:
            t = re.sub(r'class="([^"]*)"', lambda c: f'class="{c[1]} {" ".join(extra)}"', t) if 'class="' in t else re.sub(r"^<(\w+)", rf'<\1 class="{" ".join(extra)}"', t)
        return t

    body = re.sub(r"<[^>]+>", tag, body)
    night = "".join(f".{c}{{{prop}:{COLORS[n][1]}}}" for c, prop, n in sorted(used))
    css = f"{css}.night{{display:none}}@media(prefers-color-scheme:dark){{{night}.night{{display:inline}}.day{{display:none}}}}{STILL}"
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}"><style>{css}</style>{outlines(body)}{body}</svg>'


# The cat

def head(look=""):
    out = [f'<path d="M-64 -22L-66 -88Q-64 -97 -56 -91L-14 -58Z" fill="{FUR}"/><path d="M64 -22L66 -88Q64 -97 56 -91L14 -58Z" fill="{FUR}"/>'
           f'<path d="M-55 -42L-57 -76L-30 -56ZM55 -42L57 -76L30 -56Z" fill="{PINK}"/>'
           f'<path d="M0 -64C44 -64 72 -38 74 -2C76 34 46 58 0 58C-46 58 -76 34 -74 -2C-72 -38 -44 -64 0 -64Z" fill="{FUR}"/>'
           f'<path d="M-5 -64H5L3 -36Q0 -32 -3 -36ZM-24 -61L-15 -63L-13 -42Q-16 -38 -19 -42ZM24 -61L15 -63L13 -42Q16 -38 19 -42Z'
           f'M-74 2L-54 6Q-52 9 -55 11L-73 12ZM74 2L54 6Q52 9 55 11L73 12ZM-70 22L-54 21Q-51 23 -54 26L-66 31ZM70 22L54 21Q51 23 54 26L66 31Z" fill="{STRIPE}"/>'
           f'<path d="M0 8C14 8 18 14 26 22C38 34 26 56 0 56C-26 56 -38 34 -26 22C-18 14 -14 8 0 8Z" fill="{BIB}"/>']
    shape = "M-19 -3Q0 -9 19 -3Q18 14 0 15Q-18 14 -19 -3Z"
    for x, turn, n in ((-34, 6, "l"), (34, -6, "r")):
        out.append(f'<g transform="translate({x} -4) rotate({turn})"><clipPath id="eye{n}"><path d="{shape}"/></clipPath><path d="{shape}" fill="{IRIS}"/>'
                   f'<g clip-path="url(#eye{n})"><g class="{look}"><ellipse class="day" cx="0" cy="3" rx="5.5" ry="13" fill="{INK}"/><ellipse class="night" cx="0" cy="3" rx="11.5" ry="13" fill="{INK}"/><circle cx="4" cy="-1" r="2.6" fill="#fff"/></g></g>'
                   f'<path class="lid" style="transform-origin:0 -10px" d="M-21 -7Q0 -13 21 -7Q21 17 0 17Q-21 17 -21 -7Z" fill="{FUR}"/>'
                   f'<path d="M-22 -4Q0 -11 22 -4" stroke="{INK}" stroke-width="5" stroke-linecap="round" fill="none"/></g>')
    out.append(f'<path d="M-11 14Q0 9 11 14Q10 22 0 27Q-10 22 -11 14Z" fill="{NOSE}"/>'
               f'<path d="M0 27V33M-15 36Q-6 43 0 33Q6 43 15 36" stroke="{INK}" stroke-width="3.6" stroke-linecap="round" fill="none"/>')
    return "".join(out)


def cat(arm="arm", look="look", nod="nod"):
    """Sitting, turned to the left, looking at you. Feet at y=300, about 300 wide."""
    return (f'<g class="tail" style="transform-origin:206px 284px"><path d="M200 284C270 292 300 250 282 206C274 186 290 172 300 178" fill="none" stroke="{FUR}" stroke-width="26" stroke-linecap="round"/>'
            f'<path d="M287 226L271 218M291 252L273 243M276 274L265 258" stroke="{STRIPE}" stroke-width="9"/></g>'
            f'<path d="M66 128C58 190 60 250 62 300H214C240 262 232 196 196 156C178 136 160 122 156 104Z" fill="{FUR}"/>'
            f'<path d="M193 153L170 163Q165 169 172 172L206 171ZM214 188L187 195Q181 201 188 205L222 206Z" fill="{STRIPE}"/>'
            f'<path d="M66 124C58 180 64 220 86 226C112 222 124 176 118 120Z" fill="{BIB}"/>'
            f'<path d="M150 296C138 262 152 230 184 226" fill="none" stroke="{STRIPE}" stroke-width="5" stroke-linecap="round"/>'
            f'<path d="M126 300Q126 281 148 281Q168 281 170 300Z" fill="{BIB}"/>'
            f'<path d="M80 214V300H114V206Z" fill="{FUR}"/><path d="M70 300Q70 281 93 281Q116 281 116 300Z" fill="{BIB}"/>'
            f'<g class="{arm}" style="transform-origin:92px 180px"><path d="M94 182L6 162" stroke="{FUR}" stroke-width="32" stroke-linecap="round"/>'
            f'<path d="M-8 159L8 162.5" stroke="{BIB}" stroke-width="33" stroke-linecap="round"/><path d="M40 154L36 184M56 157L52 188" stroke="{STRIPE}" stroke-width="7"/></g>'
            f'<g class="{nod}" style="transform-origin:112px 126px"><g transform="translate(112 78)">{head(look)}</g></g>')


def paw(x, y, w=44):
    return (f'<path d="M{x-w/2-2} {y+4}Q{x-w/2-4} {y-26} {x} {y-26}Q{x+w/2+4} {y-26} {x+w/2+2} {y+4}Q{x+w/2} {y+12} {x} {y+12}Q{x-w/2} {y+12} {x-w/2-2} {y+4}Z" fill="{BIB}"/>'
            f'<path d="M{x-7} {y+9}V{y-1}M{x+7} {y+9}V{y-1}" stroke="{LINE}" stroke-width="3" stroke-linecap="round"/>')


# The hero: the cat tests the name, and the name holds

HERO = BASE + """.arm{animation:arm 10s ease-in-out infinite}.nod{animation:nod 10s ease-in-out infinite}.look{animation:look 10s ease-in-out infinite}
@keyframes arm{0%,14%{transform:rotate(-74deg)}22%{transform:rotate(16deg)}27%{transform:rotate(3deg)}31%{transform:translate(-20px,2px) rotate(0)}40%{transform:translate(-22px,3px) rotate(-1deg)}46%{transform:rotate(12deg)}56%,100%{transform:rotate(-74deg)}}
@keyframes nod{0%,16%{transform:rotate(0)}26%,44%{transform:rotate(-7deg) translate(-4px,2px)}58%,100%{transform:rotate(0)}}
@keyframes look{0%,14%{transform:translate(0)}20%,54%{transform:translate(-7px,2px)}62%,100%{transform:translate(0)}}
.t{animation:10s ease-in-out infinite}.t0{animation-name:t0}.t1{animation-name:t1}.t2{animation-name:t2}.t3{animation-name:t3}
"""
for i, a in enumerate((2, 4, 6.5, 10)):
    late = (3 - i) * .7
    HERO += (f"@keyframes t{i}{{0%,{27+late}%{{transform:rotate(0)}}{31+late}%,41%{{transform:rotate(-{a}deg)}}"
             f"{45+late/2}%{{transform:rotate({a*.45:.1f}deg)}}{49+late/2}%{{transform:rotate(-{a*.22:.1f}deg)}}{53+late/2}%,100%{{transform:rotate(0)}}}}\n")


def word(s, x, y, size, tilt=False):
    g, k, z = FONT["d"]["g"], FONT["d"]["k"], size / 1000
    at, out = x, []
    for i, c in enumerate(s):
        d = g[c][1]
        if c == "i":  # its dot is the sun by day and the moon at night
            parts = re.findall(r"M[^M]+", d)
            dot = min(parts, key=lambda p: min(float(v) for v in re.findall(r"[MLQC ,]-?\d+[ ,](-?\d+)", p)))
            d = d.replace(dot, "")
            nums = [float(v) for v in re.findall(r"-?\d+", re.sub(r"[HV]-?\d+", "", dot))]
            top = min(nums[1::2]); xs = nums[0::2]
            cx, cy = at + (min(xs) + max(xs)) / 2 * z, y + top * z + size * .072
            moon = "".join(f'<circle cx="{cx+a*size/180:.1f}" cy="{cy+b*size/180:.1f}" r="{r_*size/180:.1f}" fill="#E9CFAE"/>' for a, b, r_ in ((-7, -3, 4), (8, 6, 5.5), (5, -10, 2.6)))
            moon = f'<g class="night">{moon}</g>'
            out.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{size*.113:.1f}" fill="@dot"/>{moon}')
        turn = f' class="t t{i}" style="transform-origin:{at+6:.0f}px {y}px"' if tilt else ""
        out.append(f'<g{turn}><path fill="@name" transform="translate({at:.1f} {y}) scale({z})" d="{d}"/></g>')
        at += (g[c][0] + k.get(s[i:i + 2], 0)) * z
    return "".join(out), at


def hero():
    W, H, floor = 846, 500, 386
    a, _ = word("Kaushik", 36, 172, 180)
    b, end = word("Gaur", 36, floor, 180, True)
    return svg(W, H, f'<rect x="-4" y="-4" width="{W+8}" height="{H+8}" fill="@sky"/><rect x="-4" y="{floor}" width="{W+8}" height="{H-floor+4}" fill="@shelf"/>{a}{b}'
               f'<g transform="translate({end+30:.0f} {floor-219}) scale(.73)">{cat()}</g>'
               + text("AI engineer. I build AI systems, then test whether they work.", 38, 435, 28.5, CREAM, "b")
               + text("Final year, data science, IIT Madras. Open to remote roles.", 38, 470, 23, CREAM, "m"), HERO)


def hero_narrow():
    W, H, floor = 390, 406, 252
    a, _ = word("Kaushik", 20, 92, 87)
    b, end = word("Gaur", 20, floor, 92, True)
    return svg(W, H, f'<rect x="-4" y="-4" width="{W+8}" height="{H+8}" fill="@sky"/><rect x="-4" y="{floor}" width="{W+8}" height="{H-floor+4}" fill="@shelf"/>{a}{b}'
               f'<g transform="translate({end+8:.0f} {floor-132}) scale(.44)">{cat()}</g>'
               + text("AI engineer. I build AI systems,", 22, 290, 24, CREAM, "b") + text("then test whether they work.", 22, 318, 24, CREAM, "b")
               + text("Final year, data science, IIT Madras.", 22, 354, 21, CREAM) + text("Open to remote roles.", 22, 380, 21, CREAM), HERO)


# Links sit on a shelf. Every link is its own picture, and the pictures join without a gap.

LINKS = [("portfolio", "Portfolio"), ("resume", "Resume"), ("linkedin", "LinkedIn"), ("email", "Email"), ("x", "X")]


def shelf(labels, W, pad, gap, size=25, h=66):
    """[(width, picture)] for one row; the last one fills the rest of the row."""
    out, used = [], 0
    for i, label in enumerate(labels):
        tw = width(label, size, "d")
        x = pad if i == 0 else gap / 2
        w = W - used if i == len(labels) - 1 else round(x + tw + gap / 2)
        used += w
        out.append((w, svg(w, h, f'<rect x="-4" y="-4" width="{w+8}" height="{h+8}" fill="@shelf"/>{text(label, x, 34, size, ROSE, "d")}<rect x="{x:.1f}" y="42" width="{tw:.1f}" height="3" fill="{ROSE}"/>')))
    return out


# Projects

SW, SH = 372, 336


def page(x, y, w, h, title="", turn=0, extra="", lines=0, cls="", start=0):
    rows = "".join(f'<rect x="{x+16}" y="{y+start+i*17}" width="{(w-32)*(.96,.82,.9,.6)[i%4]:.0f}" height="6" fill="{LINE}"/>' for i in range(lines))
    head_ = text(title, x + 16, y + 34, 21, INK, "b") if title else ""
    return f'<g{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}><g transform="rotate({turn} {x+w/2} {y+h/2})"><rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{PAPER}"/>{head_}{rows}{extra}</g></g>'


def check(x, y, c="#2C7358", s=1.0):
    return f'<path d="M{x} {y}l{6*s} {7*s}l{12*s} {-15*s}" fill="none" stroke="{c}" stroke-width="{4.6*s}" stroke-linecap="round" stroke-linejoin="round"/>'


def support():
    css = BASE + """.hand{animation:hand 8s ease-in-out infinite}@keyframes hand{0%,12%{transform:translate(0,0)}20%{transform:translate(-8px,-14px)}25%,29%{transform:translate(-102px,106px)}40%,100%{transform:translate(0,0)}}
.mark{animation:mark 8s linear infinite}@keyframes mark{0%,5%{opacity:0}5.1%,24.9%{opacity:0}25%,96%{opacity:1}100%{opacity:0}}
.look{animation:look 8s ease-in-out infinite}@keyframes look{0%,14%{transform:translate(0)}20%,34%{transform:translate(6px,5px)}46%,100%{transform:translate(0)}}"""
    slip = page(110, 62, 214, 262, "Refund request", -4, "".join(
        text(t, 156, 132 + i * 32, 21, INK) + check(128, 126 + i * 32) for i, t in enumerate(("Order found", "Policy checked")))
        + f'<g class="mark"><g transform="rotate(-7 230 218)"><rect x="150" y="190" width="156" height="56" fill="none" stroke="{RED}" stroke-width="5"/>{text("Approved", 228, 228, 28, RED, "d", "middle")}</g></g>')
    # a person's hand and rubber stamp
    hand = (f'<g transform="translate(52 -48)"><g class="hand"><path d="M336 28L470 14V112L336 100Z" fill="@shelf"/>'
            f'<rect x="232" y="138" width="92" height="20" fill="{INK}"/><path d="M262 138Q266 116 262 96H294Q290 116 294 138Z" fill="{RED}"/>'
            f'<path d="M250 62Q250 44 270 44L352 40V92L296 104Q252 108 250 88Z" fill="{SKIN}"/>'
            f'<path d="M252 62H292M251 78H290M258 94H290" stroke="{SKIN2}" stroke-width="3.5" stroke-linecap="round"/><path d="M300 44Q288 24 270 30Q262 36 274 50L300 62Z" fill="{SKIN}"/></g></g>')
    c = f'<g transform="translate(84 262) scale(.92)">{head("look")}</g>'
    return svg(SW, SH, f'<rect x="-4" y="-4" width="{SW+8}" height="{SH+8}" fill="@yellow"/>{slip}{c}'
               f'<rect y="318" width="{SW}" height="18" fill="{INK}"/>{paw(178, 318)}{hand}', css)


def teacher():
    css = BASE + """.look{animation:read 9s linear infinite}@keyframes read{0%{transform:translate(-8px,5px)}12%{transform:translate(-3px,5px)}13%{transform:translate(-8px,7px)}25%{transform:translate(-3px,7px)}26%{transform:translate(-8px,9px)}38%{transform:translate(-3px,9px)}44%,58%{transform:translate(7px,7px)}66%,94%{transform:translate(0,0)}100%{transform:translate(-8px,5px)}}
.h0,.h1,.h2{animation:h0 9s linear infinite}.h1{animation-name:h1}.h2{animation-name:h2}
@keyframes h0{0%{transform:scaleX(0)}12%,96%{transform:scaleX(1)}100%{transform:scaleX(0)}}@keyframes h1{0%,13%{transform:scaleX(0)}25%,96%{transform:scaleX(1)}100%{transform:scaleX(0)}}@keyframes h2{0%,26%{transform:scaleX(0)}38%,96%{transform:scaleX(1)}100%{transform:scaleX(0)}}
.k{animation:k 9s linear infinite}@keyframes k{0%,40%{opacity:0}43%,96%{opacity:1}100%{opacity:0}}"""
    left = "".join(f'<path d="M52 {212+i*24}Q110 {200+i*24} 166 {212+i*24}" stroke="#8B8272" stroke-width="5" fill="none"/>' for i in range(4))
    hi = "".join(f'<g class="h{i}" style="transform-origin:52px 0"><path d="M52 {212+i*24}Q110 {200+i*24} 166 {212+i*24}" stroke="#FFC933" stroke-width="13" fill="none"/></g>' for i in range(3))
    right = "".join(text(t, 200, 224 + i * 30, 19, INK, "b") + f'<g class="k">{check(314, 219 + i * 30, "#2C7358", .8)}</g>' for i, t in enumerate(("Lesson plan", "Teacher guide", "Assessment")))
    return svg(SW, SH, f'<rect x="-4" y="-4" width="{SW+8}" height="{SH+8}" fill="@green"/><g transform="translate(186 112) scale(1.16)">{head("look")}</g>'
               f'<path d="M22 186L186 204L350 186V318H22Z" fill="{RED}"/><path d="M34 182Q110 164 186 192Q262 164 338 182V302Q262 288 186 312Q110 288 34 302Z" fill="{PAPER}"/>'
               f'<path d="M186 192V312" stroke="{LINE}" stroke-width="4"/>{hi}{left}{right}{paw(70, 188)}{paw(302, 188)}', css)


def innovator():
    css = BASE + """.arm{animation:arm 4s ease-in-out infinite}.nod{animation:nod 4s ease-in-out infinite}.look{animation:look 4s ease-in-out infinite}
@keyframes arm{0%,16%{transform:rotate(-60deg)}30%{transform:rotate(-14deg) translate(20px,0)}50%{transform:rotate(-16deg) translate(-26px,0)}64%,100%{transform:rotate(-60deg)}}
@keyframes nod{0%,20%,70%,100%{transform:rotate(0)}40%,55%{transform:rotate(-6deg)}}@keyframes look{0%{transform:translate(0)}22%,62%{transform:translate(-7px,5px)}80%,100%{transform:translate(0)}}
.p{animation:push 12s linear infinite}.p1{animation-delay:-8s}.p2{animation-delay:-4s}
@keyframes push{0%{transform:translate(0,0)}10.5%{transform:translate(0,0)}16.6%{transform:translate(-66px,0)}18%{transform:translate(-80px,6px) rotate(-16deg)}26%{transform:translate(-128px,250px) rotate(-70deg)}26.1%,92%{transform:translate(0,-330px)}98%,100%{transform:translate(0,0)}}"""
    out = []
    for i, (a, b) in enumerate((("Wrong", "company"), ("Old", "news"), ("Figures", "clash"))):
        out.append(f'<g class="p p{i}" style="transform-origin:150px 214px"><rect x="92" y="128" width="104" height="94" fill="{PAPER}"/>{text(a, 104, 158, 21, INK, "b")}{text(b, 104, 181, 21, INK, "b")}<path d="M104 200l12 12m0 -12l-12 12" stroke="{RED}" stroke-width="4.6" stroke-linecap="round"/><rect x="126" y="203" width="56" height="6" fill="{LINE}"/></g>')
    brief = page(28, 26, 118, 86, "Brief", -4, "".join(f'<rect x="44" y="{76+i*15}" width="{w}" height="6" fill="{LINE}"/>{check(116, 78+i*15, "#2C7358", .7)}' for i, w in enumerate((58, 48))))
    return svg(SW, SH, f'<rect x="-4" y="-4" width="{SW+8}" height="{SH+8}" fill="@coral"/>{brief}{"".join(out)}'
               f'<path d="M64 222H372V244H64Z" fill="{INK}"/><path d="M92 244H110V336H92ZM336 244H354V336H336Z" fill="{INK}"/>'
               f'<g transform="translate(180 42) scale(.6)">{cat()}</g>', css)


def dineflow():
    css = BASE + """.dome{animation:dome 8s ease-in-out infinite}@keyframes dome{0%,18%{transform:translate(0,0)}30%,72%{transform:translate(26px,-74px) rotate(14deg)}84%,100%{transform:translate(0,0)}}
.rise{animation:rise 8s ease-in-out infinite}@keyframes rise{0%,24%{transform:translateY(34px)}38%,68%{transform:translateY(0)}84%,100%{transform:translateY(34px)}}
.look{animation:look 8s ease-in-out infinite}@keyframes look{0%,18%{transform:translate(7px,5px)}32%,70%{transform:translate(8px,2px)}84%,100%{transform:translate(7px,5px)}}
.st{animation:st 2.6s ease-in-out infinite}@keyframes st{50%{transform:translateY(-7px)}}"""
    rice = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>' for x, y, r, c in (
        (218, 230, 9, "#B8461F"), (246, 219, 11, "#B8461F"), (276, 229, 9, "#B8461F"), (232, 221, 4.5, "#2C7358"), (262, 222, 4.5, "#2C7358"), (290, 236, 4.5, "#2C7358"), (204, 238, 4, "#2C7358")))
    return svg(SW, SH, f'<rect x="-4" y="-4" width="{SW+8}" height="{SH+8}" fill="@blue"/><g class="rise"><g transform="translate(94 188) scale(1.02)">{head("look")}</g></g>'
               f'<path class="st" d="M222 178q-10 -14 0 -26t0 -26M250 172q-10 -14 0 -26t0 -26M278 178q-10 -14 0 -26t0 -26" fill="none" stroke="{PAPER}" stroke-width="6" stroke-linecap="round"/>'
               f'<path d="M176 250Q186 204 248 204Q310 204 320 250Z" fill="#F6B73C"/>{rice}'
               f'<g class="dome" style="transform-origin:320px 250px"><path d="M170 252Q172 158 248 156Q324 158 326 252Z" fill="#DDE4EA"/><path d="M190 238Q194 184 232 172" fill="none" stroke="#fff" stroke-width="9" stroke-linecap="round"/><circle cx="248" cy="148" r="12" fill="#AEBAC4"/></g>'
               f'<rect x="150" y="248" width="196" height="12" rx="6" fill="#AEBAC4"/><rect y="260" width="{SW}" height="76" fill="{PAPER}"/>'
               + "".join(f'<rect x="{x}" y="260" width="31" height="76" fill="{RED}"/>' for x in range(0, SW, 62))
               + paw(46, 266) + paw(134, 266), css)


CARDS = {
    "support": ("Multi-Agent Customer Support", support,
                ["Agents look up orders, check policy", "and write refund requests.", "A person approves every payout."], ["Over 91% pass rate", "50 test chats, 3 runs each"]),
    "teacher": ("Teacher AI Platform", teacher,
                ["Turns a textbook chapter into a lesson", "plan, teacher guide and assessment, then", "compares their wording with the chapter’s."], ["192 tests", "10-stage pipeline"]),
    "innovator": ("AI Innovator", innovator,
                  ["Writes a cited company brief from", "messy documents. Every fact needs a", "quote found in the source."], ["1,098 tests", "8-stage pipeline"]),
    "dineflow": ("DineFlow", dineflow,
                 ["Restaurant ordering for guests, chefs,", "waiters and managers. Describe a craving", "and AI builds a dish from what’s in stock."], ["228 tests", "Team of four"]),
}
ACTIONS = {"support": [("demo", "Open the live demo"), ("code", "See the code")], "teacher": [("demo", "Open the live demo"), ("code", "See the code")],
           "innovator": [("brief", "Read a sample brief"), ("code", "See the code")], "dineflow": [("code", "See the code")]}


def split(name, w, size):
    if width(name, size, "d") <= w:
        return [name]
    words = name.split()
    best = min(range(1, len(words)), key=lambda i: max(width(" ".join(words[:i]), size, "d"), width(" ".join(words[i:]), size, "d")))
    return [" ".join(words[:best]), " ".join(words[best:])]


def blurb(name, narrow):
    title, _, lines, facts = CARDS[name]
    W, x = (390, 22) if narrow else (474, 38)
    ts, bs = (39, 21) if narrow else (41, 22)
    names = split(title, W - x - 12, ts)
    block = len(names) * 42 + 12 + len(lines) * 29 + 12 + len(facts) * 28
    H = block + 50 if narrow else SH
    y = (H - block) / 2 + 34
    out = [f'<rect x="-4" y="-4" width="{W+8}" height="{H+8}" fill="@panel"/>']
    for n in names:
        out.append(text(n, x, y, ts, "@title", "d")); y += 42
    y += 2
    for n in lines:
        out.append(text(n, x, y, bs, "@body")); y += 29
    y += 12
    for n in facts:
        out.append(text(n, x, y, 22, "@fact", "b")); y += 28
    return svg(W, H, "".join(out))


# Skills

SKILLS = [
    ("AI and GenAI", [("Agent design", "LangGraph, multi-agent, router and specialist patterns"), ("LLM evaluation", "test sets, pass rates, failure analysis"),
                      ("Guardrails", "human approval, hallucination and grounding checks"), ("RAG", "ChromaDB, embeddings, vector search"),
                      ("LLM APIs", "Claude, Gemini"), ("Prompt engineering", "structured outputs")]),
    ("ML and data", [("Python", "Pandas, NumPy, scikit-learn"), ("SQL", "PostgreSQL, SQLite"), ("Data analysis", "statistics"), ("Dashboards", "Plotly, Streamlit, Power BI, Excel")]),
    ("Engineering", [("Backend", "Flask, FastAPI, SQLAlchemy, REST APIs"), ("Testing", "pytest, suites of up to 1,115 tests"), ("Git and CI", "GitHub, GitHub Actions"), ("Deployment", "Vercel, Render")]),
    ("Working familiarity", [("LangChain", "chat models, tool calling"), ("Hugging Face", "Sentence Transformers embeddings")]),
]


def skills(narrow):
    W, x0 = (390, 22) if narrow else (846, 38)
    out, y = [], 56
    left, bs = (x0, 21) if narrow else (236, 21.5)
    for group, items in SKILLS:
        for i, n in enumerate([group] if narrow else split(group, 185, 28)):
            out.append(text(n, x0, y + i * 29, 30 if narrow else 28, "@title", "d"))
        if narrow:
            y += 34
        for name, what in items:
            out.append(text(name, left, y, bs, "@fact", "b"))
            x = left + width(name + "  ", bs, "b")
            for w in what.split():
                if x + width(w, bs) > W - 20:
                    y += 27; x = left + (18 if narrow else 0)
                out.append(text(w, x, y, bs, "@body")); x += width(w + " ", bs)
            y += 31
        y += 22
    H = y - 16
    return svg(W, H, f'<rect x="-4" y="-4" width="{W+8}" height="{H+8}" fill="@panel"/>{"".join(out)}')


# The contribution city

def city(days, narrow):
    counts = [n for _, n in days]
    total, best = sum(counts), max(counts)
    when = [d for d, n in days if n == best][-1]
    months = {}
    for d, n in days:
        months[d[:7]] = months.get(d[:7], 0) + n
    busy = max(months, key=months.get)
    W, H = (390, 640) if narrow else (846, 520)
    wx, wy, dx, dy = (4.55, 4.9, -10, 5.2) if narrow else (12.6, 3.7, -11.5, 7.2)
    ox, oy, k = (112, 226, 11.5) if narrow else (128, 206, 17)
    P = lambda w, d: (ox + w * wx + d * dx, oy + w * wy + d * dy)
    poly = lambda pts, f: f'<path d="M{"L".join(f"{x:.1f} {y:.1f}" for x, y in pts)}Z" fill="{f}"/>'
    n = (len(days) + 6) // 7
    a, b, c, d_ = P(-.8, -.6), P(n + .6, -.6), P(n + .6, 7.6), P(-.8, 7.6)
    low = lambda p, h=12: (p[0], p[1] + h)
    out = [poly([a, b, c, d_], "@plate"), poly([d_, c, low(c), low(d_)], "@plate2"), poly([b, c, low(c), low(b)], "@plate2")]
    bars, peak = [], None
    for i, (d, v) in enumerate(days):
        w, r = divmod(i, 7)
        if v:
            bars.append((w * wy + r * dy, w, r, v, d == when))
    for _, w, r, v, top in sorted(bars):
        h = v ** .5 * k
        q = [P(w + .08, r + .08), P(w + .92, r + .08), P(w + .92, r + .92), P(w + .08, r + .92)]
        up = [(x, y - h) for x, y in q]
        t, l, s = ("#FFB56B", FUR, STRIPE) if top else ("@top", "@left", "@right")
        out += [poly([q[3], q[2], up[2], up[3]], l), poly([q[1], q[2], up[2], up[1]], s), poly(up, t)]
        if top:
            peak = (sum(x for x, _ in up) / 4, sum(y for _, y in up) / 4)
            z = .36 if narrow else .44
            out.append(f'<g transform="translate({peak[0]-126*z:.1f} {peak[1]-297*z:.1f}) scale({z})">{cat("rest", "gaze", "")}</g>')
    seen = -9
    for i, (d, _) in enumerate(days):
        w = i // 7
        if d[8:] == "01" and w - seen >= (8 if narrow else 4) and w < n - 1:
            x, y = P(w, 7.6)
            out.append(text(date.fromisoformat(d).strftime("%b"), x - (6 if narrow else 4), y + (34 if narrow else 36), 18, "@name", "b", "end" if narrow else "start")); seen = w
    say = lambda iso: f"{int(iso[8:])} {date.fromisoformat(iso).strftime('%B')}"
    month = date.fromisoformat(busy + "-01").strftime("%B")
    if narrow:
        words = (text(f"{total:,}", 22, 82, 84, "@name", "d") + text("contributions in the last year", 22, 112, 23, "@name", "b")
                 + text(f"Best day {say(when)}, with {best}", 22, 582, 22, "@name") + text(f"Busiest month {month}, with {months[busy]}", 22, 612, 22, "@name"))
    else:
        words = (text(f"{total:,}", 34, 112, 118, "@name", "d") + text("contributions in the last year", 36, 148, 26, "@name", "b")
                 + text(f"Best day {say(when)}, with {best}", 36, 456, 22.5, "@name") + text(f"Busiest month {month}, with {months[busy]}", 36, 486, 22.5, "@name"))
    css = BASE + ".rest{transform:rotate(-74deg)}"
    return svg(W, H, f'<rect x="-4" y="-4" width="{W+8}" height="{H+8}" fill="@sky"/>{"".join(out)}{words}', css), total


def fetch(login="errorboy4O4"):
    query = "query($l:String!){user(login:$l){contributionsCollection{contributionCalendar{totalContributions weeks{contributionDays{date contributionCount}}}}}}"
    req = urllib.request.Request("https://api.github.com/graphql", json.dumps({"query": query, "variables": {"l": login}}).encode(),
                                 {"Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}", "User-Agent": "profile-city"})
    with urllib.request.urlopen(req, timeout=30) as r:
        cal = json.load(r)["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    days = [(d["date"], d["contributionCount"]) for w in cal["weeks"] for d in w["contributionDays"]]
    # a bad answer must never reach the page
    if not 365 <= len(days) <= 372 or sum(n for _, n in days) != cal["totalContributions"] or not cal["totalContributions"]:
        sys.exit(f"Nothing drawn: {len(days)} days that add up to {sum(n for _, n in days)}, expected {cal['totalContributions']}")
    return days


def main():
    put = lambda name, s: (HERE / f"{name}.svg").write_text(s, "utf8", newline="\n")
    if sys.argv[1:] == ["year"]:
        days = fetch()
        s, total = city(days, False)
        put("year", s); put("year-narrow", city(days, True)[0])
        readme = HERE.parent / "README.md"
        old = readme.read_text("utf8")
        new, n = re.subn(r"[\d,]+(?= contributions in the last year)", f"{total:,}", old)
        if n == 1 and new != old:
            readme.write_text(new, "utf8", newline="\n")
        return
    put("hero", hero()); put("hero-narrow", hero_narrow())
    names, labels = zip(*LINKS)
    for n, (_, s) in zip(names, shelf(labels, 846, 38, 44)):
        put(f"link-{n}", s)
    for n, (_, s) in zip(names, shelf(labels[:3], 390, 22, 24, 24, 52) + shelf(labels[3:], 390, 22, 24, 24, 58)):
        put(f"link-{n}-narrow", s)
    for n, (_, scene, *_r) in CARDS.items():
        put(f"{n}-scene", scene()); put(f"{n}", blurb(n, False)); put(f"{n}-narrow", blurb(n, True))
        acts, labels = zip(*ACTIONS[n])
        for a, (_, s) in zip(acts, shelf(labels, 846, 38, 44)):
            put(f"{n}-{a}", s)
        for a, (_, s) in zip(acts, shelf(labels, 390, 22, 24, 21, 58)):
            put(f"{n}-{a}-narrow", s)
    put("skills", skills(False)); put("skills-narrow", skills(True))


if __name__ == "__main__":
    main()
