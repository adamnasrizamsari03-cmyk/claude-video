# One-time generator for Imran's scene files (compositions/*.html). Edit the HTML directly afterwards.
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

# ---------- A: intro (0 - 18.0) ----------
scene("intro", 18.0, """
    .tag { top: 70px; right: 150px; padding: 12px 30px; font-size: 34px; }
    .title { position: absolute; top: 300px; left: 0; right: 0; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 150px; }
    .title .hl { bottom: 26px; height: 56px; }
    .sub { position: absolute; top: 520px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 46px; color: #1f5f4a; }
    .core { position: absolute; left: 820px; top: 430px; width: 280px; height: 280px; border-radius: 50%; background: #1f5f4a; border: 6px solid #1f1b16; color: #fff; font-family: "Reem Kufi"; font-weight: 700; font-size: 62px; line-height: 268px; text-align: center; box-shadow: 10px 12px 0 rgba(0,0,0,0.2); }
    .ext-lbl { position: absolute; top: 250px; left: 0; right: 0; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 72px; }
    .ext-lbl .hl { bottom: 12px; height: 36px; }
    .ext { width: 440px; padding: 18px 0; font-size: 46px; }
    .rays { position: absolute; inset: 0; width: 100%; height: 100%; }
""" + LINE_CSS, """
      <div id="in-tag" class="stk tag">عمران · العضو الثاني</div>
      <div id="in-title" class="title"><span class="mk"><span id="in-hl" class="hl"></span>تحديات الدعوة</span></div>
      <div id="in-sub" class="sub">المشاكل الداخلية للداعية</div>
      <div id="in-ext" data-layout-allow-overlap>
        <svg class="rays" viewBox="0 0 1920 1080">
          <line id="in-r1" class="ln" pathLength="100" x1="1460" y1="420" x2="1110" y2="540" />
          <line id="in-r2" class="ln" pathLength="100" x1="1460" y1="760" x2="1110" y2="620" />
          <line id="in-r3" class="ln" pathLength="100" x1="460" y1="420" x2="810" y2="540" />
          <line id="in-r4" class="ln" pathLength="100" x1="460" y1="760" x2="810" y2="620" />
        </svg>
        <div id="in-elbl" class="ext-lbl"><span class="mk"><span id="in-hl2" class="hl"></span>العوامل الخارجية</span></div>
        <div id="in-core" class="core">الداعية</div>
        <div id="in-e1" class="stk ext" style="left:1240px;top:360px">الخوارزميات</div>
        <div id="in-e2" class="stk ext" style="left:1240px;top:700px">الانتقاد</div>
        <div id="in-e3" class="stk ext" style="left:240px;top:360px">انتقاد المجتمع</div>
        <div id="in-e4" class="stk ext" style="left:240px;top:700px">الواقع المحيط</div>
      </div>""",
    pop("#in-tag", 0.3, -2)
    + rise("#in-title", 0.6, 0.7) + hl("#in-hl", 7.0) + rise("#in-sub", 1.4)
    + '    tl.to(["#in-title", "#in-sub"], { opacity: 0, y: -30, duration: 0.4 }, 10.2);\n'
    + rise("#in-elbl", 10.6) + hl("#in-hl2", 11.2)
    + pop("#in-core", 10.8)
    + draw("#in-r1", 12.6, 0.4) + pop("#in-e1", 12.7, -2)
    + draw("#in-r2", 14.0, 0.4) + pop("#in-e2", 14.1, 2)
    + draw("#in-r3", 15.2, 0.4) + pop("#in-e3", 15.3, 2)
    + draw("#in-r4", 16.8, 0.4) + pop("#in-e4", 16.9, -2)
)

