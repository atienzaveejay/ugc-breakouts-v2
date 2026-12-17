/* Profile 2.0 v15: shared sample data and profile core. Same sample creator and numbers as v14 (@maria.makes.ugc, usual 3.1K). */
(function(){
var USUAL=3.1;
function PI(path,w){return "https://images.pexels.com/videos/"+path+"?auto=compress&cs=tinysrgb&w="+w;}
function PV(path){return "https://videos.pexels.com/video-files/"+path;}
var TOP=[
 {h:"POV: you finally found a moisturizer that doesn't pill",m:41,v:"128K",img:"5937419/pexels-photo-5937419.jpeg",vid:"5937419/5937419-sd_360_640_24fps.mp4",ago:"9 weeks ago"},
 {h:"3 things I stopped doing to my skin at night",m:27,v:"84K",img:"7593973/adolescent-adult-child-cute-7593973.jpeg",vid:"7593973/7593973-sd_360_640_24fps.mp4",ago:"11 weeks ago"},
 {h:"GRWM and the serum my mom keeps stealing",m:19,v:"59K",img:"12322643/adult-bathroom-bedroom-coffee-12322643.jpeg",vid:"12322643/12322643-sd_360_640_30fps.mp4",ago:"2 days ago"},
 {h:"Is your SPF actually enough? Let's check",m:14,v:"43K",img:"7467138/pexels-photo-7467138.jpeg",vid:"7467138/7467138-sd_360_640_25fps.mp4",ago:"5 days ago"}];
/* last 30 videos, oldest first: [multiple, title, gap before it] */
var L30=[[.9,"my 3 step night routine"],[1.2,"toner vs essence"],[.6,"what's in my makeup bag"],[.8,"empties: was it worth it"],[4.2,"POV: your skin after 2 weeks of this"],[1.0,"drugstore dupes part 2"],[.7,"rating my lip combos"],
 [5.6,"POV: the cleanser that fixed my texture",1],[.6,"desk to dinner makeup"],[1.3,"sunscreen I actually finish"],[.5,"ranking every primer I own"],[1.6,"my 5 minute morning routine"],[2.1,"skin barrier 101"],[.9,"night routine, no talking"],
 [9.0,"POV: you stop picking at your skin"],[1.1,"cleanser I keep going back to"],[.8,"lip oil swatches"],[4.8,"3 mistakes with retinol"],[1.4,"what I'd skip at Target"],[.4,"huge Sephora haul"],
 [11,"POV: the moisturizer under makeup test",1],[.8,"testing the viral blush"],[1.7,"bathroom shelf reset"],[.5,"hey guys, quick update"],[7.2,"the serum that replaced 3 products"],[1.1,"my skincare fridge tour"],[.7,"trying the 5 am routine"],
 [14,"Is your SPF actually enough? Let's check"],[1.0,"day 14 of using this"],[19,"GRWM and the serum my mom keeps stealing"]];
var THUMB={4:"8996171/pexels-photo-8996171.jpeg",7:"8131891/pexels-photo-8131891.jpeg",14:"7597966/pexels-photo-7597966.jpeg",17:"7191148/adult-aesthetician-applied-apply-7191148.jpeg",20:"12322665/pexels-photo-12322665.jpeg",24:"6925816/pexels-photo-6925816.jpeg",27:TOP[3].img,29:TOP[2].img};
function fmtK(k){return k>=10?Math.round(k)+"K":(Math.round(k*10)/10)+"K";}
function xs(m){return (m>=10?Math.round(m):m.toFixed(1))+"x";}
function wk(i){var a=29-i;return a===0?"latest":a===1?"1 video before":a+" videos ago";}
function q(s,r){return (r||document).querySelector(s);}
function qa(s,r){return [].slice.call((r||document).querySelectorAll(s));}
function W(s){return Math.max(260,Math.round(s.getBoundingClientRect().width));}
var reduce=matchMedia("(prefers-reduced-motion: reduce)").matches;
var FT=' font-family="Plus Jakarta Sans" font-size="13"';
function cls(m){return m>=3?"b":m>=.75?"a":"l";}
var B=document.body;

function countUp(el,to,suf,dur,cb,dec){el.setAttribute("aria-label",(dec?to.toFixed(dec):to)+suf);if(reduce){el.textContent=(dec?to.toFixed(dec):to)+suf;if(cb)cb(to);return;}var t0=null,id=(el._cu||0)+1;el._cu=id;
 function f(t){if(el._cu!==id)return;if(!t0)t0=t;var k=Math.min(1,(t-t0)/dur),e=1-Math.pow(1-k,3),n=dec?to*e:Math.max(1,Math.round(to*e));el.textContent=(dec?n.toFixed(dec):n)+suf;if(cb)cb(n);if(k<1)requestAnimationFrame(f);}
 el.textContent=(dec?(0).toFixed(dec):"1")+suf;requestAnimationFrame(f);}
function pop(el,delay){var t=el.textContent;el.setAttribute("aria-label",t);if(reduce)return;
 el.innerHTML=t.split("").map(function(c,i){return '<span class="dg" aria-hidden="true" style="animation-delay:'+(delay+i*45)+'ms">'+(c===" "?"&nbsp;":c)+'</span>';}).join("");}
var I_SAVE='<svg viewBox="0 0 24 24"><path class="i" d="M12 4v11M7.5 10.5L12 15l4.5-4.5M5 19h14"/></svg>',
 I_LINK='<svg viewBox="0 0 24 24"><path class="i" d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
 I_SHARE='<svg viewBox="0 0 24 24"><path class="i" d="M12 15V4M7.5 8.5L12 4l4.5 4.5M5 13v6a1 1 0 0 0 1 1h12a1 1 0 0 0 1-1v-6"/></svg>',
 CHK='<svg class="chk" viewBox="0 0 24 24" width="18" height="18"><path class="i" d="M5 12.5l4.5 4.5L19 7.5"/></svg>';
function swap(lab,h){lab.classList.add("out");setTimeout(function(){lab.innerHTML=h;lab.classList.remove("out");},160);}
function flashDone(b,idle,done){if(b._busy)return;b._busy=true;var lab=q(".lab2",b);swap(lab,CHK+done);setTimeout(function(){swap(lab,idle);b._busy=false;},1800);}

/* ---------- shell parts shared by every version ---------- */
var SIDE='<nav class="dside" aria-label="App"><div class="lg">UGC<b>Breakouts</b></div><a class="dside-up">Upgrade</a>'+
 '<a class="it"><svg viewBox="0 0 24 24"><path d="M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/></svg>Home</a>'+
 '<a class="it"><svg viewBox="0 0 24 24"><path d="M12 3c1 3 4 4.5 4 8.5a4 4 0 0 1-8 0c0-2 1-3 1-3s.5 1.5 2 1.5c0-3-1-4.5 1-7z"/></svg>Breakouts</a>'+
 '<a class="it"><svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>Script</a>'+
 '<a class="it"><svg viewBox="0 0 24 24"><path d="M7 4h10v16l-5-3.6L7 20z"/></svg>Library</a>'+
 '<a class="it on"><span class="dav">M</span>Your TikTok profile</a></nav>';
var PNAV='<nav class="pnav" aria-label="App"><span><svg viewBox="0 0 24 24"><path d="M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/></svg>Home</span><span><svg viewBox="0 0 24 24"><path d="M12 3c1 3 4 4.5 4 8.5a4 4 0 0 1-8 0c0-2 1-3 1-3s.5 1.5 2 1.5c0-3-1-4.5 1-7z"/></svg>Breakouts</span><span><svg viewBox="0 0 24 24"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>Script</span><span><svg viewBox="0 0 24 24"><path d="M7 4h10v16l-5-3.6L7 20z"/></svg>Library</span></nav>';
var SHEET='<div class="dim"></div><div class="sheet ss" role="dialog" aria-modal="true" aria-label="Share"><div class="grab"></div>'+
 '<div class="shd"><h3 id="shT">Share</h3><button class="xb" data-act="close" aria-label="Close"><svg viewBox="0 0 24 24"><path class="i" d="M6 6l12 12M18 6L6 18"/></svg></button></div>'+
 '<div class="fmt" role="tablist"><button data-f="916" class="on" role="tab">Story 9:16</button><button data-f="11" role="tab">Square 1:1</button></div>'+
 '<div class="stage" id="stage"></div>'+
 '<div class="shb"><button class="btn1" data-act="save"><span class="lab2">'+I_SAVE+'Save image</span></button><button class="btn2" data-act="copy"><span class="lab2">'+I_LINK+'Copy link</span></button></div>'+
 '<p class="shnote">The link opens this card on ugcbreakouts.com.</p></div>';

/* ---------- core sections ---------- */
function coreHTML(o){
 var ovr='';
 if(o.big41)ovr+='<div class="card big"><div class="t"><span>My biggest breakout</span><p class="n tn"><span class="pop">41x</span><small>my usual</small></p><p class="tn">128K views. I usually get 3.1K.</p></div><video muted loop playsinline autoplay preload="metadata" poster="'+PI(TOP[0].img,200)+'" src="'+PV(TOP[0].vid)+'"></video></div>';
 ovr+='<div class="card score"><div class="ring"><svg viewBox="0 0 96 96"><circle cx="48" cy="48" r="40" fill="none" stroke="#efe7e1" stroke-width="10"/><circle class="arc" cx="48" cy="48" r="40" fill="none" stroke="#171312" stroke-width="10" stroke-linecap="round"/></svg><p><b class="tn pop">87</b><span>of 100</span></p></div>'+
  '<div class="lv"><span>My Breakout Score</span><b>Breakout Creator</b><em>&uarr; Up 6 this month</em></div><div class="prog"><div class="bar"><i></i></div><p><span>13 points to Viral Pro</span><span class="tn">100</span></p></div></div>';
 var br='<section class="part" data-sec="br"><h2>My top breakouts</h2><div class="tbk">'+TOP.map(function(x,k){return '<div class="card bk"><button class="cv" aria-label="Play '+x.h+'"><img alt="" loading="lazy" src="'+PI(x.img,400)+'"><video muted loop playsinline preload="none" data-src="'+PV(x.vid)+'"></video><span class="x tn">'+x.m+'x<small>my usual</small></span></button><div class="bd"><span class="tn">'+x.v+' views · '+x.ago+'</span><b>"'+x.h+'"</b></div></div>';}).join("")+'</div></section>';
 var l30='<section class="part" data-sec="l30"><h2>My last 30 videos</h2><div class="card kc"><div class="kh"><div class="t"><span>Broke out (3x my usual or more)</span><b class="tn pop">8 of 30</b></div><span class="tr">&uarr; 4 in the last 10</span></div>'+
  '<svg class="ch c30" id="ch-30" role="img" aria-label="My last 30 videos against my usual, oldest first. 8 broke out, the biggest 19x."></svg><p class="ro" id="ro-g">Dashed line is my usual. Tap a video.</p></div></section>';
 var ww='<div class="card ww"><div class="r"><div><span>Hook</span><br><b>POV hooks</b></div><em class="tn">3.8x<small>my usual</small></em></div><div class="r"><div><span>Topic</span><br><b>Moisturizer</b></div><em class="tn">3.1x<small>my usual</small></em></div><div class="r"><div><span>Format</span><br><b>Voiceover with product demo</b></div><em class="tn">2.6x<small>my usual</small></em></div></div>';
 var nx=o.next===false?'<section class="part" data-sec="nx"><h2>What works for me</h2>'+ww+'</section>':
  '<section class="part" data-sec="nx"><h2>My next video</h2><div class="nxw"><div class="card nx"><div class="top"><img alt="" src="'+PI(TOP[0].img,160)+'"><div><span>Hook to try, built like my 41x video</span><p class="hk" id="nxh">"POV: the moisturizer that finally survives my makeup"</p></div></div>'+
  '<ul><li><span>Format</span><b>Voiceover demo</b></li><li><span>Topic</span><b>Moisturizer</b></li><li><span>Length</span><b>15 to 25s</b></li><li><span>Post it</span><b>Tuesday, 7 PM</b></li></ul>'+
  '<div class="acts"><button class="btn1"><svg viewBox="0 0 24 24"><path class="i" d="M4 20h4L19 9l-4-4L4 16z"/><path class="i" d="M13.5 6.5l4 4"/></svg>Write this script</button><button class="btn2" data-act="idea"><svg viewBox="0 0 24 24"><path class="i" d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3M18 3v4h-4M6 21v-4h4"/></svg>Another hook</button></div></div>'+ww+'</div></section>';
 return {ovr:ovr,core:br+l30+nx+'<p class="fine">Profile 2.0 v15 mock, 18 Dec. All numbers are sample data. Sample videos from Pexels.</p>'};
}

function bars30(){var s=q("#ch-30");if(!s)return;var w=W(s),h=180,top=8,base=136,n=L30.length,step=w/n,bw=Math.max(7,Math.min(18,step*.72)),
  up=function(m){return base-Math.log(m)/Math.log(22)*(base-top);},g="";
 L30.forEach(function(v,i){var m=v[0],cx=i*step+step/2,c=cls(m),y0,y1;
  if(m>=1){y0=Math.min(up(m),base-4);y1=base;}else{y0=base;y1=base+Math.max(4,(1-m)*40);}
  g+='<g class="col" data-v="'+i+'" style="cursor:pointer"><rect x="'+(cx-step/2)+'" y="0" width="'+step+'" height="'+h+'" fill="transparent"/>';
  g+='<rect class="bar" x="'+(cx-bw/2)+'" y="'+y0+'" width="'+bw+'" height="'+(y1-y0)+'" rx="4" fill="'+(c==="b"?"#d8304a":c==="a"?"#ddd3cb":"#ebe4de")+'" style="transform-origin:'+cx+'px '+base+'px;--d:'+(200+i*18)+'ms"/></g>';});
 g+='<line x1="0" x2="'+w+'" y1="'+base+'" y2="'+base+'" stroke="#171312" stroke-width="1.25" stroke-dasharray="4 3" pointer-events="none"/>';
 g+='<text x="0" y="'+(h-2)+'"'+FT+' fill="#9a908b">30 videos ago</text><text x="'+w+'" y="'+(h-2)+'" text-anchor="end"'+FT+' fill="#9a908b">latest</text>';
 s.setAttribute("viewBox","0 0 "+w+" "+h);s.innerHTML=g;
 s.onclick=s.onpointermove=function(e){var c=e.target.closest(".col");if(c)pickV(+c.dataset.v);};s.onpointerleave=function(){s.classList.remove("pick");};}
function pickV(i){var s=q("#ch-30");s.classList.add("pick");qa(".col",s).forEach(function(c){q(".bar",c).classList.toggle("sel",+c.dataset.v===i);});var v=L30[i];
 q("#ro-g").innerHTML='<b>'+v[1]+'</b>: '+xs(v[0])+' my usual, '+fmtK(v[0]*USUAL)+' views, '+wk(i)+'.';}

var IDEAS=["POV: the moisturizer that finally survives my makeup","POV: you stopped layering 6 products and your skin calmed down","POV: the 3 dollar moisturizer my derm told me to buy"],ii=0;
function nextIdea(){var h=q("#nxh");if(!h)return;h.classList.add("out");setTimeout(function(){ii=(ii+1)%IDEAS.length;h.textContent='"'+IDEAS[ii]+'"';h.classList.remove("out");},170);}

/* ---------- share sheet ---------- */
var OPTS={},FMT="916",lastFocus=null;
function renderStage(){var st=q("#stage");st.innerHTML=OPTS.share(FMT);var c=q(".scard",st);if(c&&FMT==="11")c.classList.add("sq");
 qa(".fmt button").forEach(function(b){b.classList.toggle("on",b.dataset.f===FMT);});if(OPTS.afterShare)OPTS.afterShare(st,FMT);}
function openShare(){lastFocus=document.activeElement;renderStage();B.classList.add("o-share");var ss=q(".ss");ss.classList.remove("sheet-in");void ss.offsetWidth;ss.classList.add("sheet-in");setTimeout(function(){q(".ss .xb").focus({preventScroll:true});},60);}
function closeShare(){B.classList.remove("o-share");if(OPTS.onClose)OPTS.onClose();if(lastFocus)lastFocus.focus({preventScroll:true});}

function start(o){OPTS=o;
 var shell=q(".shell");shell.insertAdjacentHTML("afterbegin",SIDE);shell.insertAdjacentHTML("beforeend",PNAV);B.insertAdjacentHTML("beforeend",SHEET);
 var c=coreHTML(o);q("#ovr").innerHTML=c.ovr;q("#core").outerHTML=c.core;
 var C=2*Math.PI*40,arc=q(".ring .arc");arc.style.setProperty("--full",C);arc.setAttribute("stroke-dasharray",C);arc.setAttribute("stroke-dashoffset",C*(1-.87));
 B.classList.add("loading");bars30();
 var lw=innerWidth;addEventListener("resize",function(){if(innerWidth===lw)return;lw=innerWidth;bars30();if(o.resize)o.resize();});
 document.addEventListener("click",function(e){var t=e.target;
  if(t.closest("[data-act=share]")){if(o.beforeShare)o.beforeShare(openShare);else openShare();return;}
  if(t.closest("[data-act=close]")||t.classList.contains("dim")){closeShare();return;}
  var f=t.closest(".fmt button");if(f){FMT=f.dataset.f;renderStage();return;}
  var sv=t.closest("[data-act=save]");if(sv){flashDone(sv,I_SAVE+"Save image","Saved to Photos");return;}
  var cp=t.closest("[data-act=copy]");if(cp){flashDone(cp,I_LINK+"Copy link","Link copied");return;}
  if(t.closest("[data-act=idea]")){nextIdea();return;}
  var cv=t.closest(".bk .cv");if(cv){var v=q("video",cv);if(cv.classList.contains("playing")){v.pause();cv.classList.remove("playing");}else{if(!v.src)v.src=v.dataset.src;v.play().then(function(){cv.classList.add("playing");}).catch(function(){});}return;}
  var tb=t.closest(".tabs a");if(tb){var s=q('.part[data-sec="'+tb.dataset.sec+'"]');if(s)s.scrollIntoView({behavior:reduce?"auto":"smooth"});return;}
 });
 addEventListener("keydown",function(e){if(e.key==="Escape"&&B.classList.contains("o-share"))closeShare();});
 var links=qa(".tabs a");addEventListener("scroll",function(){var off=q(".tabs").getBoundingClientRect().bottom+40,cur=links[0];links.forEach(function(a){var s=q('.part[data-sec="'+a.dataset.sec+'"]');if(s&&s.getBoundingClientRect().top<off)cur=a;});links.forEach(function(a){a.classList.toggle("on",a===cur);});},{passive:true});
 setTimeout(function(){B.classList.remove("loading");qa(".pop").forEach(function(el,i){pop(el,120+i*70);});},reduce?0:600);
 if(o.init)o.init();
 var h=location.hash;
 if(h==="#share"||h==="#square"){if(h==="#square")FMT="11";setTimeout(function(){if(o.beforeShare&&!reduce)o.beforeShare(openShare,true);else openShare();},reduce?0:(o.shareDelay||400));}
}
window.V15={USUAL:USUAL,TOP:TOP,L30:L30,THUMB:THUMB,PI:PI,PV:PV,fmtK:fmtK,xs:xs,q:q,qa:qa,reduce:reduce,countUp:countUp,pop:pop,swap:swap,flashDone:flashDone,CHK:CHK,I_SHARE:I_SHARE,start:start,openShare:openShare,closeShare:closeShare,
 brand:function(){return '<p class="brand"><i>UGC Breakouts</i><span>ugcbreakouts.com</span></p>';}};
})();
