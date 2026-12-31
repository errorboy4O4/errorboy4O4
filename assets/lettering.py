"""Set text as outlines, so it looks the same on every device. d: Sansita Black, b/m: Alegreya Sans Bold/Medium."""
import json, pathlib, re
FONT = json.loads((pathlib.Path(__file__).parent / "glyphs.json").read_text("utf8"))

def width(s, size, f="m"):
    g, k = FONT[f]["g"], FONT[f]["k"]
    return sum(g[c][0] + k.get(s[i:i + 2], 0) for i, c in enumerate(s)) * size / 1000

def ref(f, c):
    return f"{f}{ord(c):x}"

def text(s, x, y, size, fill, f="m", anchor="start"):
    if anchor != "start":
        x -= width(s, size, f) * (1 if anchor == "end" else .5)
    g, k = FONT[f]["g"], FONT[f]["k"]
    z, at, out = size / 1000, 0, []
    for i, c in enumerate(s):
        if g[c][1]:
            out.append(f'<use href="#{ref(f, c)}" x="{at}"/>')
        at += g[c][0] + k.get(s[i:i + 2], 0)
    return f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({z:.4f})">{"".join(out)}</g>'

def outlines(body):
    """The shapes of the letters a picture uses, each one once."""
    seen = sorted(set(re.findall(r'href="#([dbm])([0-9a-f]+)"', body)))
    return "<defs>" + "".join(f'<path id="{f}{h}" d="{FONT[f]["g"][chr(int(h, 16))][1]}"/>' for f, h in seen) + "</defs>" if seen else ""