# ---------- B: inner problems (18.0 - 31.2) ----------
scene("dakhil", 13.2, """
    .heart { position: absolute; left: 700px; top: 290px; width: 520px; height: 470px; transform-origin: 50% 100%; }
    .heart svg { position: absolute; inset: 0; width: 100%; height: 100%; overflow: visible; }
    .heart-t { position: absolute; left: 0; right: 0; top: 120px; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 60px; line-height: 1.2; color: #fff; }
    .who { position: absolute; top: 790px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 48px; }
    .who .hl { bottom: 8px; height: 30px; }
    .weight { position: absolute; left: 790px; top: 80px; width: 340px; height: 200px; background: #3b3a36; border: 5px solid #1f1b16; border-radius: 30px 30px 14px 14px; color: #ffd43b; font-family: "Reem Kufi"; font-weight: 700; font-size: 62px; line-height: 190px; text-align: center; box-shadow: 10px 12px 0 rgba(0,0,0,0.2); }
    .three { position: absolute; top: 330px; width: 300px; margin-left: -150px; text-align: center; }
    .three b { display: block; width: 220px; height: 220px; margin: 0 auto; border-radius: 50%; background: #1f5f4a; border: 6px solid #1f1b16; color: #fff; font-family: "Reem Kufi"; font-weight: 700; font-size: 130px; line-height: 200px; box-shadow: 8px 10px 0 rgba(0,0,0,0.2); }
    .three span { display: block; margin-top: 18px; font-weight: 800; font-size: 40px; }
    .q3 { position: absolute; top: 120px; left: 0; right: 0; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 80px; }
""", """
      <div id="dk-a" data-layout-allow-overlap data-layout-allow-occlusion>
        <div id="dk-heart" class="heart">
          <svg viewBox="0 0 100 90"><path d="M50 86 C20 64 2 46 2 26 C2 12 13 2 26 2 C37 2 45 9 50 18 C55 9 63 2 74 2 C87 2 98 12 98 26 C98 46 80 64 50 86 Z" fill="#c8553d" stroke="#1f1b16" stroke-width="2.5" /><path d="M50 18 L44 34 L55 46 L46 62 L52 80" fill="none" stroke="#1f1b16" stroke-width="2" /></svg>
          <div class="heart-t">المشاكل<br />الداخلية</div>
        </div>
        <div id="dk-who" class="who">لدى <span class="mk"><span id="dk-hl" class="hl"></span>الدعاة والشباب</span> اليوم</div>
        <div id="dk-weight" class="weight">ثقيل جدًا</div>
      </div>
      <div id="dk-b">
        <div id="dk-q3" class="q3">ثلاث قضايا رئيسية</div>
        <div id="dk-1" class="three" style="left:1460px"><b>١</b><span>الضغط</span></div>
        <div id="dk-2" class="three" style="left:960px"><b>٢</b><span>ضعف الثقة</span></div>
        <div id="dk-3" class="three" style="left:460px"><b>٣</b><span>اضطراب النفس</span></div>
      </div>""",
    pop("#dk-heart", 1.9)
    + rise("#dk-who", 3.9) + hl("#dk-hl", 4.4)
    + '    tl.fromTo("#dk-weight", { opacity: 0, y: -400 }, { opacity: 1, y: 0, duration: 0.45, ease: "power3.in" }, 6.9);\n'
    + '    tl.fromTo("#dk-heart", { scaleY: 1 }, { scaleY: 0.9, duration: 0.18, yoyo: true, repeat: 1, ease: "power2.out" }, 7.35);\n'
    + fade_out("#dk-a", 10.9, 0.4)
    + rise("#dk-q3", 11.1, 0.4)
    + pop("#dk-1", 11.4) + pop("#dk-2", 11.7) + pop("#dk-3", 12.0)
)

