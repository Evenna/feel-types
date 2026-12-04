#!/usr/bin/env python3
"""Build the FEEL personality sheet: desktop 2400x1350 + mobile flow layout."""
import base64
import pathlib

from face import face

ROOT = pathlib.Path(__file__).parent
W, H = 2400, 1350
M = 72
GL, GR = 268, 2328
COL_W = (GR - GL) / 4
ROW_Y0, TILE_H = 218, 194

PAPER, INK, GREY, HAIR = "#FCFAF6", "#201D18", "#87816F", "#CFC9B8"
YEL = "#FFC400"

FAMILIES = [
    dict(key="VOCAL · RATIONAL", cn="外放 · 理性", col="把看到的东西说给你听",
         tints=["#7EA8D8", "#4E7FB5", "#2F5C8C", "#20415F"],
         types=[("OVSR", "测绘", "Surveyor", "先把这个房间量一遍，再开口说话。"),
                ("OVCR", "向导", "Wayfinder", "出门前把路线和天气都讲清楚。"),
                ("NVSR", "台账", "Ledger", "你随口说过的小事，它都记着，随时报数。"),
                ("NVCR", "司时", "Timekeeper", "几点该做什么，它比你还准。")]),
    dict(key="VOCAL · EMOTIONAL", cn="外放 · 感性", col="把情绪说给你听",
         tints=["#FFCE55", "#F0B21E", "#C98A12", "#8A5F12"],
         types=[("OVSW", "拾荒", "Forager", "总能把外面的新东西叼回来给你看。"),
                ("OVCW", "献礼", "Gifter", "找到什么都先想「给你」。"),
                ("NVSW", "絮语", "Murmurer", "你在厨房，它就在脚边一直说话。"),
                ("NVCW", "迎门", "Greeter", "门一响它就过来，先说话，再靠近。")]),
    dict(key="QUIET · RATIONAL", cn="陪伴 · 理性", col="不说话，但事情都做对",
         tints=["#D3DEB4", "#BCCB98", "#93A86B", "#63784A"],
         types=[("OQSR", "巡夜", "Nightwatch", "你不睡它不睡，走一圈，回来看看你。"),
                ("OQCR", "摆正", "Orderly", "把桌上的东西一件件推回原位。"),
                ("NQSR", "守炉", "Hearth", "守着灶台和汤，火大一点它就叫你。"),
                ("NQCR", "定盘", "Steady", "一天里最不动的那一个，你抬头它就在。")]),
    dict(key="QUIET · EMOTIONAL", cn="陪伴 · 感性", col="不说话，但一直在你旁边",
         tints=["#F2BDB2", "#E8A498", "#C97F72", "#9C5A50"],
         types=[("OQSW", "拾光", "Gleaner", "把白天掉的碎东西，一件件收起来。"),
                ("OQCW", "同坐", "Sitter", "你坐着它就坐着，什么都不做。"),
                ("NQSW", "依偎", "Lean", "不谈条件地靠过来。"),
                ("NQCW", "守睡", "Sleeper", "你睡了它才睡，早上比你先醒。")]),
]

COLS = ["EXPLORE / SENSITIVE", "EXPLORE / COMPOSED",
        "STABLE / SENSITIVE", "STABLE / COMPOSED"]

BAND = [
    ("F", "EARS", "耳朵", "OVSR", "NVSR", "探索", "安定",
     "探索半径：向外找新事 / 向内守日常"),
    ("E₁", "MOUTH", "嘴", "OVSR", "OQSR", "外放", "安静",
     "主动性：先说 / 先看"),
    ("E₂", "EYES", "眼睛", "OVSR", "OVCR", "敏感", "从容",
     "跟进：多问几次 / 一次就够"),
    ("L", "HEAD", "头型", "OVSR", "OVSW", "理性", "感性",
     "回应顺序：先给方案 / 先给情绪"),
]


