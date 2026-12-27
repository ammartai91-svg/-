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
 ("الفرايز المحمّلة", "وجبة كاملة بعلبة", [
  ("سموكي رويال فرايز", "بطاطا، جبن شيدر، لحم مدخن، فطر، زيتون وصوص الباربكيو", None, "smoky", ""),
  ("دجاج كرسبي", "قطع كرسبي ومايونيز بالعسل", "5,500", "chicken", ""),
  ("لحم وجبن", "لحم مفروم متبّل وشيدر", "6,000", "beef", "جديد"),
  ("رانش دجاج", "دجاج مشوي وصوص رانش", "5,000", "ranch", ""),
  ("باربكيو", "دجاج، باربكيو وبصل مقرمش", "5,000", "bbq", "")]),
 ("الفرايز", "المقرمش على أصوله", [
  ("فرايز كلاسيك", "بطاطا مقرمشة وملح أونو", "2,000", "plain", ""),
  ("فرايز سبايسي", "خلطة حارة وصوص شطة", "3,000", "spicy", "حار"),
  ("فرايز بالجبن", "صوص شيدر ذائب", "3,500", "cheese", ""),
  ("فرايز بارميزان وثوم", "زبدة ثوم وبارميزان وبقدونس", "4,000", "parm", "")]),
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
        s += f'<path d="M36 36h48l-6 70q-1 6-7 6H49q-6 0-7-6z" fill="{c}"/><rect x="32" y="29" width="56" height="10" rx="4" fill="#fff" stroke="{box}" stroke-width="3"/><path d="M62 29l12-23h14" stroke="{box}" stroke-width="6" fill="none" stroke-linecap="round"/><circle cx="60" cy="72" r="15" fill="#fff"/><text x="60" y="76" text-anchor="middle" font-family="Cairo" font-weight="900" font-size="11" fill="{DEEP}">UNO</text>'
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
    s += f'<path d="M24 58q36 18 72 0l-9 50q-1 6-8 6H41q-7 0-8-6z" fill="{box}"/><text x="60" y="94" text-anchor="middle" font-family="Cairo" font-weight="900" font-size="19" fill="{mark}">UNO</text></svg>'
    return s

BASE = """
*{margin:0;padding:0;box-sizing:border-box;-webkit-tap-highlight-color:transparent}
html{scroll-behavior:smooth}body{font-family:Cairo,sans-serif;background:var(--bg);color:var(--ink);-webkit-font-smoothing:antialiased}
main{max-width:460px;margin:0 auto;padding-bottom:110px}button{font:inherit;border:0;cursor:pointer;color:inherit}
header{text-align:center;padding:26px 16px 16px;background:var(--head);color:var(--headink);border-radius:0 0 34px 34px}
.logo{font-family:var(--display);font-size:54px;line-height:1.2;font-weight:900}header p{font-weight:700;font-size:14px}
nav{position:sticky;top:0;z-index:5;display:flex;gap:8px;justify-content:center;padding:10px 8px;background:var(--bg)}
nav button{background:var(--card);color:var(--cardink);border:var(--line);border-radius:30px;padding:5px 14px;font-size:13px;font-weight:700;transition:.25s}
nav button.on{background:var(--accent);color:var(--accentink)}
section{scroll-margin-top:60px;padding:0 14px}h2{font-family:var(--display);font-size:25px;margin:18px 4px 10px;color:var(--title)}
.card{background:var(--card);color:var(--cardink);border:var(--line);border-radius:26px;box-shadow:var(--shadow);overflow:hidden;margin-bottom:22px}
.js .card{opacity:0;transform:translateY(50px) scale(.95);transition:opacity .55s,transform .55s cubic-bezier(.2,.9,.3,1.2)}.js .card.in{opacity:1;transform:none}
.gal{position:relative;background:var(--photo)}
.track{display:flex;overflow-x:auto;scroll-snap-type:x mandatory;direction:ltr;scrollbar-width:none}.track::-webkit-scrollbar{display:none}
.slide{flex:0 0 100%;aspect-ratio:4/3;scroll-snap-align:start;position:relative;overflow:hidden;display:grid;place-items:center}
.slide.sq{aspect-ratio:1}.logoimg{width:74px;margin:0 auto 4px;border-radius:14px;display:block}
.slide img{width:100%;height:100%;object-fit:cover}.slide svg{height:88%;width:auto}
.slide.s2 svg{transform:scale(1.55) translateY(12%)}.slide.s3 svg{transform:rotate(-9deg) scale(1.12)}
.in .slide>img,.in .slide>.ph{animation:drift 5s ease-in-out infinite alternate}.ph{height:100%;display:grid;place-items:center}
@keyframes drift{to{transform:scale(1.07) translateY(-4px)}}
.slide em{position:absolute;left:10px;bottom:8px;font-style:normal;font-size:10px;font-weight:700;background:#0007;color:#fff;border-radius:20px;padding:0 9px}
.dots{position:absolute;bottom:9px;right:0;left:0;display:flex;gap:5px;justify-content:center;direction:ltr;pointer-events:none}
.dots i{width:7px;height:7px;border-radius:9px;background:var(--cardink);opacity:.28;transition:.3s}.dots i.on{width:22px;opacity:1}
.tag{position:absolute;top:12px;right:12px;background:var(--accent);color:var(--accentink);border-radius:20px;padding:1px 12px;font-size:12px;font-weight:900;z-index:2}
.info{padding:12px 16px 14px}h3{font-family:var(--display);font-size:21px;line-height:1.5}.info p{font-size:13px;line-height:1.8;opacity:.75}
.buy{display:flex;justify-content:space-between;align-items:center;margin-top:8px}.price b{font-size:25px;font-weight:900}.price small{font-size:13px;font-weight:700;margin-inline-start:4px}
.add{background:var(--accent);color:var(--accentink);border-radius:30px;padding:7px 24px;font-weight:900;font-size:15px}.add:active{transform:scale(.9)}
#bar{position:fixed;z-index:6;bottom:14px;left:50%;width:min(430px,calc(100% - 28px));transform:translate(-50%,160%);transition:transform .4s cubic-bezier(.2,.9,.3,1.3);
background:var(--bar);color:var(--barink);border-radius:40px;padding:13px 22px;display:flex;justify-content:space-between;font-weight:900;box-shadow:0 8px 24px #0005}
#bar.on{transform:translate(-50%,0)}#bar.bump{animation:bump .3s}@keyframes bump{50%{transform:translate(-50%,-8px) scale(1.04)}}
dialog{border:0;border-radius:28px 28px 0 0;width:100%;max-width:460px;margin:auto auto 0;padding:20px;max-height:88vh;background:#fff;color:#2b3016}
dialog::backdrop{background:#000a}.line{display:flex;align-items:center;gap:10px;padding:9px 0;border-bottom:1px dashed #0003;font-weight:700}.line span{flex:1}
.line button{width:30px;height:30px;border-radius:50%;background:#FFB066;font-weight:900;font-size:17px}
.total{display:flex;justify-content:space-between;font-size:24px;font-weight:900;margin:14px 0 4px}
.hint{text-align:center;font-size:14px;font-weight:700;background:#FFF0DC;border-radius:14px;padding:8px;margin:10px 0}
.acts{display:flex;gap:10px}.acts button{flex:1;border-radius:30px;padding:9px;font-weight:900;background:#eee}.acts button:first-child{background:#5B6330;color:#fff}
footer{text-align:center;font-size:12px;line-height:2;padding:18px}
@media (prefers-reduced-motion:reduce){.js .card{opacity:1;transform:none;transition:none}.in .slide>img,.in .slide>.ph{animation:none}html{scroll-behavior:auto}}
"""

