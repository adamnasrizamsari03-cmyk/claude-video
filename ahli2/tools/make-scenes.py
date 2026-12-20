# One-time generator for the second member's (ahli2) scene files (compositions/*.html). Edit the HTML directly afterwards.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
HEAD = open(os.path.join(HERE, "scene-head.html")).read()

def scene(cid, dur, css, markup, js):
    html = f"""<template>
  <style>
{HEAD}{css}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1920" data-height="1080">
    <div id="{cid}-w" class="wrap clip" data-start="0" data-duration="{dur}">
{markup}
    </div>
  </div>
  <script>
    const tl = gsap.timeline({{ paused: true }});
{js}
    window.__timelines["{cid}"] = tl;
  </script>
</template>
"""
    open(os.path.join(ROOT, "compositions", f"{cid}.html"), "w").write(html)

def pop(sel, t, r=0, extra=""):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, scale: 0.5, rotation: 0 }}, {{ opacity: 1, scale: 1, rotation: {r}, duration: 0.45, ease: "back.out(2)"{extra} }}, {t});\n'

def rise(sel, t, d=0.5):
    return f'    tl.fromTo("{sel}", {{ opacity: 0, y: 40 }}, {{ opacity: 1, y: 0, duration: {d}, ease: "power3.out" }}, {t});\n'

def hl(sel, t):
    return f'    tl.fromTo("{sel}", {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: "power2.inOut" }}, {t});\n'

def draw(sel, t, d=0.5):
    return f'    tl.to("{sel}", {{ strokeDashoffset: 0, duration: {d}, ease: "power2.inOut", autoRound: false }}, {t});\n'

def fade_out(sel, t, d=0.35):
    return f'    tl.to("{sel}", {{ opacity: 0, duration: {d} }}, {t});\n'

LINE_CSS = ".ln { fill: none; stroke: #1f1b16; stroke-width: 5; stroke-dasharray: 100 120; stroke-dashoffset: 110; }\n"

HEART = 'M50 86 C20 64 2 46 2 26 C2 12 13 2 26 2 C37 2 45 9 50 18 C55 9 63 2 74 2 C87 2 98 12 98 26 C98 46 80 64 50 86 Z'
CHAP = """
    .node { position: absolute; width: 360px; margin-left: -180px; padding: 22px 0; font-size: 48px; }
    .node.c { background: #1f5f4a; color: #fff; font-family: "Reem Kufi"; font-size: 60px; }
"""

# ---------- A: intro (0 - 10.3) ----------
scene("intro", 10.3, """
    .tag { top: 70px; right: 150px; padding: 12px 30px; font-size: 34px; }
    .title { position: absolute; top: 230px; left: 0; right: 0; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 130px; }
    .title .hl { bottom: 24px; height: 52px; }
    .sub { position: absolute; top: 450px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 46px; color: #1f5f4a; }
    .st { position: absolute; top: 590px; width: 480px; margin-left: -240px; text-align: center; }
    .st .dot { width: 120px; height: 120px; margin: 0 auto 14px; border-radius: 50%; background: #1f5f4a; border: 5px solid #1f1b16; color: #fff; font-family: "Reem Kufi"; font-weight: 700; font-size: 70px; line-height: 112px; box-shadow: 6px 8px 0 rgba(0,0,0,0.2); }
    .st span { font-weight: 800; font-size: 44px; }
""", """
      <div id="in-tag" class="stk tag">العضو الثاني</div>
      <div id="in-title" class="title"><span class="mk"><span id="in-hl" class="hl"></span>البيئة الصالحة</span> والثبات</div>
      <div id="in-sub" class="sub">مراحل مهمة في حياة الشباب</div>
      <div id="in-s3" class="st" style="left:1240px"><div class="dot">٣</div><span>بناء بيئة صالحة</span></div>
      <div id="in-s4" class="st" style="left:680px"><div class="dot">٤</div><span>الثبات والإيمان</span></div>""",
    pop("#in-tag", 0.3, -2)
    + rise("#in-title", 0.6, 0.7)
    + '    tl.to("#in-title", { y: -12, duration: 2.8, ease: "sine.inOut" }, 1.3);\n'
    + hl("#in-hl", 4.1) + rise("#in-sub", 6.4)
    + pop("#in-s3", 8.0, -2) + pop("#in-s4", 8.7, 2)
    + '    tl.to("#in-sub", { y: -8, duration: 3, ease: "sine.inOut" }, 6.9);\n'
)