def font_face(name, path, weight, style="normal"):
    b = base64.b64encode((ROOT / "fonts" / path).read_bytes()).decode()
    return (f"@font-face{{font-family:'{name}';font-weight:{weight};font-style:{style};"
            f"font-display:block;src:url(data:font/woff2;base64,{b}) format('woff2')}}")


FONTS = "".join([
    font_face("Bodoni", "bodoni-moda-latin-400-normal.woff2", 400),
    font_face("Bodoni", "bodoni-moda-latin-400-italic.woff2", 400, "italic"),
    font_face("Inter", "inter-latin-300-normal.woff2", 300),
    font_face("Inter", "inter-latin-400-normal.woff2", 400),
    font_face("Inter", "inter-latin-500-normal.woff2", 500),
    font_face("Inter", "inter-latin-600-normal.woff2", 600),
])


# ── desktop (absolute grid) ─────────────────────────────────────────────
def desktop():
    P = []
    add = P.append

    add(f'<div style="position:absolute;left:0;top:0;width:{W}px;height:4px;background:{YEL}"></div>')

    add(f'<div class="micro" style="position:absolute;left:{M}px;top:40px">'
        'MEALMATE / COMPANION RESEARCH</div>')
    add(f'<div class="serif" style="position:absolute;left:{M-4}px;top:58px;font-size:70px;'
        'font-style:italic;letter-spacing:-1px;line-height:1">FEEL Personality</div>')
    add(f'<div style="position:absolute;left:722px;top:34px;width:1px;height:128px;'
        f'background:{HAIR}"></div>')
    add(f'<div class="serif" style="position:absolute;left:766px;top:50px;font-size:39px;'
        'letter-spacing:-0.3px;line-height:1.1">Sixteen types, four dimensions.</div>')
    add(f'<div style="position:absolute;left:768px;top:112px;font-size:14.5px;color:{GREY};'
        'width:900px;line-height:1.5">Every letter of a code names one bipolar axis of the '
        'growth model. A type is the region a cat settles into — not a box it is put in.</div>')
    add(f'<div class="micro" style="position:absolute;right:{M}px;top:40px;text-align:right">'
        'MODEL / 02</div>')
    add(f'<div style="position:absolute;right:{M}px;top:64px;font-size:15px;text-align:right">'
        'The sixteen characters</div>')
    add(f'<div style="position:absolute;right:{M}px;top:90px;font-size:13px;color:{GREY};'
        'text-align:right;line-height:1.5">Prototype simulation<br>2026</div>')
    add(f'<div style="position:absolute;left:{M}px;top:180px;width:{W-2*M}px;height:1px;'
        f'background:{INK};opacity:.6"></div>')

    add(f'<div style="position:absolute;left:{M}px;top:198px;width:34px;height:34px;'
        f'background:{YEL}"></div>')
    add(f'<div style="position:absolute;left:{M+11}px;top:207px;font-size:14px;font-weight:600">01</div>')
    add(f'<div class="serif" style="position:absolute;left:{M+48}px;top:195px;font-size:31px">'
        'The sixteen</div>')
    for i, en in enumerate(COLS):
        x = GL + i * COL_W
        add(f'<div class="micro" style="position:absolute;left:{x+14}px;top:200px">{en}</div>')

    for r, fam in enumerate(FAMILIES):
        y = ROW_Y0 + r * TILE_H
        for c, (code, cn, en, line) in enumerate(fam["types"]):
            x = GL + c * COL_W
            col = fam["tints"][c]
            add(f'<div style="position:absolute;left:{x}px;top:{y}px;width:{COL_W}px;'
                f'height:{TILE_H}px;border-top:1px solid {HAIR}">'
                f'<img src="m{r}{c}.png" width="182" height="182" alt="" '
                f'style="position:absolute;left:-4px;top:4px">'
                f'<div style="position:absolute;left:186px;top:32px;width:{COL_W-200}px">'
                f'<div class="code">{code}</div>'
                f'<div style="margin-top:16px"><span class="cn">{cn}</span>'
                f'<span class="lat">{en}</span></div>'
                f'<div class="line">{line}</div></div></div>')

    for i in range(1, 4):
        x = GL + i * COL_W
        add(f'<div style="position:absolute;left:{x}px;top:{ROW_Y0+34}px;width:1px;'
            f'height:{4*TILE_H-34}px;background:{HAIR}"></div>')
    add(f'<div style="position:absolute;left:{GL}px;top:{ROW_Y0+4*TILE_H}px;'
        f'width:{GR-GL}px;height:1px;background:{INK};opacity:.6"></div>')

    for r, fam in enumerate(FAMILIES):
        y = ROW_Y0 + r * TILE_H + 24
        add(f'<div style="position:absolute;left:{M}px;top:{y}px;width:172px">'
            f'<div style="width:24px;height:24px;background:{fam["tints"][1]}"></div>'
            f'<div class="micro" style="margin-top:14px;letter-spacing:.13em">{fam["key"]}</div>'
            f'<div style="font-size:17px;margin-top:9px;letter-spacing:.04em">{fam["cn"]}</div>'
            f'<div style="font-size:12.5px;color:{GREY};margin-top:9px;line-height:1.65">'
            f'{fam["col"]}</div></div>')

    by = ROW_Y0 + 4 * TILE_H + 30
    add(f'<div style="position:absolute;left:{M}px;top:{by}px;width:34px;height:34px;'
        f'background:{YEL}"></div>')
    add(f'<div style="position:absolute;left:{M+11}px;top:{by+9}px;font-size:14px;font-weight:600">02</div>')
    add(f'<div class="serif" style="position:absolute;left:{M+48}px;top:{by-3}px;font-size:31px">'
        'How a letter becomes a shape</div>')
    add(f'<div class="micro" style="position:absolute;right:{M}px;top:{by+11}px;text-align:right">'
        'ONE AXIS · ONE GEOMETRIC VARIABLE</div>')

    ty = by + 54
    PAIRS = [((0, 0), (0, 2)), ((0, 0), (2, 0)), ((0, 0), (0, 1)), ((0, 0), (1, 0))]
    for i, (letter, part, part_cn, k1, k2, w1, w2, beh) in enumerate(BAND):
        x = GL + i * COL_W
        (r1, c1), (r2, c2) = PAIRS[i]
        add(f'<div style="position:absolute;left:{x+14}px;top:{ty}px;width:{COL_W-40}px">'
            f'<span class="serif" style="font-size:27px;font-style:italic;margin-right:10px">'
            f'{letter}</span><span class="micro">{part} · {part_cn}</span></div>')
        add(f'<div style="position:absolute;left:{x+4}px;top:{ty+30}px;display:flex;gap:26px;'
            f'align-items:flex-start">'
            f'<div style="text-align:center">'
            f'<img src="m{r1}{c1}.png" width="104" height="104" alt="">'
            f'<div class="cap">{w1}</div></div>'
            f'<div style="text-align:center">'
            f'<img src="m{r2}{c2}.png" width="104" height="104" alt="">'
            f'<div class="cap">{w2}</div></div></div>')
        add(f'<div style="position:absolute;left:{x+14}px;top:{ty+156}px;width:{COL_W-46}px;'
            f'font-size:12.5px;line-height:1.5">{beh}</div>')
        if i:
            add(f'<div style="position:absolute;left:{x}px;top:{ty-6}px;width:1px;'
                f'height:200px;background:{HAIR}"></div>')

    add(f'<div class="micro" style="position:absolute;left:{M}px;top:{ty+52}px;width:156px;'
        'line-height:1.95;letter-spacing:.12em">READ A CODE<br>LEFT TO RIGHT<br>'
        '<span style="color:#B5AF9E">耳 · 嘴 · 眼 · 头</span></div>')

    add(f'<div style="position:absolute;left:{M}px;top:1305px;width:{W-2*M}px;height:1px;'
        f'background:{HAIR}"></div>')
    add(f'<div style="position:absolute;left:{M}px;top:1319px;font-size:11.5px;color:{GREY};'
        'width:1700px;line-height:1.5">Types are presets, not boxes — inside a type, the '
        'distance from 50 on each axis still modulates intensity (the ±20 band of the model). '
        'All sixteen marks are drawn from one 200-unit grid.</div>')
    add(f'<div style="position:absolute;right:{M}px;top:1319px;font-size:11px;color:{GREY};'
        'letter-spacing:.14em;text-align:right">PROTOTYPE SIMULATION / NOT USER DATA</div>')
    return "".join(P)


