"""Generates index.html and compositions/*.html for the sharenting video.
Run: python3 build/build.py   (from the project folder)
Edit copy/timings here, then rebuild. Times in a scene are local to that scene.
"""
import html, os, sys
sys.path.insert(0, os.path.dirname(__file__))
from captions import CAPTIONS

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DUR = 133.9
YEL = "#FFD21F"

# ---------- shared pieces ----------
CSS = """
#root{position:absolute;inset:0;font-family:Inter,sans-serif;overflow:visible}
.L{position:absolute;inset:0}
.a{position:absolute}
.flash{position:absolute;inset:0;background:#fff;opacity:0}
.tag{left:1240px;top:84px;display:flex;align-items:center;gap:12px}
.tag .n{background:#111;color:#FFD21F;font-weight:900;font-size:34px;padding:8px 16px;border-radius:10px;letter-spacing:-.02em}
.tag .t{background:#fff;color:#111;font-weight:700;font-size:28px;padding:12px 20px;border-radius:10px;box-shadow:0 10px 28px rgba(0,0,0,.14)}
.big{left:1240px;width:620px;color:#111;font-weight:900;letter-spacing:-.045em;line-height:.98}
.hl{background:linear-gradient(transparent 56%,#FFD21F 56%,#FFD21F 94%,transparent 94%);padding:0 8px;margin:0 -4px}
.sub{color:#2b2b2b;font-weight:700;font-size:30px;letter-spacing:-.01em;line-height:1.25}
.w,.ch{display:inline-block}
.ch{opacity:0}
.full{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 38%,#262830 0%,#0d0e11 72%)}
.ctr{left:0;right:0;text-align:center;font-weight:900;letter-spacing:-.045em;line-height:1}
.wt{color:#fff}.yl{color:#FFD21F}.dk{color:#111}
.glass{position:absolute;inset:0;backdrop-filter:blur(28px);-webkit-backdrop-filter:blur(28px);background:rgba(246,246,246,.42)}
.pill{display:inline-block;background:#111;color:#FFD21F;font-weight:900;font-size:30px;padding:10px 20px;border-radius:999px;letter-spacing:.06em}
.card{background:#15161b;border-radius:24px;box-shadow:0 30px 70px rgba(0,0,0,.35);color:#fff;overflow:hidden}
.wcard{background:#fff;border-radius:22px;box-shadow:0 18px 50px rgba(0,0,0,.16);color:#111}
.chip{display:inline-block;background:#111;color:#FFD21F;font-weight:900;font-size:40px;padding:14px 26px;border-radius:14px;letter-spacing:-.02em}
.phone{width:290px;height:580px;border-radius:44px;background:#0d0d10;padding:12px;box-shadow:0 30px 70px rgba(0,0,0,.35)}
.scr{position:relative;width:100%;height:100%;border-radius:34px;overflow:hidden;background:#f3f3f5}
"""

JS = """
const tl=gsap.timeline({paused:true});
const $=s=>document.querySelector(s), $$=s=>document.querySelectorAll(s);
function up(s,t,d){tl.fromTo(s,{opacity:0,y:40},{opacity:1,y:0,duration:d||0.55,ease:"expo.out"},t)}
function pop(s,t){tl.fromTo(s,{opacity:0,scale:0.55},{opacity:1,scale:1,duration:0.45,ease:"back.out(1.7)"},t)}
function popR(s,t,r){tl.fromTo(s,{opacity:0,scale:0.6,rotation:r*2.5},{opacity:1,scale:1,rotation:r,duration:0.5,ease:"back.out(1.6)"},t)}
function blurIn(s,t){tl.fromTo(s,{opacity:0,filter:"blur(10px)"},{opacity:1,filter:"blur(0px)",duration:0.22,ease:"power2.out"},t)}
function words(s,t,g){$$(s+" .w").forEach((w,i)=>blurIn(w,t+i*(g||0.08)))}
function slideR(s,t){tl.fromTo(s,{opacity:0,x:90},{opacity:1,x:0,duration:0.6,ease:"expo.out"},t)}
function out(s,t){tl.to(s,{opacity:0,duration:0.25,ease:"power2.in"},t)}
function flash(s,t){tl.set(s,{opacity:0.92},t);tl.to(s,{opacity:0,duration:0.45,ease:"power2.out"},t+0.01)}
function count(s,t,d,a,b,f){const el=$(s),o={v:a};tl.fromTo(o,{v:a},{v:b,duration:d,ease:"power2.out",onUpdate:()=>{el.textContent=f(o.v)}},t)}
function typeOn(s,t,cps){$$(s+" .ch").forEach((c,i)=>tl.set(c,{opacity:1},t+i/cps))}
function blink(s,t0,t1,p){let on=true;for(let t=t0;t<t1;t+=(p||0.4)){tl.set(s,{opacity:on?1:0.15},t);on=!on}}
function grow(s,t,d){tl.fromTo(s,{scaleX:0},{scaleX:1,duration:d||0.35,ease:"power3.out",transformOrigin:"left center"},t)}
const n0=v=>Math.round(v).toLocaleString("en-US");
const kfmt=v=>v>=1000?(v/1000).toFixed(v>=100000?0:1)+"K":Math.round(v)+"";
"""

def W(text, cls=""):
    """Wrap words for per-word reveal; *word* marks a highlighted word."""
    out = []
    for w in text.split(" "):
        if w.startswith("*") and w.endswith("*"):
            out.append(f'<span class="w hl {cls}">{html.escape(w[1:-1])}</span>')
        else:
            out.append(f'<span class="w {cls}">{html.escape(w)}</span>')
    return " ".join(out)

def TYPE(text):
    return "".join(f'<span class="ch">{"&nbsp;" if c==" " else html.escape(c)}</span>' for c in text)

def clip(cid, start, dur, inner, extra=""):
    return f'<div id="{cid}" class="clip L" data-start="{start:.2f}" data-duration="{dur:.2f}" {extra}>{inner}</div>\n'

