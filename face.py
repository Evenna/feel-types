#!/usr/bin/env python3
"""Parametric FEEL cat mark. One grid, sixteen types.

All marks share a 200 x 200 field and fixed anchors:

    head      centre (100,106)   circle r55   |  square 106x110 r10
    ear base  y = 74, x 60..100  (mirrored)
    eyes      (78,100) (122,100)
    nose      (100,116) triangle
    mouth     (100,139)

Each bipolar dimension moves exactly one thing:

    L   Rational / Emotional  -> head shape   square / circle
    F   Explore / Stable      -> ear apex     up (78,20) / out (56,40)
    E2  Sensitive / Composed  -> eye          dot / bar
    E1  Vocal / Quiet         -> mouth        open ellipse / closed bar

Ears take a second tone of the type colour and features flip to paper on
dark tints, so every mark keeps the same contrast at any size.
"""
INK = "#201D18"
PAPER = "#FCFAF6"

CY = 106
EYE_Y = 100
NOSE = [(91, 116), (109, 116), (100, 126)]
MOUTH_Y = 139
EAR_BASE_Y = 74
EAR_X0, EAR_X1 = 60, 100
APEX = {"o": (78, 20), "n": (56, 40)}


def _hex2rgb(c):
    c = c.lstrip("#")
    return tuple(int(c[i:i + 2], 16) for i in (0, 2, 4))


def _rgb2hex(t):
    return "#" + "".join(f"{max(0, min(255, round(v))):02x}" for v in t)


def shade(color, k):
    return _rgb2hex(tuple(v * k for v in _hex2rgb(color)))


def luma(color):
    r, g, b = _hex2rgb(color)
    return 0.299 * r + 0.587 * g + 0.114 * b


def face(code, color, size=120, bg=None):
    f, e1, e2, l = (c.lower() for c in code)
    dark = luma(color) < 122
    ink = PAPER if dark else INK
    ear_col = shade(color, 1.34 if dark else 0.80)

    if l == "r":
        head = ('<rect x="47" y="51" width="106" height="110" rx="10" '
                'fill="{}"/>').format(color)
    else:
        head = f'<circle cx="100" cy="{CY}" r="55" fill="{color}"/>'

    ax, ay = APEX[f]
    ear_l = f"M{EAR_X0} {EAR_BASE_Y} L{ax} {ay} L{EAR_X1} {EAR_BASE_Y} Z"
    ear_r = (f"M{200 - EAR_X1} {EAR_BASE_Y} L{200 - ax} {ay} "
             f"L{200 - EAR_X0} {EAR_BASE_Y} Z")
    g = [f'<path d="{ear_l}" fill="{ear_col}"/>',
         f'<path d="{ear_r}" fill="{ear_col}"/>', head]

    for cx in (78, 122):
        if e2 == "s":
            g.append(f'<circle cx="{cx}" cy="{EYE_Y}" r="12.5" fill="{ink}"/>')
        else:
            g.append(f'<rect x="{cx - 16}" y="{EYE_Y - 4.5}" width="32" height="9" '
                     f'rx="4.5" fill="{ink}"/>')

    g.append('<path d="M{} {} L{} {} L{} {} Z" fill="{}"/>'.format(
        *NOSE[0], *NOSE[1], *NOSE[2], ink))

    if e1 == "v":
        g.append(f'<ellipse cx="100" cy="{MOUTH_Y}" rx="9" ry="9" fill="{ink}"/>')
    else:
        g.append(f'<rect x="90" y="{MOUTH_Y - 2.5}" width="20" height="5" rx="2.5" '
                 f'fill="{ink}"/>')

    inner = f'<rect width="200" height="200" fill="{bg}"/>' if bg else ""
    return (f'<svg viewBox="0 0 200 200" width="{size}" height="{size}" '
            f'xmlns="http://www.w3.org/2000/svg">{inner}{"".join(g)}</svg>')


if __name__ == "__main__":
    import sys
    print(face(sys.argv[1] if len(sys.argv) > 1 else "OVSR", "#4E7FB5"))