THEMES = {
 "1-olive-premium": dict(bg=DEEP, ink=CREAM, head=DEEP, headink=ORANGE, card="#444B23", cardink=CREAM, accent=ORANGE, accentink=DEEP,
    title=ORANGE, photo=OLIVE, bar=ORANGE, barink=DEEP, line="1px solid #ffffff1c", shadow="0 12px 26px #0006", display="Lalezar", box=ORANGE, mark=DEEP),
 "2-fresh-cards": dict(bg=CREAM, ink=DEEP, head=ORANGE, headink=DEEP, card="#fff", cardink=DEEP, accent=OLIVE, accentink="#fff",
    title=OLIVE, photo="#FFE6C9", bar=OLIVE, barink="#fff", line="0", shadow="0 10px 24px #5b633025", display="Cairo", box=OLIVE, mark=CREAM),
 "3-street": dict(bg=ORANGE, ink=DEEP, head=ORANGE, headink=DEEP, card=CREAM, cardink=DEEP, accent=OLIVE, accentink=CREAM,
    title=DEEP, photo="#FFDFB8", bar=DEEP, barink=CREAM, line=f"3px solid {DEEP}", shadow=f"6px 6px 0 {DEEP}", display="Lalezar", box=DEEP, mark=ORANGE),
 "4-uno-brand": dict(bg="#165F2C", ink="#fff", head="#165F2C", headink="#fff", card="#104A21", cardink="#fff", accent="#E1AB21", accentink="#123D1C",
    title="#E1AB21", photo="#165F2C", bar="#E1AB21", barink="#123D1C", line="2px solid #E1AB21", shadow="0 12px 26px #0006", display="Cairo", box="#D9261C", mark="#E1AB21"),
}