def scene(name, markup, script):
    return f"""<template>
<style>{CSS}</style>
<div id="root" data-composition-id="{name}" data-width="1920" data-height="1080">
{markup}
</div>
<script>
{JS}
const S='[data-composition-id="{name}"] ';
{script}
window.__timelines["{name}"]=tl;
</script>
</template>
"""

def tag(sid, num, title, dur):
    return clip(f"{sid}-tagc", 0, dur, f'<div id="{sid}-tag" class="a tag"><span class="n">{num}</span><span class="t">{html.escape(title)}</span></div>') + \
           clip(f"{sid}-flc", 0, 0.6, f'<div id="{sid}-fl" class="flash"></div>')

TAGJS = lambda sid: f'flash("#{sid}-fl",0); slideR("#{sid}-tag",0.05);'

# ---------- icons (simple inline SVG) ----------
I = {
 "heart": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="#fff" d="M12 21s-7.5-4.6-9.6-9.2C.9 8.4 3 4.5 6.7 4.5c2.1 0 3.6 1.2 4.3 2.4h2c.7-1.2 2.2-2.4 4.3-2.4 3.7 0 5.8 3.9 4.3 7.3C19.5 16.4 12 21 12 21z"/></svg>',
 "cmt": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="#fff" d="M4 4h16a2 2 0 0 1 2 2v10a2 2 0 0 1-2 2H9l-5 4v-4a2 2 0 0 1-2-2V6a2 2 0 0 1 2-2z"/></svg>',
 "share": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="#fff" d="M14 4l8 7-8 7v-4.2C8.5 13.8 5 15.6 2 20c1-6 4.5-10.6 12-11.6V4z"/></svg>',
 "play": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="#fff" d="M8 5v14l11-7z"/></svg>',
 "cam": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="12" cy="12" r="4.2" fill="none" stroke="#fff" stroke-width="2.2"/><circle cx="17.3" cy="6.7" r="1.3" fill="#fff"/></svg>',
 "ppl": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><circle cx="9" cy="8" r="3.6" fill="#fff"/><circle cx="17" cy="9" r="2.8" fill="#fff"/><path fill="#fff" d="M2 20c0-4 3.2-6.5 7-6.5s7 2.5 7 6.5zM15.5 20c0-2.2-.7-4-2-5.2 3.8-.9 8.5.7 8.5 5.2z"/></svg>',
 "eye": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="none" stroke="#FFD21F" stroke-width="2" d="M1.5 12S5.5 4.5 12 4.5 22.5 12 22.5 12 18.5 19.5 12 19.5 1.5 12 1.5 12z"/><circle cx="12" cy="12" r="3.6" fill="#FFD21F"/></svg>',
 "up": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path fill="#1DB954" d="M12 3l8 9h-5v9H9v-9H4z"/></svg>',
 "check": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><circle cx="12" cy="12" r="12" fill="#FFD21F"/><path d="M6.5 12.5l3.6 3.6 7.4-8" fill="none" stroke="#111" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
 "cake": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><rect x="10" y="30" width="44" height="24" rx="4" fill="#FFD21F"/><rect x="10" y="38" width="44" height="5" fill="#ff7aa2"/><rect x="20" y="18" width="4" height="12" fill="#fff"/><rect x="30" y="18" width="4" height="12" fill="#fff"/><rect x="40" y="18" width="4" height="12" fill="#fff"/><ellipse cx="22" cy="14" rx="2.5" ry="4" fill="#ff9f1c"/><ellipse cx="32" cy="14" rx="2.5" ry="4" fill="#ff9f1c"/><ellipse cx="42" cy="14" rx="2.5" ry="4" fill="#ff9f1c"/></svg>',
 "thermo": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><rect x="26" y="6" width="12" height="38" rx="6" fill="#fff"/><circle cx="32" cy="48" r="10" fill="#ff4d4d"/><rect x="29.5" y="20" width="5" height="26" fill="#ff4d4d"/><path d="M46 14h8M46 22h6M46 30h8" stroke="#fff" stroke-width="3"/></svg>',
 "tear": '<svg viewBox="0 0 64 64" width="{s}" height="{s}"><path d="M32 6C24 20 16 30 16 40a16 16 0 0 0 32 0C48 30 40 20 32 6z" fill="#5ab4ff"/><ellipse cx="26" cy="40" rx="4" ry="7" fill="#bfe3ff"/></svg>',
 "globe": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><circle cx="12" cy="12" r="10" fill="none" stroke="#FFD21F" stroke-width="2"/><path d="M2 12h20M12 2c3 3.2 3 16.8 0 20M12 2c-3 3.2-3 16.8 0 20" fill="none" stroke="#FFD21F" stroke-width="2"/></svg>',
 "warn": '<svg viewBox="0 0 24 24" width="{s}" height="{s}"><path d="M12 2l11 19H1z" fill="#FFD21F"/><rect x="11" y="8" width="2" height="7" fill="#111"/><rect x="11" y="16.5" width="2" height="2" fill="#111"/></svg>',
 "batt": '<svg viewBox="0 0 40 20" width="{s}" height="{h}"><rect x="1" y="1" width="34" height="18" rx="4" fill="none" stroke="#fff" stroke-width="2"/><rect x="36" y="6" width="3" height="8" fill="#fff"/><rect x="4" y="4" width="22" height="12" rx="2" fill="#fff"/></svg>',
}
def ic(name, s, h=None):
    return I[name].replace("{s}", str(s)).replace("{h}", str(h or s))

def write(path, text):
    with open(os.path.join(ROOT, path), "w") as f:
        f.write(text)

SCENES = []  # (id, abs start, duration)