# ---------- C: issue 1 pressure (31.2 - 45.0) ----------
scene("daght", 13.8, """
    .batt { position: absolute; left: 240px; top: 330px; width: 300px; height: 470px; border: 8px solid #1f1b16; border-radius: 26px; background: #fffaf0; box-shadow: 10px 12px 0 rgba(0,0,0,0.18); }
    .batt::before { content: ""; position: absolute; top: -40px; left: 95px; width: 95px; height: 32px; background: #1f1b16; border-radius: 8px 8px 0 0; }
    .lvl { position: absolute; left: 14px; right: 14px; bottom: 14px; height: 420px; border-radius: 12px; background: #1f5f4a; transform-origin: 50% 100%; }
    .batt-l { position: absolute; top: 830px; left: 190px; width: 400px; text-align: center; font-weight: 800; font-size: 40px; }
    .load { width: 620px; height: 108px; line-height: 96px; font-size: 46px; }
""", """
      <div id="dg-num" class="ch-num">١</div>
      <div id="dg-title" class="ch-title"><span class="mk"><span id="dg-hl" class="hl"></span>الضغط</span> والإنهاك النفسي</div>
      <div id="dg-batt" class="batt"><div id="dg-lvl" class="lvl"></div></div>
      <div id="dg-bl" class="batt-l">الطاقة النفسية</div>
      <div id="dg-l1" class="stk load" style="left:1000px;top:700px">التوقعات العالية</div>
      <div id="dg-l2" class="stk load" style="left:1000px;top:575px">التعليقات السلبية</div>
      <div id="dg-l3" class="stk load" style="left:1000px;top:450px">تراكم أعباء الحياة</div>""",
    rise("#dg-num", 0.2) + rise("#dg-title", 0.35) + hl("#dg-hl", 1.3)
    + rise("#dg-batt", 1.6) + rise("#dg-bl", 2.0)
    + '    tl.fromTo("#dg-lvl", { scaleY: 1, backgroundColor: "#1f5f4a" }, { scaleY: 0.12, backgroundColor: "#c8553d", duration: 9.5, ease: "power1.in" }, 2.6);\n'
    + ''.join(f'    tl.fromTo("{s}", {{ opacity: 0, y: -500, rotation: 0 }}, {{ opacity: 1, y: 0, rotation: {r}, duration: 0.5, ease: "bounce.out" }}, {t});\n'
              for s, t, r in [("#dg-l1", 5.2, -1), ("#dg-l2", 8.0, 1.5), ("#dg-l3", 10.7, -1.5)])
)

# ---------- D: issue 2 confidence (45.0 - 54.2) ----------
scene("thiqa", 9.2, """
    .spot { position: absolute; left: 380px; top: 0; width: 640px; height: 860px; }
    .spot svg { width: 100%; height: 100%; }
    .mic { position: absolute; left: 640px; top: 430px; width: 120px; height: 380px; }
    .heads { position: absolute; left: 300px; top: 760px; width: 800px; height: 120px; }
    .head { position: absolute; bottom: 0; width: 90px; height: 90px; border-radius: 50%; background: #1f1b16; }
    .reason { width: 640px; padding: 22px 0; font-size: 48px; }
    .bang { position: absolute; left: 1060px; top: 520px; font-family: "Reem Kufi"; font-weight: 700; font-size: 150px; color: #c8553d; }
""", """
      <div id="th-num" class="ch-num">٢</div>
      <div id="th-title" class="ch-title"><span class="mk"><span id="th-hl" class="hl"></span>ضعف الثقة</span> بالنفس</div>
      <div id="th-spot" class="spot" data-layout-ignore><svg viewBox="0 0 640 860"><polygon points="270,0 370,0 600,860 40,860" fill="#ffd43b" opacity="0.35" /></svg></div>
      <svg id="th-mic" class="mic" viewBox="0 0 120 380"><rect x="35" y="0" width="50" height="90" rx="25" fill="#1f1b16" /><line x1="60" y1="90" x2="60" y2="360" stroke="#1f1b16" stroke-width="10" /><line x1="15" y1="370" x2="105" y2="370" stroke="#1f1b16" stroke-width="12" stroke-linecap="round" /></svg>
      <div id="th-heads" class="heads">
        <div class="head" style="left:0"></div><div class="head" style="left:120px"></div><div class="head" style="left:240px"></div><div class="head" style="left:360px"></div><div class="head" style="left:480px"></div><div class="head" style="left:600px"></div><div class="head" style="left:710px"></div>
      </div>
      <div id="th-r1" class="stk reason" style="left:1180px;top:390px">قلة العلم</div>
      <div id="th-r2" class="stk reason" style="left:1180px;top:580px">الخوف من الخطأ<br />أمام الجمهور</div>""",
    rise("#th-num", 0.2) + rise("#th-title", 0.35) + hl("#th-hl", 1.2)
    + '    tl.fromTo("#th-spot", { opacity: 0 }, { opacity: 1, duration: 0.6 }, 1.6);\n'
    + rise("#th-mic", 1.8)
    + pop("#th-r1", 4.2, -2)
    + '    tl.fromTo("#th-heads", { opacity: 0, y: 60 }, { opacity: 1, y: 0, duration: 0.5, ease: "power3.out" }, 6.6);\n'
    + pop("#th-r2", 6.4, 2)
)