JS = """
document.documentElement.classList.add('js');
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],fmt=n=>n.toLocaleString('en-US');
const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
$$('.card').forEach(card=>{const t=card.querySelector('.track'),dots=[...card.querySelectorAll('.dots i')];let i=0,timer,held=false;
 t.addEventListener('scroll',()=>{i=Math.round(t.scrollLeft/t.clientWidth);dots.forEach((d,n)=>d.classList.toggle('on',n===i))},{passive:true});
 ['pointerdown','touchstart','wheel'].forEach(e=>t.addEventListener(e,()=>{held=true;clearInterval(timer)},{passive:true}));
 new IntersectionObserver(([e])=>{clearInterval(timer);if(!e.isIntersecting)return;card.classList.add('in');
  if(!held&&!calm)timer=setInterval(()=>t.scrollTo({left:(i+1)%dots.length*t.clientWidth,behavior:'smooth'}),3200)},{threshold:.35}).observe(card)});
const spy=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting)$$('nav button').forEach(b=>b.classList.toggle('on',b.dataset.to===e.target.id))}),{rootMargin:'-30% 0px -65% 0px'});
$$('section').forEach(s=>spy.observe(s));
$$('nav button').forEach(b=>b.onclick=()=>document.getElementById(b.dataset.to).scrollIntoView());
let cart={};
function draw(){const k=Object.keys(cart),n=k.reduce((a,x)=>a+cart[x].q,0),sum=k.reduce((a,x)=>a+cart[x].q*cart[x].p,0);
 $('#bar').classList.toggle('on',n>0);$('#count').textContent='طلبي ('+n+')';$('#sum').textContent=fmt(sum)+' د.ع';$('#total').textContent=fmt(sum)+' د.ع';
 $('#lines').innerHTML=k.map(x=>`<div class="line"><span>${x}</span><button data-n="${x}" data-d="-1">−</button>${cart[x].q}<button data-n="${x}" data-d="1">+</button></div>`).join('');
 if(!n)$('dialog').close()}
function change(n,p,d){cart[n]=cart[n]||{q:0,p};cart[n].q+=d;if(cart[n].q<1)delete cart[n];draw()}
$$('.add').forEach(b=>b.onclick=()=>{change(b.dataset.n,+b.dataset.p,1);const bar=$('#bar');bar.classList.remove('bump');void bar.offsetWidth;bar.classList.add('bump')});
$('#lines').onclick=e=>{const b=e.target.closest('button');if(b)change(b.dataset.n,cart[b.dataset.n].p,+b.dataset.d)};
$('#bar').onclick=()=>$('dialog').showModal();$('#close').onclick=()=>$('dialog').close();$('#clear').onclick=()=>{cart={};draw()};
"""

def uri(f):
    return "data:image/jpeg;base64," + base64.b64encode(f.read_bytes()).decode()

def slides(num, kind, t):
    if kind == "smoky":
        return "".join(f'<div class="slide sq"><img src="{uri(OUT / "photos" / f"smoky-{j}.jpg")}" alt="سموكي رويال فرايز"></div>' for j in (1, 2, 3))
    out = ""
    for j in (1, 2, 3):
        found = [f for e in ("jpg", "jpeg", "png", "webp") if (f := OUT / "photos" / f"{num:02d}-{j}.{e}").exists()]
        if found:
            out += f'<div class="slide"><img src="{uri(found[0])}" alt="" loading="lazy"></div>'
        else:
            out += f'<div class="slide s{j}"><div class="ph">{art(kind, t["box"], t["mark"])}</div><em>مكان صورتك {j}</em></div>'
    return out

font_css = faces()
for name, t in THEMES.items():
    var = ":root{" + ";".join(f"--{k}:{v}" for k, v in t.items() if k not in ("box", "mark")) + "}"
    nav, body, num = "", "", 0
    for s, (title, _, items) in enumerate(SECTIONS):
        nav += f'<button data-to="s{s}"{" class=on" if not s else ""}>{title.replace(" والمشروبات", " ومشروبات")}</button>'
        body += f'<section id="s{s}"><h2>{title}</h2>'
        for n, d, p, k, tag in items:
            num += 1
            badge = f'<span class="tag">{tag}</span>' if tag else ""
            body += (f'<article class="card"><div class="gal">{badge}<div class="track">{slides(num, k, t)}</div><div class="dots"><i class="on"></i><i></i><i></i></div></div>'
                     f'<div class="info"><h3>{n}</h3><p>{d}</p><div class="buy">'
                     + (f'<span class="price"><b>{p}</b><small>د.ع</small></span><button class="add" data-n="{n}" data-p="{p.replace(",", "")}">+ أضف</button>'
                        if p else '<span class="price"><small>السعر ينضاف قريباً</small></span>')
                     + '</div></div></article>')
        body += "</section>"
    (OUT / f"{name}.html").write_text(
        f'<!DOCTYPE html><html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>أونو فرايز · المنيو</title><style>{font_css}{var}{BASE}</style></head>'
        f'<body><main><header><img class="logoimg" src="{uri(OUT / "photos" / "logo.jpg")}" alt="UNO FRIES"><div class="logo">أونو فرايز</div><p>اختار طلبك وإنت بالسرة 🍟</p></header><nav>{nav}</nav>{body}'
        '<footer>أونو فرايز · جامعة المستقبل · محل 5<br>نموذج أولي · الآيتمات والأسعار والرسومات مؤقتة</footer></main>'
        '<button id="bar"><span id="count"></span><span id="sum"></span></button>'
        '<dialog><h3>طلبك</h3><div id="lines"></div><div class="total"><span>المجموع</span><span id="total"></span></div>'
        '<div class="hint">اعرض هاي الشاشة على الكاشير 👆</div><div class="acts"><button id="close">أكمل الاختيار</button><button id="clear">امسح الطلب</button></div></dialog>'
        f'<script>{JS}</script></body></html>')
