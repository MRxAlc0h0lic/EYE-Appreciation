# -*- coding: utf-8 -*-
"""Builds EYE_Appreciation/: one independent HTML page per member + index.html."""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from letters import PEOPLE, STANDALONE, TIPS, LEADERSHIP

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
SITE = "https://mrxalc0h0lic.github.io/EYE-Appreciation/"
SENDER_AR = "م. يوسف أحمد علي زايد"
SENDER_EN = "Eng. Youssif Ahmed Ali Zayed"
e = html.escape

def ordered_members():
    """Everyone, with leadership first (in LEADERSHIP order), then the rest in list order."""
    rank = {slug: i for i, slug in enumerate(LEADERSHIP)}
    return sorted(PEOPLE + STANDALONE, key=lambda p: rank.get(p["slug"], len(rank)))

# ---------------------------------------------------------------- shared bits
FONT_STACK = "'Cairo','Noto Kufi Arabic','Noto Sans Arabic','Segoe UI','Tahoma','Geeza Pro','Arial',sans-serif"

def font_face(prefix):
    return f"""@font-face{{font-family:'Cairo';src:url('{prefix}assets/fonts/Cairo.ttf') format('truetype');font-weight:200 1000;font-display:swap}}"""

BASE_CSS = """
:root{--navy:#040A1C;--navy2:#0A1A3F;--royal:#1D4ED8;--royal2:#2F6BFF;--cyan:#22E4FF;--cyan2:#7DF3FF;
--white:#fff;--muted:#B8C7EA;--glass:rgba(255,255,255,.06);--glass-b:rgba(125,243,255,.18);--r:22px}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth;-webkit-text-size-adjust:100%}
body{font-family:FONTS;color:var(--white);background:var(--navy);min-height:100vh;min-height:100dvh;line-height:1.9;overflow-x:hidden}
.bg{position:fixed;inset:0;z-index:-2;background:
radial-gradient(1200px 700px at 85% -10%,rgba(47,107,255,.45),transparent 60%),
radial-gradient(900px 600px at -10% 110%,rgba(34,228,255,.18),transparent 60%),
linear-gradient(160deg,#040A1C 0%,#0A1A3F 55%,#061230 100%);background-size:140% 140%;animation:bgShift 22s ease-in-out infinite alternate}
@keyframes bgShift{0%{background-position:0% 0%}100%{background-position:100% 100%}}
.orb{position:fixed;border-radius:50%;filter:blur(60px);opacity:.35;z-index:-1;pointer-events:none}
.orb.a{width:320px;height:320px;background:var(--royal2);top:8%;left:-80px;animation:float 14s ease-in-out infinite}
.orb.b{width:260px;height:260px;background:var(--cyan);bottom:6%;right:-70px;opacity:.22;animation:float 18s ease-in-out infinite reverse}
@keyframes float{50%{transform:translateY(-30px) scale(1.06)}}
#particles{position:fixed;inset:0;z-index:-1;pointer-events:none}
.glass{background:linear-gradient(180deg,rgba(255,255,255,.085),rgba(255,255,255,.03));border:1px solid var(--glass-b);
border-radius:var(--r);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);box-shadow:0 20px 60px rgba(0,0,0,.35),inset 0 1px 0 rgba(255,255,255,.08)}
.brand{display:flex;align-items:center;gap:12px}
.brand .logo{height:40px;width:auto}
.mark{font-weight:900;letter-spacing:.18em;font-size:1.25rem;direction:ltr;background:linear-gradient(90deg,#fff,var(--cyan2));-webkit-background-clip:text;background-clip:text;color:transparent}
.brand small{display:block;color:var(--muted);font-size:.78rem;line-height:1.4}
.btn{--g:linear-gradient(135deg,var(--royal2),var(--cyan));font-family:inherit;cursor:pointer;border:0;border-radius:999px;color:#03122E;
background:var(--g);font-weight:800;font-size:1.05rem;padding:14px 30px;display:inline-flex;flex-direction:column;align-items:center;line-height:1.35;
box-shadow:0 0 0 0 rgba(34,228,255,.55),0 12px 30px rgba(34,228,255,.25);transition:transform .25s,box-shadow .25s;text-decoration:none;min-height:48px}
.btn small{font-size:.72rem;font-weight:700;opacity:.8;direction:ltr;letter-spacing:.04em}
.btn:hover{transform:translateY(-2px);box-shadow:0 0 0 6px rgba(34,228,255,.12),0 16px 38px rgba(34,228,255,.35)}
.btn:focus-visible,a:focus-visible,button:focus-visible{outline:3px solid var(--cyan2);outline-offset:4px}
.btn.ghost{background:transparent;color:var(--white);border:1px solid var(--glass-b)}
.pill{display:inline-block;border:1px solid var(--glass-b);background:rgba(34,228,255,.08);color:var(--cyan2);border-radius:999px;padding:3px 14px;font-size:.8rem;font-weight:700}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
""".replace("FONTS", FONT_STACK)