# ======================= INTRO (0 – 12.2) =======================
d = 12.2
m = clip("i-glc", 0, 4.75, f'''<div id="i-gl" class="L"><div class="glass"></div>
  <div class="a ctr" style="top:330px"><span id="i-q" class="pill">QUESTION 2</span></div>
  <div class="a ctr dk" style="top:420px;font-size:150px">{TYPE("Media &")}</div>
  <div class="a ctr dk" style="top:570px;font-size:150px">{TYPE("Sharenting")}<span id="i-cur" style="color:{YEL}">_</span></div>
</div>''')
m += clip("i-bc", 5.6, 6.45, f'''<div id="i-pill" class="a" style="left:1240px;top:250px"><span class="pill">QUESTION 02</span></div>
  <div id="i-big" class="a big" style="top:340px;font-size:108px">{W("How does")}<br>{W("*media*")}<br>{W("influence")}</div>
  <div id="i-sub" class="a sub" style="left:1240px;top:690px;width:560px">parents sharing their children&#39;s lives on social media?</div>''')
js = '''
tl.fromTo("#i-gl",{opacity:0},{opacity:1,duration:0.3},0);
pop("#i-q",0.25); typeOn("#i-gl",0.45,14); blink("#i-cur",0.45,4.4,0.35);
tl.to("#i-gl",{opacity:0,filter:"blur(12px)",duration:0.35,ease:"power2.in"},4.3);
pop("#i-pill",5.65); words("#i-big",6.2,0.25); up("#i-sub",8.2);
out("#i-pill",11.7); out("#i-big",11.7); out("#i-sub",11.7);
'''
write("compositions/intro.html", scene("intro", m, js)); SCENES.append(("intro", 0, d))

# ======================= P1 (12.2 – 30.85) =======================
s0, d = 12.2, 18.65
def app(i, name, bg, icon):
    return f'''<div id="p1-app{i}" class="a" style="left:1250px;top:{250+i*150}px;display:flex;align-items:center;gap:28px">
      <div style="width:118px;height:118px;border-radius:30px;background:{bg};display:flex;align-items:center;justify-content:center;box-shadow:0 14px 30px rgba(0,0,0,.2)">{ic(icon,64)}</div>
      <div class="dk" style="font-weight:900;font-size:64px;letter-spacing:-.04em">{name}</div></div>'''
m = tag("p1", "01", "Platforms make sharing easy", d)
m += clip("p1-appc", 0.9, 4.6, app(0, "TikTok", "#111", "play") + app(1, "Instagram", "linear-gradient(45deg,#f9a825,#e91e63 55%,#7b1fa2)", "cam") + app(2, "Facebook", "#1877F2", "ppl"))
m += clip("p1-phc", 5.45, 5.6, f'''<div id="p1-ph" class="a phone" style="left:1250px;top:190px"><div class="scr">
     <div style="position:absolute;left:0;right:0;top:0;height:330px;background:linear-gradient(160deg,#ffd29a,#ff8fa3 60%,#a78bfa)"></div>
     <div style="position:absolute;left:105px;top:90px;width:56px;height:56px;border-radius:50%;background:#fff8"></div>
     <div style="position:absolute;left:80px;top:150px;width:106px;height:130px;border-radius:50px 50px 10px 10px;background:#fff8"></div>
     <div style="position:absolute;left:22px;top:356px;width:220px;height:14px;border-radius:7px;background:#d9d9de"></div>
     <div style="position:absolute;left:22px;top:384px;width:160px;height:14px;border-radius:7px;background:#d9d9de"></div>
     <div class="dk" style="position:absolute;left:22px;top:430px;font-weight:700;font-size:28px" id="p1-upl">Uploading…</div>
     <div style="position:absolute;left:22px;top:470px;width:222px;height:14px;border-radius:7px;background:#e3e3e8"><div id="p1-bar" style="width:100%;height:100%;border-radius:7px;background:#FFD21F"></div></div>
     <div id="p1-ok" style="position:absolute;left:22px;top:420px;display:flex;gap:10px;align-items:center;font-weight:900;font-size:30px;color:#111;opacity:0">{ic("check",38)} Posted!</div>
   </div></div>
   <div id="p1-taps" class="a big" style="left:1590px;width:300px;top:250px;font-size:92px">{W("A few")}<br>{W("*taps*")}</div>
   <div id="p1-vw" class="a" style="left:1590px;top:520px"><div id="p1-vn" class="dk" style="font-weight:900;font-size:76px;letter-spacing:-.04em">0</div><div class="sub">people saw it</div></div>''')
m += clip("p1-fc", 11.0, 7.55, f'''<div id="p1-f" class="L"><div class="full"></div>
   <div class="a ctr wt" style="top:150px;font-size:110px">{W("Sharing becomes")}</div>
   <div class="a ctr yl" style="top:270px;font-size:110px">{W("a daily habit")}</div>
   <div class="a" style="left:452px;top:440px;width:1016px;display:grid;grid-template-columns:repeat(7,128px);gap:20px">
     {"".join(f'<div class="p1-d" style="height:128px;border-radius:20px;background:#2a2c33;display:flex;align-items:center;justify-content:center;flex-direction:column;color:#777;font-weight:700;font-size:28px"><span>DAY {i+1}</span><span class="p1-cam" style="opacity:0;margin-top:8px">{ic("cam",44)}</span></div>' for i in range(14))}
   </div>
   <div id="p1-pv" class="a ctr wt" style="top:770px;font-size:64px">{W("…but what about their")} <span class="w yl">privacy?</span></div></div>''')
js = TAGJS("p1") + '''
["#p1-app0","#p1-app1","#p1-app2"].forEach((s,i)=>slideR(s,[0.95,1.83,2.45][i]));
out("#p1-appc .a",5.25);
tl.fromTo("#p1-ph",{opacity:0,y:120},{opacity:1,y:0,duration:0.6,ease:"expo.out"},5.5);
words("#p1-taps",5.8,0.15);
grow("#p1-bar",7.2,1.1); tl.to("#p1-upl",{opacity:0,duration:0.1},8.3); pop("#p1-ok",8.35);
up("#p1-vw",9.0); count("#p1-vn",9.0,1.6,0,12480,n0);
out("#p1-ph",10.75); out("#p1-taps",10.75); out("#p1-vw",10.75);
tl.fromTo("#p1-f",{opacity:0},{opacity:1,duration:0.3},11.0);
words("#p1-f .ctr.wt",11.2,0.1); words("#p1-f .ctr.yl",12.0,0.1);
$$(S+".p1-d").forEach((d,i)=>{tl.to(d,{background:"#FFD21F",color:"#111",duration:0.15},12.6+i*0.16); tl.to(d.querySelector(".p1-cam"),{opacity:1,duration:0.15},12.6+i*0.16)});
words("#p1-pv",16.35,0.12);
tl.to("#p1-f",{opacity:0,duration:0.25},18.25);
'''
write("compositions/p1.html", scene("p1", m, js)); SCENES.append(("p1", s0, d))