# ---------- B: stage 3 (10.3 - 29.2), local = abs - 10.3 ----------
scene("thalith", 18.9, CHAP + LINE_CSS + """
    .lbl { position: absolute; top: 820px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 50px; }
    .lbl .hl { bottom: 8px; height: 34px; }
    .tb { top: 320px; right: 336px; padding: 10px 26px; font-size: 40px; }
    .net { position: absolute; inset: 0; width: 100%; height: 100%; }
""", """
      <div id="th-num" class="ch-num">٣</div>
      <div id="th-title" class="ch-title"><span class="mk"><span id="th-hl" class="hl"></span>بناء بيئة صالحة</span></div>
      <div id="th-sub" class="ch-sub">المرحلة الثالثة</div>
      <div id="th-tb" class="stk tb">للتائبين</div>
      <svg class="net" viewBox="0 0 1920 1080">
        <line id="th-l1" class="ln" pathLength="100" x1="960" y1="640" x2="1440" y2="560" />
        <line id="th-l2" class="ln" pathLength="100" x1="960" y1="640" x2="480" y2="560" />
      </svg>
      <div id="th-c" class="stk node c" style="left:960px;top:590px">الشاب</div>
      <div id="th-f1" class="stk node" style="left:1440px;top:500px">صديق صالح</div>
      <div id="th-f2" class="stk node" style="left:480px;top:500px">صديق صالح</div>
      <div id="th-lbl" class="lbl">يساعدونه على <span class="mk"><span id="th-hl2" class="hl"></span>فعل الخير</span></div>""",
    rise("#th-num", 0.1) + rise("#th-title", 0.3) + rise("#th-sub", 0.7)
    + '    tl.to("#th-num", { y: 12, duration: 3, ease: "sine.inOut" }, 0.9);\n'
    + hl("#th-hl", 3.4) + pop("#th-tb", 5.6, -3)
    + pop("#th-c", 9.6)
    + draw("#th-l1", 11.0, 0.4) + pop("#th-f1", 11.2, 2)
    + draw("#th-l2", 12.9, 0.4) + pop("#th-f2", 13.1, -2)
    + rise("#th-lbl", 13.9) + hl("#th-hl2", 16.1)
    + '    tl.to(["#th-f1", "#th-f2"], { y: -14, duration: 2.6, ease: "sine.inOut" }, 16.4);\n'
)

# ---------- C: stage 4 (29.2 - 49.3), local = abs - 29.2 ----------
scene("rabi", 20.1, """
    .ico { position: absolute; top: 390px; width: 300px; margin-left: -150px; text-align: center; }
    .ico svg { width: 260px; height: 260px; }
    .ico div { font-family: "Reem Kufi"; font-weight: 700; font-size: 64px; }
    .note { position: absolute; left: 330px; right: 330px; top: 380px; padding: 40px 70px; }
    .note h3 { font-family: "Reem Kufi"; font-weight: 700; font-size: 58px; margin-bottom: 18px; }
    .row { display: flex; align-items: center; gap: 30px; height: 130px; border-top: 3px dashed #c9bfa8; font-weight: 800; font-size: 56px; }
    .box { width: 84px; height: 84px; border: 5px solid #1f1b16; flex: none; position: relative; }
    .box svg { position: absolute; inset: -8px; width: 100px; height: 100px; overflow: visible; }
    .box path { fill: none; stroke: #1f5f4a; stroke-width: 12; stroke-linecap: round; stroke-dasharray: 100 120; stroke-dashoffset: 110; }
""", """
      <div id="rb-num" class="ch-num">٤</div>
      <div id="rb-title" class="ch-title"><span class="mk"><span id="rb-hl" class="hl"></span>معززات الثبات</span></div>
      <div id="rb-sub" class="ch-sub">المرحلة الرابعة · ومقويات الإيمان</div>
      <div id="rb-sh" class="ico" style="left:1220px"><svg viewBox="0 0 100 110"><path d="M50 4 L92 20 L92 52 C92 80 72 98 50 106 C28 98 8 80 8 52 L8 20 Z" fill="#1f5f4a" stroke="#1f1b16" stroke-width="5" /><path d="M30 56 L45 71 L72 40" fill="none" stroke="#fffaf0" stroke-width="9" stroke-linecap="round" /></svg><div>الثبات</div></div>
      <div id="rb-ht" class="ico" style="left:700px"><svg viewBox="0 0 100 90"><path d="M50 86 C20 64 2 46 2 26 C2 12 13 2 26 2 C37 2 45 9 50 18 C55 9 63 2 74 2 C87 2 98 12 98 26 C98 46 80 64 50 86 Z" fill="#c8553d" stroke="#1f1b16" stroke-width="4" /></svg><div>الإيمان</div></div>
      <div id="rb-note" class="card note">
        <h3>يجب على الشباب:</h3>
        <div id="rb-r1" class="row"><div class="box"><svg viewBox="0 0 100 100"><path id="rb-t1" pathLength="100" d="M20 55 L42 78 L84 22" /></svg></div>المحافظة على الصلاة</div>
        <div id="rb-r2" class="row"><div class="box"><svg viewBox="0 0 100 100"><path id="rb-t2" pathLength="100" d="M20 55 L42 78 L84 22" /></svg></div>تلاوة القرآن</div>
      </div>""",
    rise("#rb-num", 0.1) + rise("#rb-title", 0.3) + rise("#rb-sub", 0.7)
    + '    tl.to("#rb-num", { y: 12, duration: 3, ease: "sine.inOut" }, 0.9);\n'
    + hl("#rb-hl", 4.3)
    + '    tl.to("#rb-title", { y: -8, duration: 6, ease: "sine.inOut" }, 4.9);\n'
    + pop("#rb-sh", 4.5, -3) + pop("#rb-ht", 7.9, 3)
    + '    tl.to("#rb-ht svg", { scale: 1.08, duration: 0.6, yoyo: true, repeat: 1, ease: "sine.inOut", transformOrigin: "50% 50%" }, 9.9);\n'
    + '    tl.to("#rb-sh", { y: -12, duration: 2.6, ease: "sine.inOut" }, 5.1);\n'
    + '    tl.to(["#rb-sh", "#rb-ht"], { opacity: 0, duration: 0.35 }, 10.8);\n'
    + '    tl.fromTo("#rb-note", { opacity: 0, y: 60, rotation: 0 }, { opacity: 1, y: 0, rotation: -1, duration: 0.6, ease: "back.out(1.6)" }, 11.2);\n'
    + rise("#rb-r1", 12.6, 0.4) + draw("#rb-t1", 15.1, 0.35)
    + rise("#rb-r2", 15.7, 0.4) + draw("#rb-t2", 17.9, 0.35)
    + '    tl.to("#rb-note", { y: -12, duration: 2.0, ease: "sine.inOut" }, 18.1);\n'
)