EYE_SVG = """<svg class="eye" viewBox="0 0 120 120" aria-hidden="true"><defs><linearGradient id="eg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#2F6BFF"/><stop offset="1" stop-color="#22E4FF"/></linearGradient></defs>
<circle class="r1" cx="60" cy="60" r="56" fill="none" stroke="url(#eg)" stroke-width="1.2" stroke-dasharray="4 8" opacity=".6"/>
<circle class="r2" cx="60" cy="60" r="44" fill="none" stroke="url(#eg)" stroke-width="1.5" opacity=".8"/>
<path d="M14 60 Q60 18 106 60 Q60 102 14 60Z" fill="rgba(34,228,255,.06)" stroke="url(#eg)" stroke-width="2.4"/>
<circle cx="60" cy="60" r="15" fill="url(#eg)"/><circle cx="54" cy="54" r="4.5" fill="#fff" opacity=".9"/></svg>"""

ICONS = [
    '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="5"/><circle cx="12" cy="12" r="1.5" fill="currentColor"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2 4 14h7l-1 8 9-12h-7z"/></svg>',
    '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="m12 3 2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.4 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/></svg>',
]

def brand_html(prefix):
    return f"""<div class="brand"><img class="logo" src="{prefix}assets/logo.png" alt="EYE" onerror="this.remove()"><div><span class="mark">EYE</span><small>Egyptian Youth · المصريون الشباب</small></div></div>"""