# ======================= P2 (30.85 – 44.8) =======================
s0, d = 30.85, 13.95
tiles = "".join(f'<div class="p2-t" style="height:120px;border-radius:14px;background:linear-gradient(150deg,{a},{b});display:flex;align-items:center;justify-content:center">{ic("play",44)}</div>'
                for a, b in [("#ff9a8b","#ff6a88"),("#a18cd1","#fbc2eb"),("#84fab0","#8fd3f4"),("#fccb90","#d57eeb"),("#f6d365","#fda085"),("#89f7fe","#66a6ff")])
m = tag("p2", "02", "Viral family content", d)
m += clip("p2-cc", 0.85, 5.5, f'''<div id="p2-card" class="a card" style="left:1235px;top:200px;width:620px;height:560px">
   <div style="position:absolute;left:30px;top:30px;width:560px;display:grid;grid-template-columns:repeat(3,1fr);gap:14px">{tiles}</div>
   <div style="position:absolute;left:36px;top:340px;font-weight:900;letter-spacing:-.045em;line-height:1">
     <div class="yl" style="font-size:100px">Viral</div><div class="wt" style="font-size:66px">family content</div></div>
   <div class="a" style="right:30px;top:300px;background:#FFD21F;color:#111;font-weight:900;font-size:28px;padding:6px 14px;border-radius:999px">#familyvlog</div>
 </div>''')
m += clip("p2-fc", 6.4, 3.85, f'''<div id="p2-f" class="L"><div class="full"></div>
   <div class="a ctr" style="top:210px">{ic("eye",120)}</div>
   <div id="p2-n" class="a ctr yl" style="top:360px;font-size:230px">0</div>
   <div class="a ctr wt" style="top:610px;font-size:80px">views</div>
   <div id="p2-vb" class="a ctr" style="top:730px"><span class="pill" style="background:#FFD21F;color:#111;font-size:40px">GONE VIRAL</span></div></div>''')
m += clip("p2-rc", 10.3, 3.6, f'''<div id="p2-r" class="a big" style="top:250px;font-size:112px">{W("Repeat the")}<br>{W("*success*")}</div>
   <div id="p2-ch" class="a" style="left:1240px;top:520px;display:flex;gap:14px">{"".join(f'<span class="chip p2-c" style="font-size:34px">Part {i}</span>' for i in (2,3,4))}</div>
   <div id="p2-s" class="a sub" style="left:1240px;top:620px;width:560px">similar, or even more eye-catching content</div>''')
js = TAGJS("p2") + '''
tl.fromTo("#p2-card",{opacity:0,scale:0.85},{opacity:1,scale:1,duration:0.55,ease:"expo.out"},0.9);
$$(S+".p2-t").forEach((t,i)=>pop(t,(i<3?1.1:3.6)+(i%3)*0.12));
out("#p2-card",6.05);
tl.fromTo("#p2-f",{opacity:0},{opacity:1,duration:0.25},6.4);
count("#p2-n",6.7,1.0,0,1000000,n0); pop("#p2-vb",7.75);
tl.to("#p2-f",{opacity:0,duration:0.2},10.0);
words("#p2-r",10.35,0.12); $$(S+".p2-c").forEach((c,i)=>pop(c,10.9+i*0.3)); up("#p2-s",11.1);
out("#p2-r",13.6); out("#p2-ch",13.6); out("#p2-s",13.6);
'''
write("compositions/p2.html", scene("p2", m, js)); SCENES.append(("p2", s0, d))

# ======================= P3 (44.8 – 69.87) =======================
s0, d = 44.8, 25.07
def eng(i, icon, color, label, nid):
    return f'''<div id="p3-e{i}" class="a wcard" style="left:1240px;top:{240+i*140}px;width:600px;height:116px;display:flex;align-items:center;padding:0 28px;gap:24px">
     <div style="width:72px;height:72px;border-radius:50%;background:{color};display:flex;align-items:center;justify-content:center">{ic(icon,40)}</div>
     <div style="font-weight:700;font-size:34px;color:#444">{label}</div>
     <div id="{nid}" style="margin-left:auto;font-weight:900;font-size:58px;letter-spacing:-.04em">0</div></div>'''
def bub(i, name, text, col):
    return f'''<div id="p3-b{i}" class="a wcard" style="left:1240px;top:{230+i*130}px;width:600px;height:108px;display:flex;align-items:center;padding:0 22px;gap:18px">
     <div style="width:62px;height:62px;border-radius:50%;background:{col};flex:none"></div>
     <div><div style="font-weight:700;font-size:28px;color:#777">{name}</div><div style="font-weight:900;font-size:30px;letter-spacing:-.02em">{text}</div></div>
     <div style="margin-left:auto">{ic("heart",30).replace('fill="#fff"','fill="#FF3B5C"')}</div></div>'''
def pol(i, icon, label, x):
    return f'''<div id="p3-p{i}" class="a" style="left:{x}px;top:330px;width:360px;height:420px;background:#fff;border-radius:10px;padding:22px;box-shadow:0 30px 60px rgba(0,0,0,.5)">
     <div style="width:316px;height:290px;background:#22242b;border-radius:4px;display:flex;align-items:center;justify-content:center">{ic(icon,150)}</div>
     <div style="text-align:center;margin-top:22px;font-weight:900;font-size:38px;color:#111;letter-spacing:-.03em">{label}</div></div>'''
