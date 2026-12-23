const {chromium}=require('playwright'),fs=require('fs');
(async()=>{const [,,k,n,list]=process.argv,S=process.env.STYLE;const D=JSON.parse(fs.readFileSync(__dirname+'/../tl_pv.json'));fs.mkdirSync(__dirname+'/f'+S,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});
await p.goto('file://'+__dirname+'/index'+S+'.html');await p.evaluate(D=>init(D),D);
const cdp=await p.context().newCDPSession(p);await cdp.send('Emulation.setDefaultBackgroundColorOverride',{color:{r:0,g:0,b:0,a:0}});
const fr=list?list.split(',').map(Number):[...Array(D.frames).keys()].filter(i=>i%n==k);
for(const i of fr)for(const l of['back','front']){await p.evaluate(([t,l])=>seek(t,l),[i/30,l]);const r=await cdp.send('Page.captureScreenshot',{format:'png',optimizeForSpeed:true});fs.writeFileSync(`${__dirname}/f${S}/${l}_${i}.png`,Buffer.from(r.data,'base64'))}
await b.close()})()