# ---------- E: issue 3 emotional turmoil (54.2 - 64.0) ----------
scene("idtirab", 9.8, """
    .headsil { position: absolute; left: 260px; top: 300px; width: 560px; height: 560px; }
    .headsil svg { width: 100%; height: 100%; overflow: visible; }
    .scrib { fill: none; stroke: #c8553d; stroke-width: 6; stroke-linecap: round; stroke-dasharray: 100 120; stroke-dashoffset: 110; }
    .sym { width: 620px; padding: 22px 0; font-size: 46px; }
""", """
      <div id="id-num" class="ch-num">٣</div>
      <div id="id-title" class="ch-title"><span class="mk"><span id="id-hl" class="hl"></span>اضطراب</span> العاطفة والنفس</div>
      <div id="id-head" class="headsil">
        <svg viewBox="0 0 280 280"><path d="M150 20 C220 20 262 70 258 130 C256 160 242 178 238 196 L250 236 L216 238 L212 270 L120 270 L118 236 C60 226 26 186 26 128 C26 66 80 20 150 20 Z" fill="#fffaf0" stroke="#1f1b16" stroke-width="6" />
          <path id="id-scrib" class="scrib" pathLength="100" d="M90 120 C120 60 200 70 190 120 C180 170 100 160 110 110 C120 70 220 100 200 150 C180 200 90 190 80 140 C70 90 160 60 210 100 C240 130 190 190 140 180 C90 170 110 90 170 110 C210 125 180 170 140 150" /></svg>
      </div>
      <div id="id-s1" class="stk sym" style="left:1060px;top:330px">كثرة التفكير</div>
      <div id="id-s2" class="stk sym" style="left:1060px;top:500px">فقدان التركيز</div>
      <div id="id-s3" class="stk sym" style="left:1060px;top:670px">الصراع الداخلي</div>""",
    rise("#id-num", 0.2) + rise("#id-title", 0.35) + hl("#id-hl", 1.2)
    + rise("#id-head", 1.6)
    + pop("#id-s1", 3.9, -2) + draw("#id-scrib", 4.0, 4.5)
    + pop("#id-s2", 5.5, 1.5)
    + pop("#id-s3", 7.6, -1.5)
)