m = tag("p3", "03", "Engagement", d)
m += clip("p3-ec", 1.6, 6.5, eng(0, "heart", "#FF3B5C", "Likes", "p3-n0") + eng(1, "cmt", "#2D8CFF", "Comments", "p3-n1") + eng(2, "share", "#1DB954", "Shares", "p3-n2") +
          f'<div id="p3-more" class="a big" style="top:690px;font-size:52px">{W("→ more *personal* moments")}</div>')
m += clip("p3-bc", 8.1, 6.6, bub(0, "@aunty.maria", "So adorable!!", "#ffb4a2") + bub(1, "@kev_92", "You guys are amazing parents", "#a0c4ff") + bub(2, "@lina.h", "Post more please!", "#caffbf") +
          f'<div id="p3-pr" class="a big" style="top:630px;font-size:120px"><div style="font-size:56px;letter-spacing:-.02em;margin-bottom:10px">{W("A sense of")}</div>{W("*pride*")}</div>')
m += clip("p3-fc", 15.0, 9.95, f'''<div id="p3-f" class="L"><div class="full"></div>
   <div class="a ctr wt" style="top:150px;font-size:104px">{W("Private moments")}</div>
   {pol(0,"cake","Family events",370)}{pol(1,"thermo","Illnesses",780)}{pol(2,"tear","A child's tears",1190)}
   <div id="p3-on" class="a ctr" style="top:800px;font-size:92px;display:flex;justify-content:center;align-items:center;gap:26px"><span class="wt">…end up</span><span class="yl">ONLINE</span>{ic("globe",86)}</div>
   <div id="p3-fl" class="flash"></div></div>''')
js = TAGJS("p3") + '''
pop("#p3-e0",2.0); count("#p3-n0",2.0,1.6,0,24800,kfmt);
pop("#p3-e1",2.75); count("#p3-n1",2.75,1.6,0,1203,n0);
pop("#p3-e2",3.53); count("#p3-n2",3.53,1.6,0,862,n0);
words("#p3-more",6.0,0.1);
out("#p3-ec .a",7.85);
slideR("#p3-b0",8.3); slideR("#p3-b1",9.4); slideR("#p3-b2",10.5); words("#p3-pr",12.8,0.15);
out("#p3-bc .a",14.45);
tl.fromTo("#p3-f",{opacity:0},{opacity:1,duration:0.3},15.0); words("#p3-f .ctr.wt",15.2,0.15);
popR("#p3-p0",18.05,-6); flash("#p3-fl",18.05);
popR("#p3-p1",20.49,3); flash("#p3-fl",20.49);
popR("#p3-p2",21.57,-3); flash("#p3-fl",21.57);
tl.fromTo("#p3-on",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.4,ease:"expo.out"},22.4);
tl.to("#p3-f",{opacity:0,duration:0.25},24.7);
'''
write("compositions/p3.html", scene("p3", m, js)); SCENES.append(("p3", s0, d))

# ======================= P4 (69.87 – 90.15) =======================
s0, d = 69.87, 20.28
br = lambda st: f'<div class="a p4-br" style="{st};width:90px;height:90px"></div>'
m = tag("p4", "04", "Family influencers", 6.85)
m += clip("p4-pc", 1.85, 5.0, f'''<div id="p4-prof" class="a wcard" style="left:1240px;top:210px;width:600px;height:130px;display:flex;align-items:center;gap:22px;padding:0 26px">
     <div style="width:84px;height:84px;border-radius:50%;background:linear-gradient(45deg,#f9a825,#e91e63,#7b1fa2);flex:none"></div>
     <div><div style="font-weight:900;font-size:34px">@the.family.vlog</div><div style="font-weight:700;font-size:26px;color:#666"><span id="p4-fn">0</span> followers</div></div></div>
   <div id="p4-big" class="a big" style="top:400px;font-size:100px">{W("Family")}<br>{W("*influencers*")}</div>
   <div id="p4-sub" class="a sub" style="left:1240px;top:640px;width:560px">turn daily life into online content</div>''')
m += clip("p4-rc", 6.9, 6.85, f'''<div id="p4-rec" class="L">
   {br("left:60px;top:60px;border-left:7px solid #111;border-top:7px solid #111")}{br("right:60px;top:60px;border-right:7px solid #111;border-top:7px solid #111")}
   {br("left:60px;bottom:60px;border-left:7px solid #111;border-bottom:7px solid #111")}{br("right:60px;bottom:60px;border-right:7px solid #111;border-bottom:7px solid #111")}
   <div class="a" style="left:110px;top:96px;display:flex;align-items:center;gap:14px;font-weight:900;font-size:38px;color:#111"><span id="p4-dot" style="width:26px;height:26px;border-radius:50%;background:#ff2d2d;display:inline-block"></span>REC</div>
   <div id="p4-tc" class="a ctr" style="top:98px;font-weight:700;font-size:36px;color:#111;font-family:'JetBrains Mono',monospace;letter-spacing:0">00:00:00</div>
   <div class="a" style="right:110px;top:100px">{ic("batt",64,32).replace("#fff","#111")}</div>
   <div class="a" style="left:1300px;top:280px;display:flex;flex-direction:column;align-items:flex-start;gap:22px">
     <span id="p4-c0" class="chip">Mealtimes</span><span id="p4-c1" class="chip">Bedtime routines</span><span id="p4-c2" class="chip">Playtime</span></div>
   <div id="p4-aud" class="a sub" style="left:1300px;top:620px;width:520px">…filmed &amp; presented to an audience</div></div>''')
m += clip("p4-fc", 13.8, 6.4, f'''<div id="p4-f" class="L"><div class="full" style="background:#08080a"></div>
   <div id="p4-spot" class="L" style="background:radial-gradient(ellipse 380px 520px at 50% 40%,rgba(255,236,170,.30),rgba(255,236,170,0) 70%)"></div>
   <div id="p4-kid" class="a" style="left:900px;top:300px;width:120px;height:250px">
     <div style="position:absolute;left:30px;top:0;width:60px;height:60px;border-radius:50%;background:#e9e2d0"></div>
     <div style="position:absolute;left:10px;top:70px;width:100px;height:150px;border-radius:50px 50px 16px 16px;background:#e9e2d0"></div></div>
   <div class="a" style="left:760px;top:520px;width:400px;height:50px;border-radius:50%;background:radial-gradient(rgba(255,236,170,.35),rgba(255,236,170,0) 70%)"></div>
   <div id="p4-cb" class="a ctr wt" style="top:120px;font-size:64px">{W("Children become")}</div>
   <div id="p4-pf" class="a ctr yl" style="top:610px;font-size:180px">PERFORMERS</div>
   <div id="p4-nc" class="a ctr wt" style="top:810px;font-size:52px">{W("without ever having a choice")}</div></div>''')
