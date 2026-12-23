let tl,DUR;
function init(D){
 const fx={211:'Daily',212:'Dimsum',182:'Lalamove',194:'Klang',293:'Threads',291:'TikTok',278:'WhatsApp',167:'Spine',185:'Spine',166:'The',184:'The',214:'dipermudahkan',338:'dan',341:'beberapa',343:'dan',347:'daripada',392:'Okay',394:'so',400:'Terima',404:'kerana',215:'Tak'};
 D.words=D.words.reduce((a,w)=>{w={...w,t:fx[w.i]||w.t};if(/^-/.test(w.t)&&a.length){const p=a.at(-1);p.t+=w.t;p.e=w.e;D.al=(D.al||{});D.al[w.i]=w}else a.push(w);return a},[]);
 const W={};D.words.forEach(w=>W[w.i]=w);Object.assign(W,D.al);const T=i=>W[i].s,E=i=>W[i].e;DUR=D.frames/30;const XE=T(154);
 const B=document.getElementById('back'),F=document.getElementById('front');tl=gsap.timeline({paused:true});
 let seed=7;const R=()=>(seed=(seed*16807)%2147483647)/2147483647;
 const sc=(p,h,a,b,out=.18)=>{const e=document.createElement('div');e.className='sc';e.innerHTML=h;p.append(e);if(a<=0)e.style.opacity=1;else tl.set(e,{opacity:1},a);tl.to(e,{opacity:0,duration:out,ease:'power2.in'},b-out);tl.set(e,{opacity:0},b);return q=>e.querySelector(q)};
 const slam=(e,t,o={})=>{tl.fromTo(e,{scale:o.from||1.55,opacity:0,filter:'blur(22px)'},{scale:1,opacity:1,filter:'blur(0px)',duration:o.d||.26,ease:'expo.out',immediateRender:true},t);tl.to(e,{scale:1.05,duration:o.hold||1.6,ease:'sine.out'},t+(o.d||.26))};
 const rise=(e,t,y=60,d=.4)=>tl.fromTo(e,{y,opacity:0},{y:0,opacity:1,duration:d,ease:'expo.out',immediateRender:true},t);
 // embers: always there, denser in the oven beat
 for(let i=0;i<30;i++){const e=document.createElement('div');e.className='em';const s=2+R()*5,x=R()*1080,hot=i>=12;Object.assign(e.style,{width:s+'px',height:s+'px',left:x+'px',top:'0px',opacity:0});B.append(e);
  const a=hot?T(134)-.1+R()*.9:0,b=hot?XE:DUR,p=(hot?1.6:6)+R()*(hot?1.4:5),ph=R()*p;e._f=t=>{if(t<a||t>b){e.style.opacity=0;return}const u=((t+ph)%p)/p;e.style.transform=`translate(${Math.sin(u*7+i)*46}px,${1500-u*1500}px)`;e.style.opacity=Math.sin(u*Math.PI)*(hot?.95:.5)*Math.min(1,(t-a)*3+(a?0:1))}}
 // 1 HOOK
 const hE=T(0);let q=sc(B,`<div class=big id=h1 style="top:150px;font-size:200px">DAH BOLEH</div><div class="big red" id=h2 style="top:368px;font-size:470px">ORDER</div>`,0,hE,.12);
 slam(q('#h1'),T(259));slam(q('#h2'),T(262),{from:2.1,hold:.8});
 q=sc(F,`<div class=kick id=k0 style="top:270px;font-size:52px;letter-spacing:.2em">Bila video ni</div><div class="big it" id=k1 style="top:350px;font-size:230px">keluar</div>`,0,T(259)+.02,.08);
 tl.fromTo(q('#k0'),{opacity:.75,y:14},{opacity:1,y:0,duration:.3,ease:'expo.out'},0);slam(q('#k1'),T(255),{from:1.3});tl.fromTo(q('#k1'),{opacity:0},{opacity:1,duration:.1},T(255));
 // 2 MAAF + body scan
 q=sc(B,`<div class=big id=m style="top:300px;font-size:480px">MAAF</div>`,T(9)-.05,T(11)+.1);slam(q('#m'),T(9)-.05,{from:1.4,hold:2.2});
 q=sc(F,`<div id=sl style="position:absolute;left:0;top:0;width:1080px;height:5px;background:linear-gradient(90deg,#ccc1c300,#fffafa,#ccc1c300);box-shadow:0 0 40px 10px #ccc1c3"></div><div id=st style="position:absolute;left:0;top:-260px;width:1080px;height:260px;background:linear-gradient(#ccc1c300,#ccc1c350)"></div>
 <div class=kick id=a1 style="top:648px;left:640px;width:380px;font-size:27px;letter-spacing:.16em">— Rambut</div><div class=kick id=a2 style="top:1560px;left:600px;width:380px;font-size:27px;letter-spacing:.16em">— Kaki</div>`,T(11),T(17)+.25);
 for(const s of['#sl','#st'])tl.fromTo(q(s),{y:600,opacity:0},{y:600,opacity:1,duration:.15},T(11)),tl.to(q(s),{y:1960,duration:E(16)-T(12)-.05,ease:'power2.inOut'},T(12));
 rise(q('#a1'),T(12),0,.2);rise(q('#a2'),T(16)-.05,0,.2);
 // 3 UPDATE
 q=sc(B,`<div class=kick id=u0 style="top:270px;font-size:40px">Hari ni</div><div class="big red" id=u style="top:330px;font-size:390px">UPDATE</div>`,T(24)-.05,T(36));rise(q('#u0'),T(24)-.05);slam(q('#u'),T(30)-.08,{hold:1.4});
 // 4 six new things
 const ic={P:'<path d="M12 84V42l24 14V42l24 14V42l24 14v28zM26 70h8M46 70h8M66 70h8M20 42V14h10v28"/>',T:'<path d="M8 36h78l-10 32H18zM8 36l-4-8M86 36l4-8M28 50h38"/>',S:'<path d="M14 48h66v32H14zM8 48h78M47 48v-8M30 30c-7-8 7-12 0-20M47 28c-7-8 7-12 0-20M64 30c-7-8 7-12 0-20"/>',M:'<path d="M6 34h82v10H6zM16 44v40M78 44v40M16 64h62"/>',F:'<path d="M47 8v78M13 27l68 40M81 27L13 67M37 14l10 10 10-10M37 80l10-10 10 10M14 40l13-5-3-13M80 54l-13 5 3 13"/>',C:'<path d="M22 6h50v80H22zM22 34h50M32 16v9M32 44v16M30 86v5M64 86v5"/>'};
 const it=[['P','PRODUCTION',39],['T','TRAY',45],['S','STEAMER',50],['M','MEJA',55],['F','FREEZER',60],['C','CHILLER',65]],gE=T(68);
 q=sc(F,it.map(([k,n],i)=>`<div class=tile id=t${i} style="left:${90+(i%3)*306}px;top:${188+(i/3|0)*226}px"><div class=glow></div><svg viewBox="0 0 94 94">${ic[k]}</svg><b>${n}</b><i></i></div>`).join(''),T(36),gE+.05,.2);
 it.forEach(([,,w],i)=>{const e=q('#t'+i),t=T(w)-.06;tl.fromTo(e,{scale:.6,y:50,opacity:0},{scale:1,y:0,opacity:1,duration:.38,ease:'back.out(1.9)',immediateRender:true},t);tl.fromTo(e.querySelector('.glow'),{opacity:1},{opacity:0,duration:.7,ease:'power2.out'},t+.08);tl.fromTo(e.querySelector('i'),{scale:0},{scale:1,duration:.3,ease:'back.out(3)'},T(w+1));tl.to(e.querySelector('.glow'),{opacity:.55,duration:.12,yoyo:true,repeat:1},T(66)+.05+i*.03)});
 // 5 pins
 q=sc(B,[0,1,2].map(i=>`<div class=ring id=r${i} style="left:200px;top:330px"></div><div class=ring id=s${i} style="left:680px;top:330px"></div>`).join('')+`<div class="big" id=b1 style="top:250px;left:60px;width:460px;font-size:172px">BANGI</div><div class="big red" id=b2 style="top:250px;left:560px;width:460px;font-size:200px">KAJANG</div><div class=kick id=b3 style="top:200px;left:0">Area</div>`,T(75),T(82));
 rise(q('#b3'),T(75)+.1);[['b1',77,'r'],['b2',78,'s']].forEach(([e,w,r])=>{tl.fromTo(q('#'+e),{y:-150,opacity:0},{y:0,opacity:1,duration:.4,ease:'bounce.out',immediateRender:true},T(w)-.08);for(let i=0;i<3;i++)tl.fromTo(q('#'+r+i),{scale:.2,opacity:0},{scale:3.2,opacity:0,duration:1.5,ease:'power2.out',keyframes:{opacity:[0,.9,0]}},T(w)+.12+i*.32)});
 // 6 delivery mahal -> pick up
 q=sc(B,`<div class=big id=d1 style="top:210px;font-size:190px">DELIVERY</div><div class="big it red" id=d2 style="top:405px;font-size:225px">mahal?</div>`,T(88)-.05,T(93));slam(q('#d1'),T(88)-.05,{from:1.3});slam(q('#d2'),T(89)-.05,{from:1.3});
 q=sc(F,`<div id=x style="position:absolute;left:150px;top:300px;width:780px;height:18px;border-radius:9px;background:var(--w);rotate:-4deg;transform-origin:0 50%;box-shadow:0 0 34px #ccc1c3"></div>`,T(90),T(93));tl.fromTo(q('#x'),{scaleX:0},{scaleX:1,duration:.24,ease:'power3.inOut'},T(90));
 q=sc(B,`<div class="big red" id=p style="top:260px;font-size:400px">PICK UP</div>`,T(94)-.06,T(98)+.1);slam(q('#p'),T(94)-.06,{from:1.8,hold:1});
 // 7 address card
 q=sc(F,`<div class=card id=c><svg viewBox="0 0 60 78" style="position:absolute;left:62px;top:78px;width:118px;fill:none;stroke:#ccc1c3;stroke-width:4;filter:drop-shadow(0 0 14px #ccc1c3)"><path d="M30 74C12 48 5 40 5 28a25 25 0 0150 0c0 12-7 20-25 46z"/><circle cx=30 cy=28 r=9 /></svg>
 <div class=kick style="left:240px;top:66px;width:auto;text-indent:0;font-size:30px;letter-spacing:.2em">Alamat pick up</div>${D.brand.addr.map((w,i)=>`<div id=l${i} style="position:absolute;left:240px;top:${120+i*56}px;width:560px;font:800 39px/1.2 In;color:#fff;transform-origin:0 50%">${w}</div>`).join('')}
 <div style="position:absolute;left:0;bottom:36px;width:100%;text-align:center;font:italic 800 58px/1 PF;color:#fffefe">${D.brand.name}</div></div>`,T(100)-.1,T(120),.2);
 tl.fromTo(q('#c'),{y:-420,rotation:-5,opacity:0},{y:0,rotation:0,opacity:1,duration:.6,ease:'back.out(1.3)',immediateRender:true},T(100)-.1);[0,1,2].forEach(i=>tl.fromTo(q('#l'+i),{x:-40,opacity:0},{x:0,opacity:1,duration:.45,ease:'power3.out'},T(101)+i*.12));tl.to(q('#c'),{y:12,duration:2,ease:'sine.inOut'},T(100)+.6);
 // 8 fresh / hot / oven / close
 q=sc(B,`<div class=big id=f style="top:290px;font-size:440px">FRESH</div>`,T(125)-.06,T(128));slam(q('#f'),T(125)-.06,{hold:1});
 q=sc(B,`<div class="big it red" id=f style="top:300px;font-size:330px">cun-cun</div>`,T(129)-.06,T(133));slam(q('#f'),T(129)-.06,{from:1.3});
 q=sc(B,`<div class="big red" id=f style="top:230px;font-size:600px">HOT</div>`,T(134)-.08,T(136)-.05);slam(q('#f'),T(134)-.08,{from:2,hold:1.6});
 q=sc(B,`<div class=big id=f style="top:200px;font-size:230px">FRESH FROM</div><div class="big it red" id=g style="top:425px;font-size:270px">the oven</div>`,T(136)-.05,T(141)+.1);slam(q('#f'),T(136)-.05,{from:1.3});slam(q('#g'),T(139)-.1,{from:1.4});
 q=sc(B,`<div class=kick id=k style="top:235px;font-size:40px">Terus datang</div><div class="big red" id=p style="top:300px;font-size:400px">PICK UP</div>`,T(142),XE);rise(q('#k'),T(142));slam(q('#p'),T(144)-.06,{from:1.8});
 // 9 the spine -> lalamove -> klang valley
 q=sc(B,`<div class=kick id=k style="top:235px;font-size:40px">Buka juga di</div><div class="big red" id=p style="top:300px;font-size:400px">THE SPINE</div>`,T(163),T(180));rise(q('#k'),T(163));slam(q('#p'),T(166)-.05,{from:1.7,hold:1.2});
 q=sc(F,`<svg viewBox="0 0 1080 460" style="position:absolute;left:0;top:150px;width:1080px;height:460px;overflow:visible"><path id=rt d="M190 330C330 90 700 60 880 250" fill=none stroke=#ffffff40 stroke-width=6 stroke-dasharray="4 18" stroke-linecap=round /><path id=rl d="M190 330C330 90 700 60 880 250" fill=none stroke=#fff stroke-width=8 stroke-linecap=round pathLength=1 stroke-dasharray=1 stroke-dashoffset=1 style="filter:drop-shadow(0 0 12px #fff)" /><circle cx=190 cy=330 r=15 fill=#fff /><circle id=e2 cx=880 cy=250 r=15 fill=#ff4d60 /><g id=dot><circle r=26 fill=#ff4d60 style="filter:drop-shadow(0 0 18px #ff4d60)"/><path d="M-9 -9L11 0L-9 9z" fill=#fff /></g></svg>
 <div class=kick id=n1 style="top:515px;left:40px;width:340px;font-size:28px;letter-spacing:.14em">The Spine</div><div class=kick id=n2 style="top:435px;left:700px;width:360px;font-size:28px;letter-spacing:.14em">Klang Valley</div><div class="big it" id=lt style="top:345px;left:330px;width:420px;font-size:120px">Lalamove</div>`,T(180),T(198));
 rise(q('#n1'),T(180));slam(q('#lt'),T(182)-.05,{from:1.3,hold:3});rise(q('#n2'),T(193));tl.fromTo(q('#e2'),{opacity:0},{opacity:1,duration:.2},T(193));
 {const P=q('#rt'),L=P.getTotalLength(),o={u:0},dot=q('#dot'),set=()=>{const p=P.getPointAtLength(L*o.u),r=P.getPointAtLength(Math.min(L,L*o.u+2)),z=P.getPointAtLength(Math.max(0,L*o.u-2));dot.setAttribute('transform',`translate(${p.x},${p.y}) rotate(${Math.atan2(r.y-z.y,r.x-z.x)*57.3})`)};set();tl.to(o,{u:1,duration:T(194)-T(182),ease:'power2.inOut',onUpdate:set},T(182));tl.to(q('#rl'),{attr:{'stroke-dashoffset':0},duration:T(194)-T(182),ease:'power2.inOut'},T(182))}
 // 10 jangan risau / very soon / brand
 q=sc(B,`<div class=big id=a style="top:190px;font-size:190px">JANGAN</div><div class=big id=b style="top:385px;font-size:330px">RISAU</div>`,T(199)-.06,T(203)-.06);slam(q('#a'),T(199)-.06,{from:1.3});slam(q('#b'),T(200)-.04,{from:1.6});
 q=sc(B,`<div class="big it red" id=a style="top:310px;font-size:270px">very soon</div>`,T(203)-.06,T(207));slam(q('#a'),T(203)-.06,{from:1.3});
 q=sc(B,`<div class=big id=a style="top:175px;font-size:210px">DAILY</div><div class=big id=b style="top:390px;font-size:320px">DIMSUM</div>`,T(211)-.06,T(215));slam(q('#a'),T(211)-.06,{from:1.4});slam(q('#b'),T(212)-.04,{from:1.7});
 // 11 delivery apps (names only)
 const row=(id,n,s,y,x=130,w=820)=>`<div class=tile id=${id} style="left:${x}px;top:${y}px;width:${w}px;height:150px"><div style="position:absolute;left:44px;top:${s?34:50}px;font:800 50px/1 In;color:#fff">${n}</div>${s?`<div style="position:absolute;left:44px;top:96px;font:700 28px/1 In;color:#bdbdbd">${s}</div>`:''}<div style="position:absolute;right:44px;top:62px;width:26px;height:26px;border-radius:50%;background:#ff4d60;box-shadow:0 0 22px #ff4d60"></div></div>`;
 const pop=(e,t)=>tl.fromTo(e,{scale:.7,y:60,opacity:0},{scale:1,y:0,opacity:1,duration:.4,ease:'back.out(1.7)',immediateRender:true},t);
 q=sc(F,`<div class=kick id=k style="top:190px;font-size:34px">Tak lama lagi</div>`+row('g1','GrabFood','Akan datang',255)+row('g2','Food Panda','Akan datang',425),T(215),T(227));rise(q('#k'),T(215));pop(q('#g1'),T(222)-.06);pop(q('#g2'),T(224)-.06);
 q=sc(B,`<div class="big it red" id=a style="top:310px;font-size:270px">tak pening</div>`,T(228)-.05,T(263));slam(q('#a'),T(228)-.05,{from:1.3,hold:1.2});
 // 12 order channels
 q=sc(B,`<div class=big id=a style="top:290px;font-size:380px">TEMBAK JE</div>`,T(266)-.06,T(271)-.05);slam(q('#a'),T(266)-.06,{from:1.8,hold:.7});
 q=sc(F,row('c1','DM',D.brand.ig,200)+row('c2','WhatsApp','Nombor di bio',370),T(271)-.05,T(288));pop(q('#c1'),T(271)-.05);pop(q('#c2'),T(278)-.06);
 q=sc(F,`<div class=kick id=k style="top:190px;font-size:34px">Nombor ada di</div>`+[['h1','Bio',90,250],['h2','IG',560,250],['h3','TikTok',90,420],['h4','Threads',560,420]].map(([i,n,x,y])=>row(i,n,'',y,x,430)).join(''),T(288)-.06,T(294)+.1);rise(q('#k'),T(288)-.06);[288,290,291,293].forEach((w,i)=>pop(q('#h'+(i+1)),T(w)-.06));
 // 13 jangan tunggu
 q=sc(B,`<div class=big id=a style="top:190px;font-size:190px">JANGAN</div><div class=big id=b style="top:385px;font-size:320px">TUNGGU</div>`,T(295)-.06,T(300));slam(q('#a'),T(295)-.06,{from:1.3});slam(q('#b'),T(296)-.05,{from:1.6});
 q=sc(B,`<div class=kick id=k style="top:240px;font-size:40px">Production</div><div class="big it red" id=a style="top:310px;font-size:240px">tiada masalah</div>`,T(303)-.05,T(326));rise(q('#k'),T(303)-.05);slam(q('#a'),T(303),{from:1.3});
 // 14 renovation
 q=sc(B,`<div class=kick id=k style="top:235px;font-size:38px">Sebelum ni</div><div class=big id=a style="top:300px;font-size:300px">RENOVATION</div>`,T(328)-.05,T(334));rise(q('#k'),T(328));slam(q('#a'),T(331)-.06,{from:1.5});
 q=sc(B,`<div class="big it red" id=a style="top:310px;font-size:250px">lebih besar</div>`,T(335)-.05,T(337));slam(q('#a'),T(335)-.05,{from:.6,hold:1});
 q=sc(B,`<div class="big it red" id=a style="top:310px;font-size:270px">lebih luas</div>`,T(337)-.05,T(338));slam(q('#a'),T(337)-.05,{from:1.3,hold:1});
 q=sc(F,row('m1','Tambah manpower','',215)+row('m2','Mesin baru','',385),T(341),T(392));pop(q('#m1'),T(342)-.06);pop(q('#m2'),T(348)-.06);
 // 15 thanks + end card
 q=sc(B,`<div class=big id=a style="top:190px;font-size:230px">TERIMA</div><div class=big id=b style="top:420px;font-size:290px">KASIH</div>`,T(400)-.06,T(407)+.2);slam(q('#a'),T(400)-.06,{from:1.4});slam(q('#b'),T(401)-.05,{from:1.6});
 const z=E(407)+.12;q=sc(F,`<div id=bg style="position:absolute;inset:0;background:radial-gradient(900px 800px at 50% 42%,#34322fF2,#0b0b0cFA 75%)"></div><div class=kick id=k style="top:560px;font-size:38px">Order sekarang</div><div class="big it" id=a style="top:630px;font-size:210px">${D.brand.name}</div><div id=ln style="position:absolute;left:390px;top:905px;width:300px;height:5px;border-radius:3px;background:#ff4d60"></div><div id=i style="position:absolute;left:0;top:955px;width:1080px;text-align:center;font:800 62px/1 In;color:#fff">${D.brand.ig}</div><div id=d style="position:absolute;left:0;top:1075px;width:1080px;text-align:center;font:700 40px/1.45 In;color:#d6d3cf">${D.brand.addr.join('<br>')}</div>`,z,DUR+1);
 tl.fromTo(q('#bg'),{opacity:0},{opacity:1,duration:.3},z);rise(q('#k'),z+.1);slam(q('#a'),z+.15,{from:1.3,hold:2.5});tl.fromTo(q('#ln'),{scaleX:0},{scaleX:1,duration:.4,ease:'power3.out'},z+.4);rise(q('#i'),z+.45);rise(q('#d'),z+.6);
 // captions
 const fix={73:'kasihi',129:'cun-cun',68:'Kepada',74:'yang',79:'dan',80:'sewaktu',86:'korang',88:'delivery',91:'aku',97:'nanti',103:'untuk',128:'nak',35:'is'},key=new Set([167,182,185,194,195,200,203,204,211,212,222,224,225,266,271,278,288,290,291,293,297,331,335,337,342,348,400,401,407,9,12,16,30,40,45,50,55,60,65,77,78,89,94,95,101,102,125,126,129,134,135,139,144,145]);
 const brk=new Set([159,160,164,167,182,185,190,195,200,202,204,206,210,212,214,217,221,222,225,226,230,234,267,272,277,280,282,286,288,290,291,293,297,299,304,309,327,331,334,335,336,337,340,342,346,349,354,393,399,403,5,7,9,12,16,18,22,29,25,33,41,46,51,56,61,66,73,81,85,87,90,92,96,100,102,106,123,127,130,134,135,139,142]);
 let g=[],G=[];D.words.filter(w=>w.n!='HOOK').forEach(w=>{const t=(fix[w.i]||w.t).replace(/[.,?]/g,'');const len=g.reduce((a,b)=>a+b.x.length+1,0);if(g.length&&(g.length>=4||len+t.length>19||w.n!=g[0].n)){G.push(g);g=[]}g.push({...w,x:t});if(brk.has(w.i)){G.push(g);g=[]}});if(g.length)G.push(g);
 G.forEach((g,i)=>{const e=document.createElement('div');e.className='cap';e.innerHTML=g.map(w=>`<span class="${key.has(w.i)?'k':''}">${w.x}</span>`).join(' ');F.append(e);const a=g[0].s,b=Math.min(G[i+1]?G[i+1][0].s:DUR,g.at(-1).e+.5);tl.set(e,{opacity:1},a);tl.set(e,{opacity:0},b);
  [...e.children].forEach((s,j)=>tl.fromTo(s,{opacity:j?.0:0,y:26,scale:.86},{opacity:1,y:0,scale:1,duration:.16,ease:'power3.out',immediateRender:true},Math.max(a,g[j].s-.04)))});
  const fit=()=>document.querySelectorAll('.big').forEach(e=>{const st=e.style,mw=(parseFloat(st.width)||1080)-(st.width?10:130),r=document.createElement('span');r.style.cssText='position:absolute;visibility:hidden;white-space:nowrap;text-transform:'+(e.classList.contains('it')?'none':'uppercase')+';font:'+getComputedStyle(e).font;r.textContent=e.textContent;document.body.append(r);const w=r.offsetWidth;r.remove();if(w>mw){const o=parseFloat(st.fontSize),n=o*mw/w;st.fontSize=n+'px';st.top=parseFloat(st.top)+(o-n)*.55+'px'}});
 window.seek=(t,l)=>{tl.seek(t,false);document.querySelectorAll('.em').forEach(e=>e._f(t));B.style.display=l=='back'?'block':'none';F.style.display=l=='front'?'block':'none'};
 return document.fonts.load('400 40px Anton').then(()=>document.fonts.load('italic 800 40px PF')).then(()=>document.fonts.load('800 40px In')).then(()=>document.fonts.load('700 40px In')).then(()=>{if(!['400 40px Anton','italic 800 40px PF','800 40px In'].every(f=>document.fonts.check(f)))throw Error('font');fit();return DUR});
}
