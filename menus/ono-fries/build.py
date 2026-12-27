"""Builds three self-contained Ono Fries menu samples. Usage: python3 build.py FONT_DIR"""
import base64, random, sys, pathlib

FD = pathlib.Path(sys.argv[1])
OUT = pathlib.Path(__file__).parent
OLIVE, DEEP, ORANGE, CREAM = "#5B6330", "#343A1B", "#FFB066", "#FFF5E4"

def faces():
    css = ""
    ar = "U+0600-06FF,U+0750-077F,U+08A0-08FF,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F"
    la = "U+0000-00FF,U+2010-2027"
    for fam, pkg, weights in [("Cairo", "cairo", [400, 700, 900]), ("Lalezar", "lalezar", [400])]:
        for w in weights:
            for sub, rng in [("arabic", ar), ("latin", la)]:
                f = next(FD.glob(f"fontsource-{pkg}-*/package/files/{pkg}-{sub}-{w}-normal.woff2"))
                b = base64.b64encode(f.read_bytes()).decode()
                css += f"@font-face{{font-family:{fam};font-weight:{w};src:url(data:font/woff2;base64,{b}) format('woff2');unicode-range:{rng}}}"
    return css

# placeholder items: (name, description, price, kind, tag)
SECTIONS = [
 ("الفرايز", "المقرمش على أصوله", [
  ("فرايز كلاسيك", "بطاطا مقرمشة وملح أونو", "2,000", "plain", ""),
  ("فرايز سبايسي", "خلطة حارة وصوص شطة", "3,000", "spicy", "حار"),
  ("فرايز بالجبن", "صوص شيدر ذائب", "3,500", "cheese", ""),
  ("فرايز بارميزان وثوم", "زبدة ثوم وبارميزان وبقدونس", "4,000", "parm", "")]),
 ("الفرايز المحمّلة", "وجبة كاملة بعلبة", [
  ("أونو الخاص", "دجاج، شيدر، هالبينو وصوص أونو", "5,500", "ono", "الأكثر طلباً"),
  ("دجاج كرسبي", "قطع كرسبي ومايونيز بالعسل", "5,500", "chicken", ""),
  ("لحم وجبن", "لحم مفروم متبّل وشيدر", "6,000", "beef", "جديد"),
  ("رانش دجاج", "دجاج مشوي وصوص رانش", "5,000", "ranch", ""),
  ("باربكيو", "دجاج، باربكيو وبصل مقرمش", "5,000", "bbq", "")]),
 ("الإضافات والمشروبات", "كمّل الطلب", [
  ("صوص إضافي", "شيدر، رانش، ثوم أو أونو", "500", "dip", ""),
  ("مشروب غازي", "علبة باردة", "750", "soda", ""),
  ("ليموناضة أونو", "ليمون طازج ونعناع", "2,500", "lemon", "")]),
]

def art(kind, box, mark):
    r = random.Random(kind)
    s = '<svg viewBox="0 0 120 120" aria-hidden="true">'
    if kind == "dip":
        return s + f'<path d="M26 55h68l-9 44q-1 7-9 7H44q-8 0-9-7z" fill="{box}"/><ellipse cx="60" cy="55" rx="36" ry="13" fill="#fff"/><ellipse cx="60" cy="55" rx="29" ry="9" fill="#F59A23"/></svg>'
    if kind in ("soda", "lemon"):
        c = "#C4432B" if kind == "soda" else "#F6D55C"
        s += f'<path d="M36 36h48l-6 70q-1 6-7 6H49q-6 0-7-6z" fill="{c}"/><rect x="32" y="29" width="56" height="10" rx="4" fill="#fff" stroke="{box}" stroke-width="3"/><path d="M62 29l12-23h14" stroke="{box}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="60" cy="72" r="15" fill="#fff"/><text x="60" y="76" text-anchor="middle" font-family="Cairo" font-weight="900" font-size="11" fill="{DEEP}">ONO</text>'
        if kind == "lemon":
            s += '<circle cx="34" cy="34" r="14" fill="#FFE04D" stroke="#fff" stroke-width="3"/><path d="M34 22v24M22 34h24" stroke="#fff" stroke-width="2"/>'
        return s + "</svg>"
    for i in range(17):
        x = 27 + i * 4 + r.uniform(-2, 2); h = r.uniform(42, 62); a = (i - 8) * 3 + r.uniform(-4, 4)
        col = r.choice(["#FFD35A", "#F7BE3C", "#FFC94A"]) if kind != "spicy" else r.choice(["#F6A12E", "#E9871F", "#FFB53D"])
        s += f'<rect x="{x:.1f}" y="{66-h:.1f}" width="7.5" height="{h+10:.1f}" rx="2" fill="{col}" stroke="#C98A1B" stroke-width=".8" transform="rotate({a:.1f} {x+4:.1f} 72)"/>'
    def bits(n, color, rx, ry, y0=30, y1=58):
        return "".join(f'<ellipse cx="{r.uniform(34,86):.1f}" cy="{r.uniform(y0,y1):.1f}" rx="{rx}" ry="{ry}" fill="{color}" transform="rotate({r.randint(0,90)} 60 45)"/>' for _ in range(n))
    def drizzle(color):
        return f'<path d="M30 46q8-14 15 0t15 0t15 0t15-3" stroke="{color}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    if kind == "cheese": s += drizzle("#FF9F1C") + drizzle("#FF9F1C").replace("M30 46", "M32 58")
    if kind == "spicy": s += bits(22, "#C92A12", 2, 1.2) + drizzle("#D7371C")
    if kind == "parm": s += bits(22, "#FFF6D8", 2.6, 1.4) + bits(14, "#4F7A28", 2, 1.2)
    if kind == "ono": s += bits(8, "#B8641F", 7, 5) + drizzle("#FF9F1C") + bits(7, "#4F7A28", 4, 3)
    if kind == "chicken": s += bits(9, "#C9761E", 8, 6) + drizzle("#FFF3C4")
    if kind == "beef": s += bits(30, "#6B3618", 3.6, 3) + drizzle("#FF9F1C")
    if kind == "ranch": s += bits(9, "#D99A55", 7, 5) + drizzle("#FFFDF3") + bits(12, "#4F7A28", 1.6, 1)
    if kind == "bbq": s += bits(8, "#A8521C", 7, 5) + drizzle("#5E1F0E") + bits(10, "#F1B65B", 3, 1.4)
    s += f'<path d="M24 58q36 18 72 0l-9 50q-1 6-8 6H41q-7 0-8-6z" fill="{box}"/><text x="60" y="94" text-anchor="middle" font-family="Cairo" font-weight="900" font-size="19" fill="{mark}">ONO</text></svg>'
    return s