# ---------------------------------------------------------------- member page
PAGE_CSS = """
.screen{min-height:100vh;min-height:100dvh;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;padding:28px 20px}
.intro .brand{position:absolute;top:22px;inset-inline-start:22px}
.intro .eye{width:118px;height:118px;margin-bottom:18px;filter:drop-shadow(0 0 22px rgba(34,228,255,.45))}
.eye .r1{transform-origin:60px 60px;animation:spin 26s linear infinite}
.eye .r2{transform-origin:60px 60px;animation:pulse 3.2s ease-in-out infinite}
@keyframes spin{to{transform:rotate(360deg)}}@keyframes pulse{50%{transform:scale(1.06);opacity:.4}}
.kicker{color:var(--cyan2);font-weight:700;letter-spacing:.02em;font-size:.95rem}
.name{font-size:clamp(2.4rem,11vw,4.6rem);font-weight:900;line-height:1.25;margin:6px 0 2px;
background:linear-gradient(180deg,#fff 30%,#9FE9FF);-webkit-background-clip:text;background-clip:text;color:transparent;text-shadow:0 0 40px rgba(34,228,255,.18)}
.name-en{direction:ltr;color:var(--muted);letter-spacing:.22em;text-transform:uppercase;font-size:.78rem;font-weight:600}
.intro .pill{margin:16px 0 30px}
#openBtn{animation:glow 2.6s ease-in-out infinite}
@keyframes glow{50%{box-shadow:0 0 0 12px rgba(34,228,255,0),0 12px 40px rgba(34,228,255,.45)}}
.from{margin-top:22px;color:var(--muted);font-size:.88rem}
.intro>*{animation:rise .9s both}.intro>*:nth-child(2){animation-delay:.1s}.intro>*:nth-child(3){animation-delay:.2s}.intro>*:nth-child(4){animation-delay:.3s}
.intro>*:nth-child(5){animation-delay:.4s}.intro>*:nth-child(6){animation-delay:.5s}.intro>*:nth-child(7){animation-delay:.65s}.intro>*:nth-child(8){animation-delay:.8s}
@keyframes rise{from{opacity:0;transform:translateY(18px)}}
.intro.leave{animation:leave .6s forwards}@keyframes leave{to{opacity:0;transform:scale(.96);filter:blur(6px)}}
main{max-width:720px;margin:0 auto;padding:22px 18px 30px}
[hidden]{display:none!important}
@media (max-width:520px){.top .pill{display:none}}
.top{display:flex;justify-content:space-between;align-items:center;margin-bottom:22px}
.card{padding:28px 22px;margin-bottom:20px}
.letter h2{font-size:clamp(1.45rem,5.4vw,2rem);font-weight:900;line-height:1.4;margin:12px 0 14px}
.greet{color:var(--cyan2);font-weight:800;font-size:1.15rem;margin-bottom:6px}
.letter p{font-size:1.06rem;color:#E8EEFF;margin-bottom:14px}
.letter p:last-child{margin-bottom:0}
.sec-h{display:flex;align-items:center;gap:12px;margin-bottom:12px}
.sec-h .ico{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;background:linear-gradient(135deg,var(--royal),var(--cyan));flex:none}
.sec-h .ico svg{width:22px;height:22px;fill:none;stroke:#03122E;stroke-width:2.2;stroke-linecap:round;stroke-linejoin:round}
.sec-h h3{font-size:1.25rem;font-weight:900;line-height:1.3}.sec-h h3 small{display:block;font-size:.72rem;color:var(--muted);direction:ltr;text-align:right;letter-spacing:.08em;font-weight:600}
.exam p{color:#E8EEFF;font-size:1.04rem}
.tips{display:grid;grid-template-columns:1fr;gap:12px;margin-top:18px}
.tip{display:flex;gap:12px;align-items:flex-start;padding:14px;border-radius:16px;background:rgba(34,228,255,.06);border:1px solid rgba(125,243,255,.14)}
.tip svg{width:26px;height:26px;flex:none;fill:none;stroke:var(--cyan);stroke-width:1.9;stroke-linejoin:round;margin-top:3px}
.tip b{display:block;font-size:1.02rem}.tip span{color:var(--muted);font-size:.9rem;line-height:1.6}
.timeline{display:flex;justify-content:space-between;position:relative;margin:10px 0 24px;gap:6px}
.timeline::before{content:"";position:absolute;top:17px;inset-inline:16%;height:2px;background:rgba(125,243,255,.18)}
.timeline::after{content:"";position:absolute;top:17px;inset-inline-start:16%;height:2px;width:0;background:linear-gradient(90deg,var(--cyan),var(--royal2));transition:width 1.8s ease .3s}
.closing.in .timeline::after{width:68%}
.step{flex:1;text-align:center;position:relative;z-index:1}
.dot{width:36px;height:36px;border-radius:50%;margin:0 auto 8px;display:grid;place-items:center;background:var(--navy2);border:2px solid var(--cyan);font-weight:900;font-size:.9rem;color:var(--cyan2)}
.step:nth-child(3) .dot{background:linear-gradient(135deg,var(--royal2),var(--cyan));color:#03122E;box-shadow:0 0 22px rgba(34,228,255,.6)}
.step b{display:block;font-size:.9rem;line-height:1.4}.step span{font-size:.75rem;color:var(--muted)}
.closing{text-align:center}
.closing .big{font-size:clamp(1.2rem,4.8vw,1.55rem);font-weight:800;line-height:1.6}
.sign{text-align:center;padding:34px 22px}
.sign .with{color:var(--muted)}
.sign .who{font-size:clamp(1.5rem,6vw,2rem);font-weight:900;margin-top:4px;background:linear-gradient(90deg,#fff,var(--cyan2));-webkit-background-clip:text;background-clip:text;color:transparent}
.sign .who-en{direction:ltr;color:var(--cyan2);letter-spacing:.06em;font-weight:600;font-size:.95rem}
.sign .line{width:120px;height:2px;margin:16px auto 0;background:linear-gradient(90deg,transparent,var(--cyan),transparent)}
.back{text-align:center;margin:28px 0 10px}
footer{text-align:center;color:var(--muted);font-size:.8rem;padding:18px 0 8px;line-height:1.7}
footer .mark{font-size:1rem}
.reveal{opacity:0;transform:translateY(26px);transition:opacity .8s ease,transform .8s ease}
.reveal.in{opacity:1;transform:none}
#confetti{position:fixed;inset:0;pointer-events:none;z-index:50}
@media (min-width:640px){.card{padding:38px 40px}.tips{grid-template-columns:repeat(3,1fr)}.tip{flex-direction:column}}
@media (prefers-reduced-motion:reduce){.reveal{opacity:1;transform:none}}
"""