# ---------- F: impact (64.0 - 78.8) ----------
scene("athar", 14.8, """
    .box { width: 560px; padding: 26px 0; font-family: "Reem Kufi"; font-size: 58px; }
    .arrowsvg { position: absolute; inset: 0; width: 100%; height: 100%; }
    .arr { fill: none; stroke: #c8553d; stroke-width: 10; stroke-linecap: round; stroke-dasharray: 100 120; stroke-dashoffset: 110; }
    .eff { position: absolute; top: 470px; width: 700px; height: 330px; padding: 30px 40px; }
    .eff h4 { font-family: "Reem Kufi"; font-weight: 700; font-size: 54px; margin-bottom: 14px; }
    .eff p { font-weight: 800; font-size: 40px; color: #1f5f4a; }
    .eff svg { position: absolute; left: 40px; bottom: 30px; width: 200px; height: 120px; }
    .brk { fill: none; stroke: #1f1b16; stroke-width: 10; stroke-linecap: round; }
""" + LINE_CSS, """
      <svg class="arrowsvg" viewBox="0 0 1920 1080" data-layout-ignore><path id="at-arr" class="arr" pathLength="100" d="M1160 250 L780 250 M820 215 L770 250 L820 285" /></svg>
      <div id="at-b1" class="stk box" style="left:1180px;top:180px">الحالة الداخلية</div>
      <div id="at-b2" class="stk box" style="left:180px;top:180px;background:#1f5f4a;color:#fff">فعالية الدعوة</div>
      <div id="at-e1" class="card eff" style="left:1000px">
        <h4>أسلوب الكلام</h4><p>جامد أو دفاعي</p>
        <svg viewBox="0 0 200 120"><path d="M100 10 L170 35 L160 90 L100 115 L40 90 L30 35 Z" fill="#c8553d" stroke="#1f1b16" stroke-width="6" /></svg>
      </div>
      <div id="at-e2" class="card eff" style="left:220px">
        <h4>الاستمرارية</h4><p>تنقطع في النشر والعمل</p>
        <svg viewBox="0 0 200 120"><line id="at-k1" class="ln" pathLength="100" x1="10" y1="60" x2="85" y2="60" style="stroke-width:10" /><line id="at-k2" class="ln" pathLength="100" x1="115" y1="60" x2="190" y2="60" style="stroke-width:10" /></svg>
      </div>""",
    pop("#at-b1", 0.3, -1)
    + '    tl.to("#at-b1", { y: -16, duration: 3.2, ease: "sine.inOut" }, 0.8);\n'
    + '    tl.to("#at-arr", { strokeDashoffset: 104, duration: 1.2, ease: "none", autoRound: false }, 2.0);\n'
    + draw("#at-arr", 3.8, 0.7) + pop("#at-b2", 4.5, 1)
    + rise("#at-e1", 7.1) + '    tl.fromTo("#at-e1", { rotation: 0 }, { rotation: -1, duration: 0.5 }, 7.1);\n'
    + '    tl.to("#at-e1 svg", { y: -14, rotation: 6, duration: 3, ease: "sine.inOut" }, 7.7);\n'
    + rise("#at-e2", 10.8) + draw("#at-k1", 11.3, 0.4) + draw("#at-k2", 11.6, 0.4)
    + '    tl.to("#at-e2", { y: -16, duration: 2.8, ease: "sine.inOut" }, 12.0);\n'
)