BASE = f"""*{{margin:0;padding:0;box-sizing:border-box}}body{{font-family:Cairo,sans-serif;-webkit-font-smoothing:antialiased}}
main{{max-width:430px;margin:0 auto;overflow:hidden;min-height:100vh}}svg{{display:block;width:100%;height:auto}}
.price b{{font-weight:900}}.price small{{font-size:.62em;font-weight:700;margin-inline-start:3px}}
footer{{text-align:center;padding:22px 18px 26px;font-size:12px;line-height:2}}"""

def price(p): return f'<span class="price"><b>{p}</b><small>د.ع</small></span>'
FOOT = "<footer>للطلب: 07XX XXX XXXX<br>العنوان وحسابات السوشيال تنضاف هنا<br>نموذج أولي · الآيتمات والأسعار مؤقتة</footer>"

def style_a():
    css = f"""body{{background:#23270F}}main{{background:{DEEP};color:{CREAM}}}
header{{text-align:center;padding:34px 20px 8px}}.logo{{font-family:Lalezar;font-size:64px;line-height:1.1;color:{ORANGE}}}
.en{{font-weight:700;letter-spacing:9px;font-size:13px;direction:ltr}}.hero{{width:210px;margin:8px auto 0}}
h2{{display:flex;align-items:center;gap:12px;color:{ORANGE};font-size:21px;padding:26px 22px 6px}}h2:after{{content:"";flex:1;height:1px;background:{ORANGE};opacity:.45}}
.row{{display:flex;gap:14px;align-items:center;padding:12px 20px;border-bottom:1px solid #ffffff14}}
.pic{{width:82px;flex:none;background:{OLIVE};border-radius:50%;padding:7px}}.txt{{flex:1}}h3{{font-size:16px}}p{{font-size:12px;color:#D5D6BF;line-height:1.7}}
.tag{{display:inline-block;font-size:10px;font-weight:900;color:{DEEP};background:{ORANGE};border-radius:20px;padding:0 8px;margin-inline-start:6px}}
.price{{color:{ORANGE};font-size:19px;white-space:nowrap}}footer{{color:#C9CBB0}}"""
    body = f'<header><div class="logo">أونو فرايز</div><div class="en">ONO FRIES</div><div class="hero">{art("ono", ORANGE, DEEP)}</div></header>'
    for title, _, items in SECTIONS:
        body += f"<section><h2>{title}</h2>"
        for n, d, p, k, t in items:
            tag = f'<span class="tag">{t}</span>' if t else ""
            body += f'<div class="row"><div class="pic">{art(k, ORANGE, DEEP)}</div><div class="txt"><h3>{n}{tag}</h3><p>{d}</p></div>{price(p)}</div>'
        body += "</section>"
    return css, body