PAGE_JS = r"""
(function(){
var reduce=window.matchMedia('(prefers-reduced-motion: reduce)').matches;
/* floating particles */
var pc=document.getElementById('particles'),px=pc.getContext('2d'),P=[],W,H,run=true;
function size(){W=pc.width=innerWidth*devicePixelRatio;H=pc.height=innerHeight*devicePixelRatio}
size();addEventListener('resize',size);
for(var i=0;i<(innerWidth<600?28:46);i++)P.push({x:Math.random(),y:Math.random(),r:Math.random()*1.8+.4,v:Math.random()*.00025+.00008,a:Math.random()*.5+.2});
function tick(){if(!run)return;px.clearRect(0,0,W,H);
P.forEach(function(p){p.y-=p.v;if(p.y<-.02){p.y=1.02;p.x=Math.random()}
px.beginPath();px.arc(p.x*W,p.y*H,p.r*devicePixelRatio,0,7);px.fillStyle='rgba(125,243,255,'+p.a+')';px.fill()});
requestAnimationFrame(tick)}
if(!reduce)tick();
document.addEventListener('visibilitychange',function(){run=!document.hidden;if(run&&!reduce)tick()});
/* confetti */
function confetti(){if(reduce)return;var c=document.getElementById('confetti'),x=c.getContext('2d'),d=devicePixelRatio;
c.width=innerWidth*d;c.height=innerHeight*d;var col=['#22E4FF','#2F6BFF','#FFFFFF','#7DF3FF','#1D4ED8'],bits=[];
for(var i=0;i<120;i++)bits.push({x:c.width/2,y:c.height*.35,vx:(Math.random()-.5)*14*d,vy:(Math.random()*-12-4)*d,w:(Math.random()*6+4)*d,h:(Math.random()*4+3)*d,r:Math.random()*6,vr:(Math.random()-.5)*.3,c:col[i%5]});
var t0=performance.now();(function f(t){var k=(t-t0)/2600;x.clearRect(0,0,c.width,c.height);if(k>1)return;
bits.forEach(function(b){b.vy+=.35*d;b.vx*=.985;b.x+=b.vx;b.y+=b.vy;b.r+=b.vr;x.save();x.globalAlpha=1-k;x.translate(b.x,b.y);x.rotate(b.r);x.fillStyle=b.c;x.fillRect(-b.w/2,-b.h/2,b.w,b.h);x.restore()});
requestAnimationFrame(f)})(t0)}
/* reveal on scroll */
var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(en){if(en.isIntersecting){en.target.classList.add('in');io.unobserve(en.target)}})},{threshold:.15}):null;
function arm(){document.querySelectorAll('.reveal').forEach(function(el){el.classList.remove('in');io?io.observe(el):el.classList.add('in')})}
var intro=document.getElementById('intro'),main=document.getElementById('letter');
document.getElementById('openBtn').addEventListener('click',function(){
intro.classList.add('leave');setTimeout(function(){intro.hidden=true;intro.classList.remove('leave');main.hidden=false;scrollTo(0,0);arm();confetti();
document.getElementById('letterTitle').focus({preventScroll:true})},reduce?0:550)});
document.getElementById('backBtn').addEventListener('click',function(){main.hidden=true;intro.hidden=false;scrollTo(0,0);document.getElementById('openBtn').focus({preventScroll:true})});
})();
"""

def member_page(p):
    first = p["ar"].split()[0]
    hello = f"أهلاً يا {first}،"
    tips = "".join(
        f'<div class="tip">{ICONS[i]}<div><b>{e(t)}</b><span>{e(d)}</span></div></div>'
        for i, (_, t, d) in enumerate(TIPS[p["g"]])
    )
    paras = "".join(f"<p>{e(x)}</p>" for x in p["paras"])
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#040A1C">
<meta name="description" content="رسالة تقدير شخصية من {e(SENDER_AR)} — EYE Egyptian Youth">
<title>رسالة خاصة إلى {e(p['ar'])} | EYE</title>
<style>{font_face('../')}{BASE_CSS}{PAGE_CSS}</style>
</head>
<body>
<div class="bg"></div><div class="orb a"></div><div class="orb b"></div>
<canvas id="particles" aria-hidden="true"></canvas>
<canvas id="confetti" aria-hidden="true"></canvas>