js = TAGJS("p4") + '''
slideR("#p4-prof",1.9); count("#p4-fn",2.2,1.4,0,2100000,v=>(v/1e6).toFixed(1)+"M");
words("#p4-big",2.6,0.2); up("#p4-sub",4.6);
out("#p4-prof",6.6); out("#p4-big",6.6); out("#p4-sub",6.6);
$$(S+".p4-br").forEach(b=>tl.fromTo(b,{opacity:0,scale:1.5},{opacity:1,scale:1,duration:0.4,ease:"expo.out"},6.92));
blink("#p4-dot",6.95,13.7,0.5);
const tc=$("#p4-tc"),o={v:0}; tl.fromTo(o,{v:0},{v:6.8,duration:6.8,ease:"none",onUpdate:()=>{const s=Math.floor(o.v),f=Math.floor((o.v%1)*30);tc.textContent="00:"+String(s).padStart(2,"0")+":"+String(f).padStart(2,"0")}},6.9);
slideR("#p4-c0",7.73); slideR("#p4-c1",9.03); slideR("#p4-c2",9.83); up("#p4-aud",10.6);
tl.to("#p4-rec",{opacity:0,duration:0.25},13.5);
tl.fromTo("#p4-f",{opacity:0},{opacity:1,duration:0.3},13.8);
tl.fromTo("#p4-spot",{opacity:0},{opacity:1,duration:0.6,ease:"power2.inOut"},14.0);
tl.fromTo("#p4-kid",{opacity:0},{opacity:1,duration:0.6},14.3);
words("#p4-cb",15.2,0.12);
tl.fromTo("#p4-pf",{opacity:0,scale:1.4,filter:"blur(12px)"},{opacity:1,scale:1,filter:"blur(0px)",duration:0.4,ease:"expo.out"},17.7);
words("#p4-nc",18.2,0.08);
tl.to("#p4-f",{opacity:0,duration:0.2},20.05);
'''
write("compositions/p4.html", scene("p4", m, js)); SCENES.append(("p4", s0, d))

# ======================= P5 (90.15 – 110.17) =======================
s0, d = 90.15, 20.02
def stat(i, label, nid, init):
    return f'''<div id="p5-s{i}" class="a wcard" style="left:1240px;top:{220+i*140}px;width:600px;height:116px;display:flex;align-items:center;padding:0 28px;gap:20px">
     {ic("up",52)}<div style="font-weight:700;font-size:32px;color:#555">{label}</div>
     <div id="{nid}" style="margin-left:auto;font-weight:900;font-size:56px;letter-spacing:-.04em">{init}</div></div>'''
m = tag("p5", "05", "Followers, sponsors & income", d)
m += clip("p5-sc", 0.9, 7.6, stat(0, "Followers", "p5-n0", "1.2K") + stat(1, "Sponsorships", "p5-n1", "0") + stat(2, "Income", "p5-n2", "RM0") +
          '<div id="p5-ex" class="a" style="left:1240px;top:670px"><span class="pill" style="background:#ff3b3b;color:#fff;font-size:38px">EXCESSIVE EXPOSURE</span></div>')
m += clip("p5-cc", 8.55, 8.5, f'''<div id="p5-card" class="a card" style="left:1235px;top:200px;width:620px;height:600px;padding:40px">
     <div id="p5-h" style="font-weight:900;letter-spacing:-.04em;line-height:1.02"><div class="wt" style="font-size:48px">{W("When a child becomes")}</div><div class="yl" style="font-size:62px">{W("a source of income")}</div></div>
     <div id="p5-r0" style="position:relative;margin-top:60px;font-weight:900;font-size:62px;letter-spacing:-.04em;display:inline-block">Comfort<div id="p5-x0" style="position:absolute;left:-6px;right:-6px;top:34px;height:9px;background:#ff3b3b"></div></div><br>
     <div id="p5-r1" style="position:relative;margin-top:20px;font-weight:900;font-size:62px;letter-spacing:-.04em;display:inline-block">Best interests<div id="p5-x1" style="position:absolute;left:-6px;right:-6px;top:34px;height:9px;background:#ff3b3b"></div></div>
     <div id="p5-pa" style="margin-top:34px"><span class="pill" style="background:#ff3b3b;color:#fff">PUSHED ASIDE</span></div></div>''')
m += clip("p5-fc", 17.2, 2.82, f'''<div id="p5-f" class="L"><div class="full"></div>
   <div class="a ctr wt" style="top:300px;font-size:56px">{W("In pursuit of")}</div>
   <div id="p5-pop" class="a ctr wt" style="top:400px;font-size:170px">Popularity</div>
   <div id="p5-pro" class="a ctr yl" style="top:580px;font-size:170px">&amp; profit</div></div>''')