# ── mobile (flow layout) ────────────────────────────────────────────────
MW = 780
MM = 34


def mobile():
    P = []
    add = P.append
    add(f'<div style="height:4px;background:{YEL}"></div>')
    add(f'<div style="padding:{MM}px {MM}px 0">'
        f'<div class="micro">MEALMATE / COMPANION RESEARCH</div>'
        f'<div class="serif" style="font-size:46px;font-style:italic;letter-spacing:-.5px;'
        f'line-height:1.05;margin-top:14px">FEEL Personality</div>'
        f'<div style="font-size:15px;color:{GREY};margin-top:16px;line-height:1.55;'
        f'width:640px">Sixteen types, four dimensions — one letter, one geometric variable.</div>'
        f'<div style="height:1px;background:{INK};opacity:.55;margin-top:26px"></div></div>')

    for fi, fam in enumerate(FAMILIES):
        add(f'<div style="padding:{46 if fi else 30}px {MM}px 0">'
            f'<div style="display:flex;align-items:center;gap:14px">'
            f'<div style="width:22px;height:22px;background:{fam["tints"][1]}"></div>'
            f'<div class="micro" style="letter-spacing:.13em">{fam["key"]}</div></div>'
            f'<div style="font-size:23px;margin-top:12px;letter-spacing:.04em">{fam["cn"]}'
            f'<span style="font-size:13px;color:{GREY};margin-left:14px;letter-spacing:.02em">'
            f'{fam["col"]}</span></div>'
            f'<div style="display:flex;flex-wrap:wrap;margin-top:6px">')
        tiles = []
        for c, (code, cn, en, line) in enumerate(fam["types"]):
            tiles.append(
                f'<div style="width:356px;border-top:1px solid {HAIR};padding:16px 0 20px">'
                f'<div style="display:flex;gap:6px;align-items:flex-start">'
                f'<img src="m{fi}{c}.png" width="116" height="116" alt="">'
                f'<div style="padding-top:10px">'
                f'<div class="code" style="font-size:10px">{code}</div>'
                f'<div style="font-size:21px;font-weight:500;letter-spacing:.05em;'
                f'margin-top:7px">{cn}</div>'
                f'<div class="lat" style="margin:0;font-size:9px">{en}</div>'
                f'<div style="font-size:12px;line-height:1.6;color:#4C473C;margin-top:7px;'
                f'width:230px">{line}</div></div></div></div>')
        add("".join(tiles) + '</div></div>')

    add(f'<div style="padding:40px {MM}px 0">'
        f'<div style="height:1px;background:{INK};opacity:.55"></div>'
        f'<div class="serif" style="font-size:28px;margin-top:24px">'
        f'How a letter becomes a shape</div>'
        f'<div class="micro" style="margin-top:10px">ONE AXIS · ONE GEOMETRIC VARIABLE · '
        f'左起 耳 · 嘴 · 眼 · 头</div></div>')

    PAIRS = [((0, 0), (0, 2)), ((0, 0), (2, 0)), ((0, 0), (0, 1)), ((0, 0), (1, 0))]
    for i, (letter, part, part_cn, k1, k2, w1, w2, beh) in enumerate(BAND):
        (r1, c1), (r2, c2) = PAIRS[i]
        add(f'<div style="padding:30px {MM}px 0;border-top:1px solid {HAIR};margin:{30 if i==0 else 26}px {MM}px 0;padding-top:24px">'
            f'<span class="serif" style="font-size:25px;font-style:italic;margin-right:12px">'
            f'{letter}</span><span class="micro">{part} · {part_cn}</span>'
            f'<div style="display:flex;gap:26px;margin-top:16px;align-items:flex-start">'
            f'<div style="text-align:center">'
            f'<img src="m{r1}{c1}.png" width="118" height="118" alt="">'
            f'<div class="cap">{w1}</div></div>'
            f'<div style="text-align:center">'
            f'<img src="m{r2}{c2}.png" width="118" height="118" alt="">'
            f'<div class="cap">{w2}</div></div>'
            f'<div style="font-size:13px;line-height:1.6;width:400px;padding-top:34px">'
            f'{beh}</div></div></div>')

    add(f'<div style="padding:34px {MM}px {MM}px;margin-top:34px;border-top:1px solid {HAIR}">'
        f'<div style="font-size:11.5px;color:{GREY};line-height:1.6">Types are presets, not '
        f'boxes — inside a type, the distance from 50 on each axis still modulates intensity '
        f'(the ±20 band of the model).</div>'
        f'<div class="micro" style="margin-top:14px">PROTOTYPE SIMULATION / NOT USER DATA</div></div>')
    return "".join(P)


