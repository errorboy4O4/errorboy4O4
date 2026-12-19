"""Shared helpers: set text as outlines, so the SVGs need no fonts at view time."""
import os
import uharfbuzz as hb
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "node_modules/@fontsource-variable/mona-sans/files/mona-sans-latin-wdth-normal.woff2")
TTF = os.path.join(HERE, "mona.ttf")
if not os.path.exists(TTF):
    f = TTFont(SRC); f.flavor = None; f.save(TTF)
_face = hb.Face(hb.Blob.from_file_path(TTF))
UPM = _face.upem
_fonts = {}


def font(wght, wdth):
    k = (round(wght, 1), round(wdth, 1))
    if k not in _fonts:
        fo = hb.Font(_face); fo.set_variations({"wght": k[0], "wdth": k[1]}); _fonts[k] = fo
    return _fonts[k]


def shape(s, wght, wdth):
    b = hb.Buffer(); b.add_str(s); b.guess_segment_properties()
    hb.shape(font(wght, wdth), b, {"kern": True, "liga": False})
    return [(i.codepoint, p.x_advance, p.x_offset) for i, p in zip(b.glyph_infos, b.glyph_positions)]


def n(v):
    r = f"{v:.1f}".rstrip("0").rstrip(".")
    return "0" if r in ("-0", "") else r


def glyph(gid, wght, wdth, size, x, y):
    k = size / UPM; out = []
    P = lambda a, b: f"{n(x + a * k)} {n(y - b * k)}"
    fn = hb.DrawFuncs()
    fn.set_move_to_func(lambda a, b, c: out.append("M" + P(a, b)))
    fn.set_line_to_func(lambda a, b, c: out.append("L" + P(a, b)))
    fn.set_quadratic_to_func(lambda a, b, d, e, c: out.append("Q" + P(a, b) + " " + P(d, e)))
    fn.set_cubic_to_func(lambda a, b, d, e, f, g, c: out.append("C" + P(a, b) + " " + P(d, e) + " " + P(f, g)))
    fn.set_close_path_func(lambda c: out.append("Z"))
    font(wght, wdth).draw_glyph(gid, fn, None)
    return "".join(out)


def width(s, size, wght=400, wdth=100, track=0):
    return sum(a for _, a, _ in shape(s, wght, wdth)) * size / UPM + track * max(len(s) - 1, 0)


def path(s, x, y, size, wght=400, wdth=100, anchor="start", track=0):
    w = width(s, size, wght, wdth, track)
    x -= {"start": 0, "middle": w / 2, "end": w}[anchor]
    d = ""
    for gid, adv, off in shape(s, wght, wdth):
        d += glyph(gid, wght, wdth, size, x + off * size / UPM, y)
        x += adv * size / UPM + track
    return d


def text(s, x, y, size, fill, wght=400, wdth=100, anchor="start", track=0, extra=""):
    return f'<path fill="{fill}" d="{path(s, x, y, size, wght, wdth, anchor, track)}"{(" " + extra) if extra else ""}/>'


THEMES = {
    "light": dict(ink="#16203A", mute="#566077", line="#D5DAE8", panel="#F3F5FC", panel2="#E9EDFA",
                  a="#2F40B5", b="#6575E6", hi="#A3AEFF", fail="#C27400", failbg="#FBE9CC", bg="#FFFFFF"),
    "dark": dict(ink="#EDF0F9", mute="#9BA6BF", line="#2B3449", panel="#141A29", panel2="#1B2338",
                 a="#7485F7", b="#A7B2FF", hi="#E1E5FF", fail="#FFB44A", failbg="#3A2B12", bg="#0D1117"),
}


def svg(w, h, title, body, css="", defs=""):
    t = title.replace("&", "&amp;")
    still = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{t}">'
            f'<title>{t}</title><style>{css}{still}</style><defs>{defs}</defs>{body}</svg>\n')
