import cv2, json
P='/home/user/test/polaroid-katalog/'
PW=480; M=16; MB=60
sizes=[]
for i in range(1,11):
    h,w=cv2.imread(P+f'assets/img/h{i:02d}.jpg').shape[:2]
    ph=round(PW*h/w); sizes.append((PW+2*M, ph+M+MB, ph))
slots1=[(1330,330,2.5),(600,330,-3),(360,735,2),(960,745,-2),(1560,735,2.5)]
slots2=[(600,330,-2.5),(1330,330,3),(360,735,-2),(960,745,2),(1560,735,-2.5)]
times=[0.0,4,6,8,10,12,14,16,18,20]
def card(i,slot):
    cw,ch,ph=sizes[i-1]; cx,cy,r=slot
    return f'''<div id="c{i}" class="pol" style="left:{cx-cw/2}px;top:{cy-ch/2}px;width:{cw}px;height:{ch}px;--r:{r}deg">
  <img class="ph" src="assets/img/h{i:02d}.jpg" style="width:{PW}px !important;height:{ph}px !important" alt="" />
  <img id="t{i}" class="tape" src="assets/img/tape.png" alt="" />
</div>'''
p1="\n".join(card(i+1,slots1[i]) for i in range(5))
p2="\n".join(card(i+6,slots2[i]) for i in range(5))
# end card polaroid (image 10 big)
EW=820; eh=round(EW*sizes[9][2]/PW)
ecw,ech=EW+2*28,eh+28+96
html=f'''<!doctype html>
<html lang="ms">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1920, height=1080" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family:"Barlow Condensed"; font-weight:800; src:url("assets/fonts/barlow-condensed-latin-800-normal.woff2") format("woff2"); }}
@font-face {{ font-family:"Inter"; font-weight:600; src:url("assets/fonts/inter-latin-600-normal.woff2") format("woff2"); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ margin:0; width:1920px; height:1080px; overflow:hidden; background:#efe6d6; }}
#root {{ width:100%; height:100%; position:relative; overflow:hidden; color:#2b2b2b; font-family:"Inter",sans-serif; }}
.paper {{ position:absolute; left:0; top:0; width:1920px !important; height:1080px !important; }}
.page {{ position:absolute; left:0; top:0; width:1920px; height:1080px; }}
.pol {{ position:absolute; background:#fdfdfb; padding:{M}px {M}px 0 {M}px; box-shadow:0 10px 26px rgba(60,45,25,.28), 0 2px 5px rgba(60,45,25,.18); transform:rotate(var(--r)); }}
.pol .ph {{ display:block; }}
.pol .tape {{ position:absolute; left:50%; top:-24px; width:150px !important; height:42px !important; margin-left:-75px; transform:rotate(-4deg); opacity:0; }}
.hd {{ font-family:"Barlow Condensed",sans-serif; font-weight:800; text-transform:uppercase; line-height:.98; color:#2b2b2b; }}
.y {{ background:#FFD64A; padding:0 10px; box-decoration-break:clone; -webkit-box-decoration-break:clone; }}
#hook {{ position:absolute; left:120px; top:330px; width:760px; }}
#lbl1 {{ position:absolute; left:0; right:0; top:52px; text-align:center; font-weight:600; font-size:30px; letter-spacing:.32em; color:#3a3a3a; }}
#lbl1 i {{ display:inline-block; width:60px; height:3px; background:#FFD64A; vertical-align:middle; margin:0 22px; }}
#hd2 {{ position:absolute; left:0; right:0; top:38px; text-align:center; font-size:66px; }}
#phone {{ position:absolute; right:56px; bottom:44px; background:#FFD64A; color:#222; font-weight:600; font-size:44px; padding:16px 30px; border-radius:14px; box-shadow:0 6px 18px rgba(0,0,0,.18); z-index:100; }}
#end {{ position:absolute; inset:0; }}
#ecPol {{ position:absolute; left:{1360-ecw/2}px; top:{470-ech/2}px; width:{ecw}px; height:{ech}px; background:#fdfdfb; padding:28px 28px 0 28px; box-shadow:0 16px 40px rgba(60,45,25,.3), 0 3px 8px rgba(60,45,25,.2); transform:rotate(2deg); }}
#ecPol .ph {{ display:block; width:{EW}px !important; height:{eh}px !important; }}
#ecPol .tape {{ position:absolute; left:50%; top:-30px; width:220px !important; height:60px !important; margin-left:-110px; transform:rotate(-3deg); }}
#ecLeft {{ position:absolute; left:110px; top:190px; width:740px; }}
#ecLogo {{ display:block; width:280px !important; height:189px !important; object-fit:contain; }}
#ecLeft .h1 {{ font-size:66px; margin-top:44px; }}
#ecLeft .h2 {{ font-size:80px; margin-top:14px; }}
#ecLeft .loc {{ font-weight:600; font-size:38px; margin-top:26px; color:#3a3a3a; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="30" data-width="1920" data-height="1080">
  <img class="paper clip" src="assets/img/paper.jpg" data-start="0" data-duration="30" data-track-index="0" alt="" />
  <div id="page1" class="page clip" data-start="0" data-duration="12.8" data-track-index="1">
    <div id="hook" class="hd"><div style="font-size:110px">MERANTAU JAUH,</div><div style="font-size:88px;margin-top:16px">TERINGIN BINA</div><div style="font-size:88px;margin-top:10px"><span class="y">RUMAH DI KAMPUNG?</span></div></div>
    <div id="lbl1"><i></i>KATALOG REKA BENTUK 3D<i></i></div>
{p1}
  </div>
  <div id="page2" class="page clip" data-start="12" data-duration="10.8" data-track-index="2">
    <div id="hd2" class="hd">REKA BENTUK MANA PILIHAN <span class="y">ANDA?</span></div>
{p2}
  </div>
  <div id="end" class="clip" data-start="22" data-duration="8" data-track-index="3">
    <div id="ecLeft">
      <img id="ecLogo" src="assets/img/logo.png" alt="" />
      <div class="hd h1">DAH ADA TANAH DI KAMPUNG?</div>
      <div class="hd h2">BINA BANGLO DENGAN <span class="y">MAHLIGAI IDAMAN</span></div>
      <div class="loc">Kelantan &amp; Terengganu</div>
    </div>
    <div id="ecPol"><img class="ph" src="assets/img/h10.jpg" alt="" /><img class="tape" src="assets/img/tape.png" alt="" /></div>
  </div>
  <div id="phone" class="clip" data-start="0" data-duration="30" data-track-index="9">+60 13-235 0577 (Aziz)</div>
  <audio id="mus" class="clip" src="assets/audio/music.wav" data-start="0" data-duration="30" data-volume="1" data-track-index="10"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
const T={json.dumps(times)};
const SL={json.dumps([s for s in slots1]+[s for s in slots2])};
const SZ={json.dumps(sizes)};
// big entry position (centre of free area); card 1 enters on the right
function bigPos(i){{ return i===0 ? [1330,520] : [960,540]; }}
for(let i=0;i<10;i++){{
  const id="#c"+(i+1), t0=T[i], [cx,cy,r]=SL[i], [bx,by]=bigPos(i);
  const dx=bx-cx, dy=by-cy;
  tl.set(id,{{opacity:0}},0);
  tl.fromTo(id,{{opacity:0,x:dx,y:dy+60,scale:1.5,rotation:0}},{{opacity:1,y:dy,duration:0.3,ease:"power2.out"}},t0);
  tl.to(id,{{x:0,y:0,scale:1,rotation:r,duration:0.6,ease:"power3.inOut"}},t0+0.84);
  tl.to(id,{{scale:0.985,duration:0.07,yoyo:true,repeat:1,ease:"sine.inOut"}},t0+1.44);
  tl.fromTo("#t"+(i+1),{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.14,ease:"back.out(2)"}},t0+1.44);
}}
// hook + label
tl.fromTo("#hook",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.4,ease:"power2.out"}},0.05);
tl.to("#hook",{{opacity:0,x:-40,duration:0.35,ease:"power1.in"}},3.7);
tl.fromTo("#lbl1",{{opacity:0,y:-10}},{{opacity:1,y:0,duration:0.4}},4.0);
// page turn
tl.to("#page1",{{x:-1980,duration:0.75,ease:"power3.inOut"}},12.0);
tl.fromTo("#page2",{{x:1980}},{{x:0,duration:0.75,ease:"power3.inOut"}},12.0);
tl.fromTo("#hd2",{{opacity:0,y:-12}},{{opacity:1,y:0,duration:0.4}},12.6);
// to end card
tl.to("#page2",{{x:-1980,duration:0.75,ease:"power3.inOut"}},22.0);
tl.fromTo("#end",{{x:1980}},{{x:0,duration:0.75,ease:"power3.inOut"}},22.0);
tl.fromTo("#ecPol",{{scale:0.92,rotation:5}},{{scale:1,rotation:2,duration:0.8,ease:"power2.out"}},22.4);
tl.fromTo("#ecPol .tape",{{opacity:0,scale:0.6}},{{opacity:1,scale:1,duration:0.16,ease:"back.out(2)"}},23.2);
tl.fromTo("#ecLogo",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.5}},22.8);
tl.fromTo("#ecLeft .h1",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.5}},23.0);
tl.fromTo("#ecLeft .h2",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.5}},23.25);
tl.fromTo("#ecLeft .loc",{{opacity:0,y:12}},{{opacity:1,y:0,duration:0.5}},23.5);
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
open(P+'index.html','w').write(html); print(sizes)