# ---------- D: stability + support (49.3 - 60.0), local = abs - 49.3 ----------
scene("daam", 10.7, """
    .blk { top: 300px; width: 560px; padding: 50px 0; font-family: "Reem Kufi"; font-size: 76px; margin-left: -280px; }
    .plus { position: absolute; top: 330px; left: 930px; font-family: "Reem Kufi"; font-weight: 700; font-size: 110px; color: #c8553d; }
    .res { position: absolute; top: 660px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 64px; }
    .res .hl { bottom: 10px; height: 40px; }
""", """
      <div id="da-b1" class="stk blk" style="left:1400px">الثبات</div>
      <div id="da-plus" class="plus">+</div>
      <div id="da-b2" class="stk blk" style="left:520px">الدعم الاجتماعي</div>
      <div id="da-res" class="res"><span class="mk"><span id="da-hl" class="hl"></span>مهمّان</span> في حياة الشباب</div>""",
    pop("#da-b1", 0.9, -2) + pop("#da-plus", 2.2) + pop("#da-b2", 2.8, 2)
    + '    tl.to(["#da-b1", "#da-b2"], { y: -14, duration: 3.6, ease: "sine.inOut" }, 3.4);\n'
    + rise("#da-res", 7.4) + hl("#da-hl", 7.9)
    + '    tl.to("#da-res", { y: -10, duration: 2.2, ease: "sine.inOut" }, 8.4);\n'
)