js = TAGJS("p5") + '''
slideR("#p5-s0",1.0); count("#p5-n0",2.14,1.8,1200,540000,v=>Math.round(v/1000*10)/10>=100?Math.round(v/1000)+"K":(v/1000).toFixed(1)+"K");
slideR("#p5-s1",1.4); count("#p5-n1",3.58,1.4,0,18,v=>Math.round(v)+" deals");
slideR("#p5-s2",1.8); count("#p5-n2",5.08,1.6,0,25000,v=>"RM"+n0(v));
tl.fromTo("#p5-ex",{opacity:0,scale:1.6,rotation:-6},{opacity:1,scale:1,rotation:-3,duration:0.35,ease:"expo.out"},6.0);
out("#p5-sc .a",8.25);
tl.fromTo("#p5-card",{opacity:0,y:60},{opacity:1,y:0,duration:0.6,ease:"expo.out"},8.6);
words("#p5-h",8.7,0.09); up("#p5-r0",10.0); up("#p5-r1",10.3);
grow("#p5-x0",13.9); grow("#p5-x1",15.4);
tl.fromTo("#p5-pa",{opacity:0,scale:1.5},{opacity:1,scale:1,duration:0.3,ease:"expo.out"},16.3);
tl.to(["#p5-r0","#p5-r1"],{opacity:0.3,x:-40,duration:0.4,ease:"power3.out"},16.3);
out("#p5-card",16.8);
tl.fromTo("#p5-f",{opacity:0},{opacity:1,duration:0.25},17.2);
words("#p5-f .ctr.wt",17.3,0.08);
tl.fromTo("#p5-pop",{opacity:0,y:40},{opacity:1,y:0,duration:0.4,ease:"expo.out"},18.15);
tl.fromTo("#p5-pro",{opacity:0,scale:1.35},{opacity:1,scale:1,duration:0.35,ease:"expo.out"},19.0);
'''
write("compositions/p5.html", scene("p5", m, js)); SCENES.append(("p5", s0, d))

# ======================= OUTRO (110.17 – 133.9) =======================
s0, d = 110.17, DUR - 110.17
def chk(i, text):
    return f'<div id="o-k{i}" class="a" style="left:1240px;top:{330+i*110}px;display:flex;align-items:center;gap:22px">{ic("check",66)}<span class="dk" style="font-weight:900;font-size:66px;letter-spacing:-.04em">{text}</span></div>'
m = clip("o-g1c", 0, 2.8, f'''<div id="o-g1" class="L"><div class="glass"></div>
   <div class="a ctr dk" style="top:440px;font-size:150px">{TYPE("In conclusion")}<span id="o-cur" style="color:{YEL}">_</span></div></div>''')
m += clip("o-bc", 2.75, 6.9, f'''<div id="o-big" class="a big" style="top:230px;font-size:100px">{W("Easier")}<br>{W("to share…")}</div>
   <div id="o-sub" class="a sub" style="left:1240px;top:490px;width:560px">…but it also pushes parents to</div>
   <div id="o-ov" class="a big" style="top:560px;font-size:104px"><span class="hl">OVER-</span><br><span class="hl">EXPOSE</span></div>''')
m += clip("o-kc", 9.9, 5.55, f'<div id="o-kt" class="a sub" style="left:1240px;top:260px">Parents should be…</div>' + chk(0, "Wiser") + chk(1, "Responsible") + chk(2, "Privacy first"))
m += clip("o-pc", 15.5, 5.45, f'''<div id="o-ph" class="a phone" style="left:1250px;top:190px"><div class="scr">
     <div class="dk" style="position:absolute;left:22px;top:30px;font-weight:900;font-size:28px">New post</div>
     <div style="position:absolute;left:18px;right:18px;top:80px;height:250px;border-radius:16px;background:linear-gradient(160deg,#ffd29a,#ff8fa3 60%,#a78bfa)"></div>
     <div style="position:absolute;left:22px;top:350px;width:220px;height:14px;border-radius:7px;background:#d9d9de"></div>
     <div style="position:absolute;left:18px;right:18px;bottom:24px;height:64px;border-radius:16px;background:#1877F2;color:#fff;font-weight:900;font-size:30px;display:flex;align-items:center;justify-content:center">Post</div>
     <div id="o-warn" style="position:absolute;left:10px;right:10px;bottom:100px;background:#111;border-radius:20px;padding:20px;color:#fff">
       <div style="display:flex;gap:10px;align-items:center;font-weight:900;font-size:30px">{ic("warn",36)} Wait!</div>
       <div style="font-weight:700;font-size:28px;margin-top:8px;line-height:1.2">Is this safe for my child?</div></div>
   </div></div>
   <div id="o-tb" class="a big" style="left:1590px;width:300px;top:250px;font-size:76px">{W("Think")}<br>{W("before")}<br>{W("you")}<br>{W("*post*")}</div>''')
m += clip("o-g2c", 21.0, d - 21.0, f'''<div id="o-g2" class="L"><div class="glass"></div>
   <div id="o-ty" class="a ctr dk" style="top:340px;font-size:190px">Thank you</div>
   <div id="o-fw" class="a ctr" style="top:560px;font-size:84px"><span class="hl dk">for watching</span></div></div>''')
js = '''
tl.fromTo("#o-g1",{opacity:0},{opacity:1,duration:0.3},0);
typeOn("#o-g1",0.2,13); blink("#o-cur",0.2,2.4,0.35);
tl.to("#o-g1",{opacity:0,filter:"blur(12px)",duration:0.3,ease:"power2.in"},2.45);
words("#o-big",2.9,0.15); up("#o-sub",5.2);
tl.fromTo("#o-ov",{opacity:0,scale:1.3},{opacity:1,scale:1,duration:0.4,ease:"expo.out"},7.1);
out("#o-bc .a",9.4);
up("#o-kt",9.95); slideR("#o-k0",10.6); slideR("#o-k1",11.46); slideR("#o-k2",14.3);
out("#o-kc .a",15.2);
tl.fromTo("#o-ph",{opacity:0,y:120},{opacity:1,y:0,duration:0.6,ease:"expo.out"},15.55);
tl.fromTo("#o-warn",{opacity:0,y:80},{opacity:1,y:0,duration:0.45,ease:"back.out(1.4)"},16.0);
words("#o-tb",17.6,0.22);
out("#o-ph",20.7); out("#o-tb",20.7);
tl.fromTo("#o-g2",{opacity:0},{opacity:1,duration:0.35},21.0);
tl.fromTo("#o-ty",{opacity:0,filter:"blur(14px)"},{opacity:1,filter:"blur(0px)",duration:0.35,ease:"power2.out"},21.25);
tl.fromTo("#o-fw",{opacity:0,y:30},{opacity:1,y:0,duration:0.5,ease:"expo.out"},21.65);
'''
write("compositions/outro.html", scene("outro", m, js)); SCENES.append(("outro", s0, d))