# ---------- G: the message loses its effect (78.8 - 90.6) ----------
scene("risala", 11.8, """
    .t { position: absolute; top: 90px; left: 0; right: 0; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 92px; }
    .t .hl { bottom: 18px; height: 44px; }
    .hrt { position: absolute; left: 230px; top: 360px; width: 330px; height: 300px; }
    .hrt svg { width: 100%; height: 100%; }
    .hrt-l { position: absolute; left: 160px; top: 690px; width: 470px; text-align: center; font-weight: 800; font-size: 44px; }
    .plane { position: absolute; left: 1430px; top: 420px; width: 220px; height: 160px; }
    .trail { fill: none; stroke: #1f1b16; stroke-width: 4; stroke-dasharray: 2 12; }
""", """
      <div id="ri-t" class="t">الرسالة <span class="mk"><span id="ri-hl" class="hl"></span>تفقد أثرها</span></div>
      <div id="ri-hrt" class="hrt"><svg viewBox="0 0 100 90"><path d="M50 86 C20 64 2 46 2 26 C2 12 13 2 26 2 C37 2 45 9 50 18 C55 9 63 2 74 2 C87 2 98 12 98 26 C98 46 80 64 50 86 Z" fill="#fffaf0" stroke="#1f1b16" stroke-width="3" stroke-dasharray="6 5" /></svg></div>
      <div id="ri-hl2w" class="hrt-l">قلوب المدعوين</div>
      <svg id="ri-plane" class="plane" viewBox="0 0 220 160"><polygon points="0,80 220,10 150,150 110,100" fill="#fffaf0" stroke="#1f1b16" stroke-width="6" stroke-linejoin="round" /><line x1="110" y1="100" x2="220" y2="10" stroke="#1f1b16" stroke-width="5" /></svg>""",
    rise("#ri-t", 0.2) + hl("#ri-hl", 1.6)
    + rise("#ri-hrt", 0.6) + rise("#ri-hl2w", 0.9)
    + '    tl.fromTo("#ri-plane", { opacity: 0, x: 120 }, { opacity: 1, x: 0, duration: 0.4 }, 2.2);\n'
    + '    tl.to("#ri-plane", { x: -620, y: -60, rotation: -6, duration: 2.2, ease: "power1.out" }, 2.7);\n'
    + '    tl.to("#ri-plane", { x: -700, y: 220, rotation: -60, opacity: 0.35, duration: 1.4, ease: "power2.in" }, 4.9);\n'
    + '    tl.fromTo("#ri-hrt", { scale: 1 }, { scale: 0.92, duration: 0.6, ease: "power2.out" }, 6.4);\n'
    + '    tl.to("#ri-hrt", { y: -18, rotation: 2, duration: 4.8, ease: "sine.inOut" }, 7.0);\n'
    + '    tl.to("#ri-plane", { y: 190, x: -680, opacity: 0.25, duration: 4.8, ease: "sine.inOut" }, 7.0);\n'
)

# ---------- H: cannot be underestimated + principle (90.6 - 103.9) ----------
scene("mabda", 13.3, """
    .stamp { position: absolute; top: 160px; left: 960px; width: 1100px; margin-left: -550px; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 96px; color: #c8553d; border: 10px solid #c8553d; border-radius: 26px; padding: 6px 0 22px; }
    .stamp-s { position: absolute; top: 400px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 54px; }
    .book { position: absolute; top: 540px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 50px; color: #1f5f4a; }
    .poster { position: absolute; inset: 0; background: #1f5f4a; }
    .poster .q { position: absolute; top: 250px; left: 160px; right: 160px; text-align: center; font-family: "Amiri"; font-weight: 700; font-size: 112px; line-height: 1.55; color: #fffaf0; }
    .poster .q em { font-style: normal; color: #ffd43b; }
""", """
      <div id="mb-stamp" class="stamp">لا يمكن الاستهانة</div>
      <div id="mb-s" class="stamp-s">بالمشاكل الداخلية</div>
      <div id="mb-book" class="book">مبادئ الدعوة وعِبَرها</div>
      <div id="mb-poster" class="poster"><div id="mb-q" class="q">قوة الإبلاغ تبدأ<br />من <em>صفاء الباطن</em></div></div>""",
    '    tl.fromTo("#mb-stamp", { opacity: 0, scale: 2, rotation: -10 }, { opacity: 1, scale: 1, rotation: -3, duration: 0.35, ease: "power4.in" }, 0.3);\n'
    + rise("#mb-s", 0.9)
    + '    tl.to("#mb-stamp", { rotation: 1, scale: 1.04, duration: 7.4, ease: "sine.inOut" }, 1.4);\n'
    + rise("#mb-book", 5.0)
    + '    tl.to("#mb-book", { y: -16, duration: 3.3, ease: "sine.inOut" }, 5.6);\n'
    + '    tl.to(["#mb-stamp", "#mb-s", "#mb-book"], { opacity: 0, duration: 0.3 }, 8.9);\n'
    + '    tl.fromTo("#mb-poster", { opacity: 0 }, { opacity: 1, duration: 0.5 }, 8.9);\n'
    + '    tl.fromTo("#mb-q", { opacity: 0, scale: 0.94 }, { opacity: 1, scale: 1, duration: 0.7, ease: "power3.out" }, 9.1);\n'
    + '    tl.to("#mb-q", { y: -14, duration: 3.4, ease: "none" }, 9.8);\n'
)

