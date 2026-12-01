import json
O=0.5; Y="#FFD64A"; DUR=53.0
shots=[("a_in",0.0,1.6),("a_bth",1.6,3.0),("a_hall",3.0,4.5),("b_cat",4.5,6.8),("b_aud",6.8,8.4),("b_bro",8.4,10.6),("b_bth",10.6,11.6),
("b_cons",11.6,14.2),("b_staff",14.2,15.7),("c_in",15.7,17.7),("c_stage",17.7,19.3),("c_plan",19.3,21.5),("c_talk",21.5,24.0),("c_bth",24.0,25.6),
("c_cons",25.6,28.6),("e_end",28.6,32.67),("f_dine",32.67,37.6),("d_greet",37.6,39.9),("d_in",39.9,41.7),("d_cat",41.7,43.9),("e_wide",43.9,48.7),("e_hall",48.7,53.0)]
V="\n".join(f'<video id="v_{n}" class="v clip" src="assets/v/{n}.mp4" muted playsinline data-start="{a}" data-duration="{round(b-a,2)}" data-track-index="0"></video>' for n,a,b in shots)
def hl(t): return t.replace("[",'<span class="y">').replace("]","</span>")
subs=[(4.0,6.7,"Dah lama simpan [gambar rumah]<br>yang anda suka?"),(6.7,9.2,"Tapi bila bincang<br>dengan [pasangan],"),(9.2,11.1,"mesti timbul satu soalan…"),
(15.22,19.18,"Jom bawa [pasangan] anda ke<br>[Open Day Mahligai Idaman]."),(19.27,21.65,"Anda boleh tengok<br>[pilihan pelan rumah]"),(21.65,24.62,"dan bincang dengan team kami<br>tentang reka bentuk"),
(24.62,27.84,"yang sesuai dengan [bajet]<br>dan keperluan keluarga anda."),(28.35,32.12,"Jumpa kami [10 Disember] di<br>Grand Riverview Hotel, Kota Bharu,"),
(32.17,36.94,"atau [19 Disember] di Duyong Marina<br>Hotel &amp; Resort, Kuala Terengganu."),(37.34,40.9,"Yuran pendaftaran [RM49],<br>boleh bawa pasangan."),(41.18,42.88,"[Hadiah menarik]<br>pun menanti anda!"),
(42.88,46.5,"Tempat terhad kepada [100 orang]<br>untuk setiap lokasi."),(46.57,49.3,"Ajak pasangan dan<br>[daftar sekarang]!")]
S="\n".join(f'<div id="s{i}" class="sub clip" data-start="{round(a+O,2)}" data-duration="{round(b-a,2)}" data-track-index="7"><span class="cb">{hl(t)}</span></div>' for i,(a,b,t) in enumerate(subs))
CAL='<svg class="ic" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="2.5" fill="none" stroke="#FFD64A" stroke-width="2.2"/><path d="M3 10h18M8 3v4M16 3v4" stroke="#FFD64A" stroke-width="2.2" stroke-linecap="round"/></svg>'
PIN='<svg class="ic" viewBox="0 0 24 24"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7z" fill="#FFD64A"/><circle cx="12" cy="9" r="2.6" fill="#1a1a1a"/></svg>'
def loc(id,start,dur,img,date,day,city,venue):
    return f'''<div id="{id}" class="loc clip" data-start="{start}" data-duration="{dur}" data-track-index="5">
  <img class="lph" src="assets/img/{img}" alt="" />
  <div class="lbody"><div class="ldate">{CAL}<span>{date}</span></div><div class="lday">{day}</div>
  <div class="lcity">{PIN}<span>{city}</span></div><div class="lven">{venue}</div></div></div>'''