# ======================= CAPTIONS =======================
cm, cj = "", ""
for i, (a, b, t) in enumerate(CAPTIONS):
    b = min(b, DUR - 0.02)
    cm += clip(f"cap{i}", a, b - a, f'<div class="cg"><span id="cap{i}t" class="ct">{html.escape(t)}</span></div>')
    cj += f'tl.fromTo("#cap{i}t",{{opacity:0}},{{opacity:1,duration:0.08}},{a:.2f});\n'
capcss = ".cg{position:absolute;left:0;right:0;bottom:62px;text-align:center}.ct{display:inline-block;background:rgba(0,0,0,.66);color:#fff;font-weight:700;font-size:36px;padding:7px 18px;border-radius:6px;letter-spacing:-.005em}"
write("compositions/captions.html", f"""<template>
<style>#root{{position:absolute;inset:0;font-family:Inter,sans-serif}} .L{{position:absolute;inset:0}} {capcss}</style>
<div id="root" data-composition-id="captions" data-width="1920" data-height="1080">
{cm}</div>
<script>
const tl=gsap.timeline({{paused:true}});
{cj}window.__timelines["captions"]=tl;
</script>
</template>
""")

# ======================= SFX (absolute seconds, file, volume) =======================
SFX = [
 (0.30,"typing",.30),(4.30,"whoosh",.35),(5.65,"pop",.35),(6.70,"click",.35),
 (12.20,"shutter",.55),(13.15,"pop",.32),(14.03,"pop",.32),(14.65,"pop",.32),(17.70,"whoosh-short",.3),(20.55,"ping",.25),(21.20,"pop",.3),(23.20,"whoosh",.35),(28.55,"click",.35),
 (30.85,"shutter",.55),(31.75,"pop",.32),(34.45,"pop",.3),(37.25,"whoosh",.35),(38.55,"impact-bass-1",.25),(41.15,"whoosh-short",.3),(41.75,"pop",.3),(42.05,"pop",.3),(42.35,"pop",.3),
 (44.80,"shutter",.55),(46.80,"pop",.32),(47.55,"pop",.32),(48.33,"pop",.32),(50.80,"click",.3),(53.10,"notification",.22),(54.20,"pop",.3),(55.30,"pop",.3),(57.60,"click",.35),
 (59.80,"whoosh",.35),(62.85,"shutter",.55),(65.29,"shutter",.55),(66.37,"shutter",.55),(67.20,"ping",.25),
 (69.87,"shutter",.55),(71.77,"pop",.32),(76.77,"shutter",.55),(77.60,"pop",.32),(78.90,"pop",.32),(79.70,"pop",.32),(83.67,"whoosh",.35),(87.57,"impact-bass-1",.3),
 (90.15,"shutter",.55),(92.29,"pop",.32),(93.73,"pop",.32),(95.23,"pop",.32),(96.15,"click",.35),(98.75,"whoosh",.35),(104.05,"click",.35),(105.55,"click",.35),(106.45,"whoosh-short",.3),(107.37,"whoosh",.35),(109.17,"impact-bass-1",.28),
 (110.30,"typing",.30),(112.92,"whoosh",.35),(117.27,"ping",.25),(120.77,"pop",.32),(121.63,"pop",.32),(124.47,"pop",.32),(125.67,"whoosh-short",.3),(126.17,"notification",.22),(127.77,"click",.3),(131.17,"whoosh",.35),(131.42,"sparkle",.3),
]
DURS = {"typing":1.5,"whoosh":0.57,"whoosh-short":0.57,"pop":0.72,"click":0.37,"shutter":0.36,"ping":1.32,"notification":2.46,"impact-bass-1":2.12,"sparkle":1.8}
aud = ""
for i, (t, f, v) in enumerate(SFX):
    dd = min(DURS[f], DUR - t - 0.01)
    aud += f'<audio id="sfx{i}" class="clip" src="assets/sfx/{f}.mp3" data-start="{t:.2f}" data-duration="{dd:.2f}" data-track-index="{20 + (i % 2)}" data-volume="{v}"></audio>\n'

# Punch-in camera: (abs time, scale)
PUNCH = [(0,1),(12.2,1.1),(17.7,1),(30.85,1.1),(41.15,1),(44.8,1.1),(52.9,1),(69.87,1.1),(76.77,1),(90.15,1.1),(98.75,1),(112.92,1.1),(120.07,1),(125.67,1.08)]
pj = "".join(f'tl.set("#cam",{{scale:{s}}},{t});\n' for t, s in PUNCH)

hosts = ""
for sid, st, du in SCENES:
    hosts += f'<div id="{sid}" data-composition-id="{sid}" data-composition-src="compositions/{sid}.html" data-start="{st:.2f}" data-duration="{du:.2f}" data-track-index="1" data-track-kind="graphics" data-width="1920" data-height="1080" style="z-index:5"></div>\n'

write("index.html", f"""<!doctype html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1920px;height:1080px;overflow:hidden;background:#000}}
#root{{width:100%;height:100%;position:relative;font-family:Inter,sans-serif}}
#cam{{position:absolute;inset:0;transform-origin:42% 32%;z-index:1}}
#talk{{position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1920" data-height="1080">
<div id="cam"><video id="talk" class="clip" src="assets/talk.mp4" data-start="0" data-duration="{DUR}" data-track-index="0" data-has-audio="true" data-volume="1" playsinline></video></div>
{hosts}<div id="captions" data-composition-id="captions" data-composition-src="compositions/captions.html" data-start="0" data-duration="{DUR}" data-track-index="2" data-track-kind="captions" data-width="1920" data-height="1080" style="z-index:10"></div>
{aud}</div>
<script>
const tl=gsap.timeline({{paused:true}});
{pj}window.__timelines["main"]=tl;
</script>
</body>
</html>
""")
print("built", len(SCENES), "scenes,", len(CAPTIONS), "captions,", len(SFX), "sfx")