# ---------- I: calm heart -> stronger da'wah (103.9 - 114.2) ----------
scene("qalb", 10.3, """
    .heart { position: absolute; left: 760px; top: 140px; width: 400px; height: 360px; }
    .heart svg { position: absolute; inset: 0; width: 100%; height: 100%; }
    .heart-t { position: absolute; left: 0; right: 0; top: 95px; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 54px; line-height: 1.25; color: #fff; }
    .calm { position: absolute; top: 520px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 46px; }
    .q { position: absolute; top: 610px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 42px; color: #1f5f4a; }
    .w { width: 400px; padding: 18px 0; font-family: "Reem Kufi"; font-size: 64px; top: 680px; }
""", """
      <div id="qa-heart" class="heart"><svg viewBox="0 0 100 90"><path d="M50 86 C20 64 2 46 2 26 C2 12 13 2 26 2 C37 2 45 9 50 18 C55 9 63 2 74 2 C87 2 98 12 98 26 C98 46 80 64 50 86 Z" fill="#1f5f4a" stroke="#1f1b16" stroke-width="2.5" /></svg><div class="heart-t">قلب<br />مطمئن</div></div>
      <div id="qa-calm" class="calm">ونفس مستقرة</div>
      <div id="qa-q" class="q">فتكون دعوتنا أكثر:</div>
      <div id="qa-w1" class="stk w" style="left:1300px">حكمة</div>
      <div id="qa-w2" class="stk w" style="left:760px">إقناعًا</div>
      <div id="qa-w3" class="stk w" style="left:220px">ثباتًا</div>""",
    pop("#qa-heart", 0.4)
    + '    tl.to("#qa-heart svg", { scale: 1.05, duration: 0.8, yoyo: true, repeat: 5, ease: "sine.inOut", transformOrigin: "50% 50%" }, 1.2);\n'
    + rise("#qa-calm", 2.5) + rise("#qa-q", 4.3)
    + pop("#qa-w1", 6.6, -2) + pop("#qa-w2", 7.5, 1) + pop("#qa-w3", 8.6, -1)
)

# ---------- J: end card (114.2 - 119.5) ----------
scene("akhir", 5.3, """
    .salam { position: absolute; top: 210px; left: 0; right: 0; text-align: center; font-family: "Amiri"; font-weight: 700; font-size: 74px; color: #1f5f4a; }
    .thanks { position: absolute; top: 360px; left: 0; right: 0; text-align: center; font-family: "Reem Kufi"; font-weight: 700; font-size: 170px; }
    .pass { position: absolute; top: 650px; left: 0; right: 0; text-align: center; font-weight: 800; font-size: 54px; }
    .pass .arrow { display: inline-block; margin-right: 22px; color: #c8553d; }
""", """
      <div id="ak-salam" class="salam">والسلام عليكم ورحمة الله وبركاته</div>
      <div id="ak-thx" class="thanks">شكرًا لكم</div>
      <div id="ak-pass" class="pass">الكلمة للعضو الثالث <span id="ak-arrow" class="arrow">←</span></div>""",
    rise("#ak-salam", 0.15) + rise("#ak-thx", 2.9, 0.5) + rise("#ak-pass", 3.15, 0.4)
    + '    tl.fromTo("#ak-arrow", { x: 0 }, { x: -24, duration: 0.4, yoyo: true, repeat: 1, ease: "sine.inOut" }, 4.1);\n'
)
print("scenes written")