# ---------- E: Ansar and Muhajirun (60.0 - 76.3), local = abs - 60.0 ----------
scene("ansar", 16.3, LINE_CSS + """
    .head { position: absolute; top: 70px; left: 0; right: 0; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 72px; }
    .grp { top: 210px; width: 460px; margin-left: -230px; padding: 30px 0; font-family: "Reem Kufi"; font-size: 66px; }
    .grp small { display: block; font-family: "Cairo"; font-size: 34px; color: #1f5f4a; }
    .heart { position: absolute; left: 900px; top: 230px; width: 120px; height: 110px; }
    .heart svg { width: 100%; height: 100%; overflow: visible; }
    .city { position: absolute; top: 410px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 44px; color: #1f5f4a; }
    .les { position: absolute; top: 540px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 46px; }
    .w { top: 640px; width: 460px; margin-left: -230px; padding: 22px 0; font-family: "Reem Kufi"; font-size: 58px; }
""", """
      <div id="an-head" class="head">من سيرة الهجرة</div>
      <div id="an-g1" class="stk grp" style="left:1440px">الأنصار<small>أهل المدينة</small></div>
      <div id="an-g2" class="stk grp" style="left:480px">المهاجرون<small>من مكة</small></div>
      <div id="an-heart" class="heart"><svg viewBox="0 0 100 90"><path d="%s" fill="#c8553d" stroke="#1f1b16" stroke-width="3" /></svg></div>
      <div id="an-city" class="city">في المدينة</div>
      <div id="an-les" class="les">نتعلم من ذلك أهمية:</div>
      <div id="an-w1" class="stk w" style="left:1440px">المساعدة</div>
      <div id="an-w2" class="stk w" style="left:960px">المحبة</div>
      <div id="an-w3" class="stk w" style="left:480px">الصداقات الصالحة</div>""" % HEART,
    rise("#an-head", 0.2)
    + '    tl.to("#an-head", { y: -10, duration: 2.6, ease: "sine.inOut" }, 0.8);\n'
    + pop("#an-g1", 3.2, -2) + pop("#an-g2", 4.0, 2)
    + pop("#an-heart", 4.6)
    + '    tl.to("#an-heart svg", { scale: 1.15, duration: 0.5, yoyo: true, repeat: 3, ease: "sine.inOut", transformOrigin: "50% 50%" }, 5.2);\n'
    + rise("#an-city", 5.2) + rise("#an-les", 6.5)
    + pop("#an-w1", 11.0, -2) + pop("#an-w2", 12.3, 1) + pop("#an-w3", 14.5, -1)
    + '    tl.to(["#an-g1", "#an-g2"], { y: -10, duration: 4, ease: "sine.inOut" }, 7.2);\n'
)

# ---------- F: closing poster (76.3 - 85.9), local = abs - 76.3 ----------
scene("khitam", 9.6, """
    .poster { position: absolute; inset: 0; background: #1f5f4a; }
    .kick { position: absolute; top: 200px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 48px; color: #d7e6dc; }
    .q { position: absolute; top: 320px; left: 160px; right: 160px; text-align: center; font-family: "Amiri"; font-weight: 700; font-size: 116px; line-height: 1.55; color: #fffaf0; }
    .q em { font-style: normal; color: #ffd43b; }
""", """
      <div id="kh-bg" class="poster"></div>
      <div id="kh-k" class="kick">في الختام نتعلم</div>
      <div id="kh-q" class="q">أن التغيير يحتاج<br />إلى <em id="kh-em">صبر ودعم</em></div>""",
    '    tl.fromTo("#kh-bg", { opacity: 0 }, { opacity: 1, duration: 0.4 }, 0.05);\n'
    + rise("#kh-k", 0.3)
    + '    tl.fromTo("#kh-q", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.7, ease: "power3.out" }, 3.0);\n'
    + '    tl.fromTo("#kh-em", { opacity: 0.25 }, { opacity: 1, duration: 0.4 }, 7.5);\n'
    + '    tl.to("#kh-q", { y: -14, duration: 5.8, ease: "none" }, 3.7);\n'
    + '    tl.to("#kh-k", { y: -8, duration: 2.6, ease: "sine.inOut" }, 0.8);\n'
)

# ---------- G: end card (85.9 - 91.9), local = abs - 85.9 ----------
scene("akhir", 6.0, """
    .thanks { position: absolute; top: 200px; left: 0; right: 0; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 170px; }
    .pass { position: absolute; top: 490px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 54px; }
    .pass .arrow { display: inline-block; margin-right: 22px; color: #c8553d; }
    .salam { position: absolute; top: 640px; left: 0; right: 0; text-align: center; font-family: "Amiri"; font-weight: 700; font-size: 70px; color: #1f5f4a; }
""", """
      <div id="ak-thx" class="thanks">شكرًا لكم</div>
      <div id="ak-pass" class="pass">الكلمة للعضو الثالث <span id="ak-arrow" class="arrow">←</span></div>
      <div id="ak-salam" class="salam">والسلام عليكم ورحمة الله وبركاته</div>""",
    rise("#ak-thx", 0.15, 0.5) + rise("#ak-pass", 0.8, 0.4) + rise("#ak-salam", 1.9, 0.5)
    + '    tl.fromTo("#ak-arrow", { x: 0 }, { x: -24, duration: 0.4, yoyo: true, repeat: 1, ease: "sine.inOut" }, 1.3);\n'
    + '    tl.to("#ak-thx", { y: -10, duration: 3, ease: "sine.inOut" }, 2.4);\n'
)
print("scenes written")