<section id="intro" class="screen intro" aria-labelledby="recipient">
  {brand_html('../')}
  {EYE_SVG}
  <p class="kicker">رسالة شخصية إلى</p>
  <h1 class="name" id="recipient">{e(p['ar'])}</h1>
  <p class="name-en">{e(p['en'])}</p>
  <span class="pill">{e(p['badge'])}</span>
  <button class="btn" id="openBtn" type="button">افتح رسالتك<small>Open Your Message</small></button>
  <p class="from">من {e(SENDER_AR)}</p>
</section>

<main id="letter" hidden>
  <div class="top">{brand_html('../')}<span class="pill">{e(p['badge'])}</span></div>

  <article class="card glass letter reveal" aria-labelledby="letterTitle">
    <span class="pill">رسالة إلى {e(p['ar'])}</span>
    <h2 id="letterTitle" tabindex="-1">{e(p['title'])}</h2>
    <p class="greet">{e(hello)}</p>
    {paras}
  </article>

  <section class="card glass exam reveal" aria-labelledby="examTitle">
    <div class="sec-h"><div class="ico">{ICONS[2]}</div><h3 id="examTitle">وقت الامتحانات<small>EXAMS · YOU'VE GOT THIS</small></h3></div>
    <p>{e(p['exam'])}</p>
    <div class="tips">{tips}</div>
  </section>

  <section class="card glass closing reveal" aria-label="الخطوة الجاية">
    <div class="timeline">
      <div class="step"><div class="dot">✓</div><b>السيشن الأخيرة</b><span>اتجمعنا سوا</span></div>
      <div class="step"><div class="dot">30</div><b>Freeze لمدة شهر</b><span>وقت الامتحانات</span></div>
      <div class="step"><div class="dot">↑</div><b>رجوع أقوى</b><span>طاقة وسيشنز أقوى</span></div>
    </div>
    <p class="big">{e(p['closing'])}</p>
  </section>

  <section class="card glass sign reveal" aria-label="التوقيع">
    <p class="with">مع خالص التقدير،</p>
    <p class="who">{e(SENDER_AR)}</p>
    <p class="who-en">{e(SENDER_EN)}</p>
    <div class="line"></div>
  </section>

  <div class="back"><button class="btn ghost" id="backBtn" type="button">ارجع للبداية<small>Back to the Beginning</small></button></div>

  <footer><span class="mark">EYE</span><br>EYE – Egyptian Youth · المصريون الشباب</footer>