html = f"""<!doctype html><html lang="zh"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>FEEL Personality — The Sixteen</title>
<style>
{FONTS}
*{{box-sizing:border-box}}
html,body{{margin:0;background:#E9E6DD}}
body{{font-family:Inter,'Helvetica Neue',Arial,'PingFang SC','Hiragino Sans GB',
'Noto Sans CJK SC',sans-serif;color:{INK};-webkit-font-smoothing:antialiased}}
.serif{{font-family:Bodoni,'Times New Roman',serif;font-weight:400}}
.micro{{font-size:10px;letter-spacing:.17em;text-transform:uppercase;color:{GREY};
line-height:1.5;font-weight:500}}
.code{{font-size:11px;letter-spacing:.36em;color:{GREY};font-weight:500}}
.cn{{font-size:27px;font-weight:500;letter-spacing:.06em}}
.lat{{font-size:10px;letter-spacing:.18em;color:{GREY};text-transform:uppercase;
margin-left:12px;font-weight:500}}
.line{{font-size:13px;line-height:1.7;color:#4C473C;margin-top:10px}}
.cap{{font-size:10px;letter-spacing:.14em;color:{GREY};margin-top:9px;font-weight:500}}

#desk{{display:flex;align-items:center;justify-content:center;height:100vh;overflow:hidden}}
#desk .sheet{{position:relative;width:{W}px;height:{H}px;background:{PAPER};
overflow:hidden;flex:0 0 auto}}
#mob{{display:none}}
#mob .sheet{{width:{MW}px;background:{PAPER};margin:0 auto;transform-origin:top left}}

@media (max-width:1120px){{
  html,body{{height:auto}}
  #desk{{display:none}}
  #mob{{display:block;overflow-x:hidden}}
}}
@media print{{
  html,body{{background:#fff;height:auto}}
  #desk{{height:auto;display:block}}
  #desk .sheet{{zoom:1;margin:0 auto}}
  @page{{size:{W//2}px {H//2}px;margin:0}}
}}
</style></head><body>
<div id="desk"><div class="sheet">{desktop()}</div></div>
<div id="mob"><div class="sheet">{mobile()}</div></div>
<script>
function fit(){{
  var d=document.getElementById('desk');
  if(!d.offsetParent) return;
  var s=Math.min(window.innerWidth/{W}, window.innerHeight/{H});
  d.querySelector('.sheet').style.zoom=s;
}}
function fitMob(){{
  var m=document.getElementById('mob');
  if(!m.offsetParent) return;
  var s=window.innerWidth/{MW};
  var sh=m.querySelector('.sheet');
  sh.style.zoom=s; m.style.height=(sh.offsetHeight*s)+'px';
}}
function run(){{fit();fitMob();}}
addEventListener('resize',run); run();
</script></body></html>"""

(ROOT / "index.html").write_text(html)
print("wrote index.html", len(html) // 1024, "KB")