def style_b():
    css = f"""body{{background:#EFE4CE}}main{{background:{CREAM};color:{DEEP}}}
header{{background:{ORANGE};border-radius:0 0 46px 46px;display:flex;align-items:center;padding:26px 22px;gap:8px}}
.brand{{flex:1}}.logo{{font-weight:900;font-size:36px;line-height:1.3}}header p{{font-weight:700;font-size:13px}}.hero{{width:145px}}
h2{{font-size:22px;font-weight:900;padding:24px 18px 0;color:{OLIVE}}}.sub{{padding:0 18px 10px;font-size:12px;color:#8A8A6C}}
.grid{{display:grid;grid-template-columns:1fr 1fr;gap:12px;padding:0 16px}}
.card{{background:#fff;border-radius:22px;padding:10px 10px 12px;box-shadow:0 6px 16px #5b633018;display:flex;flex-direction:column;position:relative}}
.pic{{background:#FFE6C9;border-radius:16px;padding:6px 18px}}h3{{font-size:15px;margin-top:8px}}.card p{{font-size:11px;color:#77785F;line-height:1.7;flex:1}}
.price{{align-self:flex-start;background:{OLIVE};color:#fff;border-radius:30px;padding:2px 14px;font-size:16px;margin-top:8px}}
.tag{{position:absolute;top:6px;right:6px;background:{DEEP};color:{ORANGE};font-size:10px;font-weight:900;border-radius:20px;padding:2px 9px}}
.wide{{grid-column:1/-1;flex-direction:row;gap:12px;align-items:center;background:{OLIVE};color:#fff}}.wide .pic{{width:150px;flex:none;padding:8px}}
.wide p{{color:#E9EBD5}}.wide .price{{background:{ORANGE};color:{DEEP};display:inline-block}}footer{{background:{OLIVE};color:#fff;margin-top:26px;border-radius:36px 36px 0 0}}"""
    body = f'<header><div class="brand"><div class="logo">أونو فرايز</div><p>قرمشة تفتح النفس</p></div><div class="hero">{art("cheese", OLIVE, CREAM)}</div></header>'
    for title, sub, items in SECTIONS:
        body += f'<section><h2>{title}</h2><div class="sub">{sub}</div><div class="grid">'
        for n, d, p, k, t in items:
            tag = f'<span class="tag">{t}</span>' if t else ""
            pic = f'<div class="pic">{art(k, OLIVE, CREAM)}</div>'
            if k in ("ono", "lemon"):
                body += f'<article class="card wide">{tag}{pic}<div><h3>{n}</h3><p>{d}</p>{price(p)}</div></article>'
            else:
                body += f'<article class="card">{tag}{pic}<h3>{n}</h3><p>{d}</p>{price(p)}</article>'
        body += "</div></section>"
    return css, body

def style_c():
    css = f"""body{{background:#E89A52}}main{{background:{ORANGE};color:{DEEP}}}
header{{text-align:center;padding:28px 16px 0}}.logo{{font-family:Lalezar;font-size:88px;line-height:1.05;color:{DEEP};text-shadow:4px 4px 0 {CREAM}}}
.slogan{{display:inline-block;background:{DEEP};color:{CREAM};font-family:Lalezar;font-size:20px;padding:0 18px;transform:rotate(-3deg);margin-top:6px}}
.block{{margin:24px 14px 0;background:{CREAM};border:3px solid {DEEP};border-radius:20px;box-shadow:6px 6px 0 {DEEP};padding:4px 12px 10px}}
h2{{font-family:Lalezar;font-weight:400;font-size:27px;background:{OLIVE};color:{CREAM};border:3px solid {DEEP};border-radius:12px;display:table;margin:-18px auto 6px;padding:0 22px;transform:rotate(-2deg)}}
.row{{display:flex;align-items:center;gap:10px;padding:9px 0;border-bottom:2px dashed #343a1b40}}.row:last-child{{border:0}}
.pic{{width:74px;flex:none}}.txt{{flex:1;min-width:0}}h3{{font-family:Lalezar;font-weight:400;font-size:21px;line-height:1.4}}p{{font-size:11px;font-weight:700;color:{OLIVE};line-height:1.6}}
.price{{font-family:Cairo;background:{ORANGE};border:2px solid {DEEP};border-radius:10px;padding:2px 8px;font-size:17px;white-space:nowrap;transform:rotate(-3deg)}}
.tag{{display:inline-block;background:#D7431F;color:#fff;font-size:10px;font-weight:900;border-radius:5px;padding:0 7px;transform:rotate(-4deg);margin-inline-start:6px;font-family:Cairo;vertical-align:middle}}
footer{{font-weight:700}}"""
    body = f'<header><div class="logo">أونو فرايز</div><div class="slogan">وحدة ما تكفي!</div></header>'
    for title, _, items in SECTIONS:
        body += f'<section class="block"><h2>{title}</h2>'
        for n, d, p, k, t in items:
            tag = f'<span class="tag">{t}</span>' if t else ""
            body += f'<div class="row"><div class="pic">{art(k, DEEP, ORANGE)}</div><div class="txt"><h3>{n}{tag}</h3><p>{d}</p></div>{price(p)}</div>'
        body += "</section>"
    return css, body

font_css = faces()
for name, fn in [("1-olive-premium", style_a), ("2-fresh-cards", style_b), ("3-street", style_c)]:
    css, body = fn()
    (OUT / f"{name}.html").write_text(f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>أونو فرايز · المنيو</title><style>{font_css}{BASE}{css}</style></head><body><main>{body}{FOOT}</main></body></html>')