</main>
<script>{PAGE_JS}</script>
</body>
</html>
"""

# ---------------------------------------------------------------- index page
INDEX_CSS = """
.wrap{max-width:1120px;margin:0 auto;padding:24px 18px 40px}
header.top{display:flex;justify-content:space-between;align-items:center;gap:12px;flex-wrap:wrap}
.hero{text-align:center;padding:42px 0 26px}
.hero h1{font-size:clamp(1.9rem,7vw,3rem);font-weight:900;line-height:1.3}
.hero h1 span{background:linear-gradient(90deg,var(--royal2),var(--cyan));-webkit-background-clip:text;background-clip:text;color:transparent}
.hero p{color:var(--muted);max-width:620px;margin:10px auto 0}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;margin:8px 0 22px}
.stat{text-align:center;padding:16px 8px}.stat b{display:block;font-size:1.9rem;font-weight:900;color:var(--cyan2);line-height:1.2}.stat span{color:var(--muted);font-size:.85rem}
.filters{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;margin-bottom:22px}
.chip{font-family:inherit;cursor:pointer;border-radius:999px;padding:8px 18px;border:1px solid var(--glass-b);background:transparent;color:var(--white);font-weight:700;min-height:42px}
.chip[aria-pressed=true]{background:linear-gradient(135deg,var(--royal2),var(--cyan));color:#03122E;border-color:transparent}
.grid{display:grid;grid-template-columns:1fr;gap:16px}
.pc{padding:22px;display:flex;flex-direction:column;gap:10px;position:relative;overflow:hidden;transition:transform .3s,border-color .3s}
.pc:hover{transform:translateY(-4px);border-color:rgba(125,243,255,.45)}
.pc.co{border-color:rgba(34,228,255,.55);box-shadow:0 0 0 1px rgba(34,228,255,.25),0 20px 60px rgba(34,228,255,.12)}
.pc .row{display:flex;align-items:center;gap:14px}
.pc .eye{width:52px;height:52px;flex:none}
.pc h2{font-size:1.3rem;font-weight:900;line-height:1.35}
.pc .en{direction:ltr;text-align:right;color:var(--muted);font-size:.78rem;letter-spacing:.12em;text-transform:uppercase}
.pc .num{position:absolute;top:12px;inset-inline-end:16px;color:rgba(125,243,255,.35);font-weight:900;font-size:.85rem;direction:ltr}
.actions{display:flex;gap:8px;margin-top:4px}
.actions .btn{flex:1;font-size:.95rem;padding:10px 16px}
.actions .copy{flex:none;padding:10px 14px;font-size:.85rem}
.note{text-align:center;color:var(--muted);font-size:.85rem;margin-top:26px}
footer{text-align:center;color:var(--muted);font-size:.8rem;padding:30px 0 0}
#toast{position:fixed;bottom:22px;left:50%;transform:translate(-50%,30px);opacity:0;transition:.3s;padding:10px 20px;border-radius:999px;background:var(--cyan);color:#03122E;font-weight:800;z-index:9}
#toast.on{opacity:1;transform:translate(-50%,0)}
@media (min-width:640px){.grid{grid-template-columns:repeat(2,1fr)}}
@media (min-width:980px){.grid{grid-template-columns:repeat(3,1fr)}}
"""

INDEX_JS = r"""
document.querySelectorAll('.chip').forEach(function(c){c.addEventListener('click',function(){
document.querySelectorAll('.chip').forEach(function(x){x.setAttribute('aria-pressed','false')});c.setAttribute('aria-pressed','true');
var f=c.dataset.f;document.querySelectorAll('.pc').forEach(function(p){p.hidden=!(f==='all'||p.dataset.t.indexOf(f)>-1)})})});
var toast=document.getElementById('toast');
document.querySelectorAll('.copy').forEach(function(b){b.addEventListener('click',function(){
var url=new URL(b.dataset.href,location.href).href;
function ok(){toast.textContent='اتنسخ الرابط ✓';toast.classList.add('on');setTimeout(function(){toast.classList.remove('on')},1800)}
if(navigator.clipboard&&isSecureContext){navigator.clipboard.writeText(url).then(ok,function(){prompt('انسخ الرابط:',url)})}else{prompt('انسخ الرابط:',url)}})});
"""

def index_page():
    everyone = ordered_members()
    special = sum(1 for p in everyone if p["tier"] in ("co", "special"))
    cards = []
    for i, p in enumerate(everyone, 1):
        t = {"co": "co special", "special": "special", "member": "member"}[p["tier"]]
        # Standalone gifts have an English-only name; their card shows the role line instead.
        name = p.get("ar", p["en"])
        name_en = p["en"] if "ar" in p else "Personal gift"
        cards.append(f"""<article class="pc glass {p['tier']}" data-t="{t}">
  <span class="num">{i:02d}</span>
  <div class="row">{EYE_SVG.replace('id="eg"', f'id="eg{i}"').replace('url(#eg)', f'url(#eg{i})')}<div><h2>{e(name)}</h2><p class="en">{e(name_en)}</p></div></div>
  <span class="pill" style="align-self:flex-start">{e(p['badge'])}</span>
  <div class="actions"><a class="btn" href="pages/{p['slug']}.html">افتح الصفحة<small>Open Page</small></a>
  <button class="btn ghost copy" type="button" data-href="pages/{p['slug']}.html" aria-label="نسخ رابط صفحة {e(name)}">نسخ الرابط</button></div>
</article>""")
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="robots" content="noindex, nofollow">
<meta name="theme-color" content="#040A1C">
<title>EYE | حملة التقدير — لوحة المنظم</title>
<style>{font_face('')}{BASE_CSS}{INDEX_CSS}</style>
</head>
<body>
<div class="bg"></div><div class="orb a"></div><div class="orb b"></div>
<div class="wrap">
<header class="top">{brand_html('')}<span class="pill">لوحة المنظم · Organizer</span></header>
<section class="hero">
  <h1>رسائل تقدير <span>EYE</span></h1>
  <p>رسالة شخصية لكل عضو حضر السيشن الأخيرة، من {e(SENDER_AR)}، قبل فترة الـ Freeze الخاصة بامتحانات الجامعة.</p>
</section>
<div class="stats">
  <div class="stat glass"><b>{len(everyone)}</b><span>رسالة شخصية</span></div>
  <div class="stat glass"><b>{special}</b><span>تقدير خاص</span></div>
  <div class="stat glass"><b>30</b><span>يوم Freeze</span></div>
</div>
<div class="filters" role="group" aria-label="تصفية">
  <button class="chip" data-f="all" aria-pressed="true">الكل</button>
  <button class="chip" data-f="special" aria-pressed="false">تقدير خاص</button>
  <button class="chip" data-f="member" aria-pressed="false">الأعضاء</button>
</div>
<div class="grid">
{''.join(cards)}
</div>
<p class="note">الصفحة دي للمنظم بس. ابعت لكل عضو رابط صفحته هو مباشرة.</p>
<footer><span class="mark">EYE</span><br>EYE – Egyptian Youth · المصريون الشباب</footer>
</div>
<div id="toast" role="status" aria-live="polite"></div>
<script>{INDEX_JS}</script>
</body>
</html>
"""

# ---------------------------------------------------------------- README
def readme_page():
    members = ordered_members()
    rows = []
    for i, p in enumerate(members, 1):
        name = f"{p['ar']} · {p['en']}" if "ar" in p else p["en"]
        url = f"{SITE}pages/{p['slug']}.html"
        rows.append(f"| {i} | {name} | {p['badge']} | [{url}]({url}) |")
    table = "\n".join(rows)
    return f"""<!-- Generated by build/generate.py. Edit build/letters.py and rebuild instead of editing this file. -->
# EYE – Operation & Control Appreciation Portal

[![Live site](https://img.shields.io/badge/Live%20site-GitHub%20Pages-2F6BFF?style=for-the-badge&logo=github)]({SITE})

Personal appreciation messages for the members and leadership of **EYE – Egyptian Youth (المصريون الشباب)**, written by {SENDER_EN}. Each member gets their own page. The leadership team is listed first.

**Live site:** [{SITE}]({SITE})

## Team directory

{len(members)} personal pages: {len(PEOPLE)} generated from `build/letters.py`, {len(STANDALONE)} hand-built standalone gifts. Each link opens that person's page directly.

| # | Name | Role | Direct link |
|---|------|------|-------------|
{table}

## Repository structure

```
index.html            Organizer dashboard (all pages, with copy-link buttons)
pages/                One page per person
assets/fonts/         Cairo Arabic font (offline) and its OFL license
build/letters.py      All messages, names, roles and leadership order (edit this)
build/generate.py     Builds pages, index.html and this README
```

## Updating content and rebuilding

1. Edit `build/letters.py`. Each generated member has `ar`, `en`, `g` (`f` or `m`, for gendered Arabic), `badge` (role), `title`, `paras`, `exam` and `closing`.
2. To change leadership order, edit `LEADERSHIP` in `build/letters.py`.
3. From the repository root, run:

   ```bash
   python build/letters.py
   ```

   This regenerates every file in `pages/`, `index.html` and this `README.md`.

The standalone gifts (`pages/fahd.html`, `pages/maryam-sayed.html`) are hand-built. Edit those files directly. Their role on the index card and in this table comes from the `STANDALONE` list in `build/letters.py`.

## Privacy

Every page is marked `noindex`, so search engines will not list them. This README and the dashboard do list every link, so share each person only their own link, privately.
"""


def main():
    os.makedirs(os.path.join(ROOT, "pages"), exist_ok=True)
    # newline="\n": keep LF endings so the output matches the committed files on every OS.
    for p in PEOPLE:
        with open(os.path.join(ROOT, "pages", p["slug"] + ".html"), "w", encoding="utf-8", newline="\n") as f:
            f.write(member_page(p))
    with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(index_page())
    with open(os.path.join(ROOT, "README.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(readme_page())
    print("built", len(PEOPLE), "pages + index + README (standalone gifts:", len(STANDALONE), ")")


if __name__ == "__main__":
    main()