html=f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
@font-face {{ font-family:"Barlow Condensed"; font-weight:800; src:url("assets/fonts/barlow-condensed-latin-800-normal.woff2") format("woff2"); }}
@font-face {{ font-family:"Barlow Condensed"; font-weight:700; src:url("assets/fonts/barlow-condensed-latin-700-normal.woff2") format("woff2"); }}
@font-face {{ font-family:"Inter"; font-weight:600; src:url("assets/fonts/inter-latin-600-normal.woff2") format("woff2"); }}
* {{ margin:0; padding:0; box-sizing:border-box; }}
html, body {{ margin:0; width:1080px; height:1920px; overflow:hidden; background:#000; }}
#root {{ width:100%; height:100%; position:relative; background:#000; color:#fff; font-family:"Inter",sans-serif; }}
.v {{ position:absolute; left:0; top:0; width:1080px; height:1920px; object-fit:cover; }}
.y {{ color:{Y}; }}
.hd {{ font-family:"Barlow Condensed",sans-serif; font-weight:800; text-transform:uppercase; line-height:.95; text-align:center; text-shadow:0 4px 24px rgba(0,0,0,.6), 0 2px 6px rgba(0,0,0,.5); }}
.midShade {{ position:absolute; left:0; right:0; top:520px; height:820px; background:linear-gradient(180deg,rgba(0,0,0,0),rgba(0,0,0,.55) 30%,rgba(0,0,0,.55) 70%,rgba(0,0,0,0)); }}
.dim {{ position:absolute; inset:0; background:rgba(8,8,12,.55); }}
#hook {{ position:absolute; left:60px; right:60px; top:640px; }}
#hookSub {{ margin-top:26px; font-family:"Inter"; font-weight:600; font-size:40px; letter-spacing:.06em; text-align:center; text-shadow:0 2px 10px rgba(0,0,0,.6); }}
#bajet {{ position:absolute; left:70px; right:70px; top:660px; }}
.chips {{ position:absolute; left:100px; right:100px; top:690px; display:flex; flex-direction:column; align-items:center; gap:22px; }}
.chip {{ font-family:"Barlow Condensed"; font-weight:800; font-size:74px; text-transform:uppercase; background:{Y}; color:#1b1b1b; padding:10px 34px 8px; border-radius:14px; box-shadow:0 8px 22px rgba(0,0,0,.35); }}
.loc {{ position:absolute; left:90px; width:900px; top:440px; background:rgba(14,14,18,.86); border-radius:26px; overflow:hidden; box-shadow:0 18px 44px rgba(0,0,0,.45); border:2px solid rgba(255,214,74,.55); }}
.lph {{ display:block; width:900px !important; height:345px !important; object-fit:cover; }}
.lbody {{ padding:28px 40px 34px; }}
.ldate {{ display:flex; align-items:center; gap:18px; font-family:"Barlow Condensed"; font-weight:800; font-size:92px; line-height:1; color:{Y}; }}
.lday {{ font-family:"Barlow Condensed"; font-weight:700; font-size:48px; letter-spacing:.08em; margin:6px 0 0 82px; color:#fff; }}
.lcity {{ display:flex; align-items:center; gap:18px; margin-top:22px; font-family:"Barlow Condensed"; font-weight:800; font-size:70px; line-height:1; }}
.lven {{ font-family:"Inter"; font-weight:600; font-size:38px; margin:8px 0 0 82px; color:#e9e9e9; }}
.ic {{ width:64px; height:64px; flex:none; }}
#rm {{ position:absolute; left:60px; right:60px; top:560px; text-align:center; }}
#rm .k {{ font-family:"Inter"; font-weight:600; font-size:44px; letter-spacing:.14em; text-shadow:0 2px 10px rgba(0,0,0,.6); }}
#rm .p {{ font-family:"Barlow Condensed"; font-weight:800; font-size:260px; line-height:.9; color:{Y}; text-shadow:0 6px 30px rgba(0,0,0,.55); }}
#rm .b {{ display:inline-block; margin-top:14px; font-family:"Barlow Condensed"; font-weight:800; font-size:62px; background:#fff; color:#1b1b1b; padding:8px 28px 6px; border-radius:12px; }}
#gift {{ position:absolute; left:50px; right:50px; top:470px; text-align:center; }}
#gift .row {{ display:flex; justify-content:center; gap:22px; margin-top:28px; }}
#gift .g {{ width:300px; height:300px; background:#fff; border-radius:22px; display:flex; align-items:center; justify-content:center; box-shadow:0 10px 26px rgba(0,0,0,.35); }}
#gift .g img {{ max-width:262px !important; max-height:262px !important; width:auto; height:auto; object-fit:contain; }}
#gift .note {{ font-family:"Inter"; font-weight:600; font-size:30px; margin-top:22px; color:#f1f1f1; text-shadow:0 2px 8px rgba(0,0,0,.6); }}
#fin {{ position:absolute; left:60px; right:60px; top:560px; text-align:center; }}
#fin .l2 {{ display:inline-block; margin-top:26px; font-family:"Barlow Condensed"; font-weight:800; font-size:66px; background:#fff; color:#1b1b1b; padding:8px 26px 6px; border-radius:12px; }}
#fin .l3 {{ display:inline-block; margin-top:22px; font-family:"Barlow Condensed"; font-weight:800; font-size:96px; background:{Y}; color:#1b1b1b; padding:10px 34px 6px; border-radius:14px; }}
#endc {{ position:absolute; left:60px; right:60px; top:420px; text-align:center; }}
#endLogo {{ display:block; margin:0 auto; width:420px !important; height:284px !important; object-fit:contain; filter:drop-shadow(0 4px 14px rgba(0,0,0,.5)); }}
#endc .d {{ font-family:"Barlow Condensed"; font-weight:800; font-size:76px; line-height:1.1; margin-top:12px; text-shadow:0 3px 14px rgba(0,0,0,.55); }}
#endc .cta {{ display:inline-block; margin-top:34px; font-family:"Barlow Condensed"; font-weight:800; font-size:84px; background:{Y}; color:#1b1b1b; padding:10px 36px 6px; border-radius:14px; }}
.sub {{ position:absolute; left:70px; right:70px; top:1300px; text-align:center; }}
.cb {{ display:inline-block; max-width:940px; padding:12px 26px 14px; border-radius:16px; background:rgba(0,0,0,.58); font-weight:600; font-size:44px; line-height:1.25; }}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
{V}
<div id="sh1" class="midShade clip" data-start="0" data-duration="4.5" data-track-index="2"></div>
<div id="hook" class="clip" data-start="0" data-duration="4.5" data-track-index="5">
  <div id="h1" class="hd" style="font-size:150px">PANGGILAN</div>
  <div id="h2" class="hd y" style="font-size:250px">AKHIR!</div>
  <div id="hookSub">OPEN DAY MAHLIGAI IDAMAN 2026</div>
</div>
<div id="sh2" class="midShade clip" data-start="11.6" data-duration="4.1" data-track-index="2"></div>
<div id="bajet" class="clip" data-start="11.64" data-duration="4.06" data-track-index="5">
  <div class="hd" style="font-size:104px">DENGAN <span class="y">BAJET</span> NI,</div>
  <div class="hd" style="font-size:96px;margin-top:10px">RUMAH MACAM MANA<br>BOLEH BINA?</div>
</div>
<div id="chips" class="chips clip" data-start="21.2" data-duration="7.4" data-track-index="5"><div id="ch1" class="chip">TENGOK PILIHAN PELAN</div><div id="ch2" class="chip">BINCANG BAJET</div></div>
<div id="dimL" class="dim clip" data-start="28.6" data-duration="9.0" data-track-index="2"></div>
{loc("loc1",28.85,3.82,"venue_kb.jpg","10 DISEMBER 2026","KHAMIS","KOTA BHARU","Grand Riverview Hotel")}
{loc("loc2",32.67,4.93,"venue_kt.jpg","19 DISEMBER 2026","SABTU","KUALA TERENGGANU","Duyong Marina Hotel &amp; Resort")}
<div id="sh3" class="midShade clip" data-start="37.6" data-duration="4.1" data-track-index="2"></div>
<div id="rm" class="clip" data-start="37.85" data-duration="3.85" data-track-index="5"><div class="k">YURAN PENDAFTARAN</div><div class="p">RM49</div><div id="rmb" class="b">BOLEH BAWA PASANGAN</div></div>
<div id="dimG" class="dim clip" data-start="41.7" data-duration="2.2" data-track-index="2"></div>
<div id="gift" class="clip" data-start="41.7" data-duration="2.2" data-track-index="5">
  <div class="hd" style="font-size:88px">HADIAH MENARIK<br><span class="y">MENANTI ANDA</span></div>
  <div class="row"><div class="g"><img id="g1" src="assets/img/g_moto.png" alt="" /></div><div class="g"><img id="g2" src="assets/img/g_fridge.png" alt="" /></div><div class="g"><img id="g3" src="assets/img/g_sofa.png" alt="" /></div></div>
  <div class="note">Tertakluk pada terma &amp; syarat</div>
</div>
<div id="sh4" class="midShade clip" data-start="43.9" data-duration="5.6" data-track-index="2"></div>
<div id="fin" class="clip" data-start="43.9" data-duration="5.6" data-track-index="5">
  <div id="f1" class="hd" style="font-size:150px">PANGGILAN <span class="y">AKHIR!</span></div>
  <div id="f2" class="l2">100 ORANG SAHAJA SETIAP LOKASI</div><br>
  <div id="f3" class="l3">DAFTAR SEKARANG</div>
</div>
<div id="dimE" class="dim clip" data-start="49.5" data-duration="3.5" data-track-index="2"></div>
<div id="endc" class="clip" data-start="49.5" data-duration="3.5" data-track-index="5">
  <img id="endLogo" src="assets/img/logo.png" alt="" />
  <div class="d"><span class="y">10 DIS</span> · KOTA BHARU</div>
  <div class="d"><span class="y">19 DIS</span> · KUALA TERENGGANU</div>
  <div class="cta">DAFTAR SEKARANG</div>
</div>
{S}
<audio id="aud" class="clip" src="assets/audio/mix.wav" data-start="0" data-duration="{DUR}" data-volume="1" data-track-index="10"></audio>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
const SH={json.dumps([[n,a,round(b-a,2)] for n,a,b in shots])};
SH.forEach(([n,a,d],i)=>tl.fromTo("#v_"+n,{{scale:1.0}},{{scale:1.05,duration:d,ease:"none"}},a));
// hook
tl.fromTo("#h1",{{opacity:0,scale:1.3}},{{opacity:1,scale:1,duration:0.22,ease:"power3.out"}},0.98);
tl.fromTo("#h2",{{opacity:0,scale:1.6}},{{opacity:1,scale:1,duration:0.26,ease:"back.out(2)"}},1.05);
tl.fromTo("#hookSub",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.35}},2.9);
tl.to("#hook",{{opacity:0,duration:0.2}},4.3); tl.to("#sh1",{{opacity:0,duration:0.2}},4.3);
tl.fromTo("#bajet",{{opacity:0,y:30}},{{opacity:1,y:0,duration:0.35,ease:"power3.out"}},11.64);
tl.to("#bajet",{{opacity:0,duration:0.2}},15.5);
tl.set("#ch1",{{opacity:0}},21.2); tl.set("#ch2",{{opacity:0}},21.2);
tl.fromTo("#ch1",{{opacity:0,y:30,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"back.out(2)"}},21.26);
tl.fromTo("#ch2",{{opacity:0,y:30,scale:0.9}},{{opacity:1,y:0,scale:1,duration:0.3,ease:"back.out(2)"}},22.67);
tl.to("#chips",{{opacity:0,duration:0.2}},28.4);
tl.fromTo("#loc1",{{opacity:0,x:-120}},{{opacity:1,x:0,duration:0.4,ease:"power3.out"}},28.85);
tl.to("#loc1",{{opacity:0,x:-120,duration:0.25,ease:"power2.in"}},32.42);
tl.fromTo("#loc2",{{opacity:0,x:120}},{{opacity:1,x:0,duration:0.4,ease:"power3.out"}},32.67);
tl.to("#loc2",{{opacity:0,duration:0.2}},37.4);
tl.fromTo("#rm .k",{{opacity:0,y:-14}},{{opacity:1,y:0,duration:0.3}},37.85);
tl.fromTo("#rm .p",{{opacity:0,scale:1.5}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2)"}},38.3);
tl.fromTo("#rmb",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.3}},39.5);
tl.fromTo("#gift .hd",{{opacity:0,y:-20}},{{opacity:1,y:0,duration:0.3}},41.72);
["#gift .g:nth-child(1)","#gift .g:nth-child(2)","#gift .g:nth-child(3)"].forEach((s,i)=>tl.fromTo(s,{{opacity:0,y:40,scale:0.85}},{{opacity:1,y:0,scale:1,duration:0.28,ease:"back.out(2)"}},41.85+i*0.15));
tl.fromTo("#gift .note",{{opacity:0}},{{opacity:1,duration:0.3}},42.3);
tl.fromTo("#f1",{{opacity:0,scale:1.4}},{{opacity:1,scale:1,duration:0.28,ease:"back.out(2)"}},43.92);
tl.fromTo("#f2",{{opacity:0,y:24}},{{opacity:1,y:0,duration:0.3,ease:"power3.out"}},44.6);
tl.fromTo("#f3",{{opacity:0,scale:0.7}},{{opacity:1,scale:1,duration:0.3,ease:"back.out(2.4)"}},47.98);
tl.to("#f3",{{scale:1.06,duration:0.25,yoyo:true,repeat:3,ease:"sine.inOut"}},48.4);
tl.fromTo("#endLogo",{{opacity:0,y:20}},{{opacity:1,y:0,duration:0.45}},49.55);
tl.fromTo("#endc .d",{{opacity:0,y:16}},{{opacity:1,y:0,duration:0.4,stagger:0.12}},49.75);
tl.fromTo("#endc .cta",{{opacity:0,scale:0.8}},{{opacity:1,scale:1,duration:0.35,ease:"back.out(2)"}},50.1);
document.querySelectorAll(".sub").forEach(el=>{{const s=parseFloat(el.dataset.start); tl.fromTo(el.querySelector(".cb"),{{opacity:0,y:10}},{{opacity:1,y:0,duration:0.12}},s);}});
window.__timelines["main"] = tl;
</script>
</body>
</html>'''
open('/home/user/test/openday-countdown/index.html','w').write(html); print("ok")
