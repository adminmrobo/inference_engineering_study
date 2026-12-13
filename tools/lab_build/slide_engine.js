/* 연구실 발표판 엔진 — easy_guide(3주차 쉬운 가이드) 양식을 옮겨 음성 · 지식 색인 창을 더함 */
/* ===== 도우미 ===== */
var REDUCE=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function $(s,r){return (r||document).querySelector(s)}
function $$(s,r){return Array.prototype.slice.call((r||document).querySelectorAll(s))}
function rng(a){return function(){a|=0;a=a+0x6D2B79F5|0;var t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
function gauss(r){var u=0;while(!u)u=r();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*r())}
function clamp(x,a,b){return Math.max(a,Math.min(b,x))}
function fmt(x,n){return Number(x).toLocaleString('ko-KR',{minimumFractionDigits:n||0,maximumFractionDigits:n||0})}
var FONT='"IBM Plex Sans KR",system-ui,sans-serif';
var C={bg:'#0d0e16',panel:'#1c1e2d',panel2:'#25283a',rule:'#363a52',text:'#eceaf3',muted:'#9d9bb8',stain:'#d672d6',gfp:'#5ee39c',eye:'#f0604d',amber:'#f1b646',info:'#82b8ff',fly:'#ef5b5b',robo:'#57d0dc'};
var SCALE=1;
function ctx2(cv){if(!cv)return null;var w=+cv.getAttribute('width'),h=+cv.getAttribute('height');if(!cv.dataset.w){cv.dataset.w=w;cv.dataset.h=h;cv.style.width='100%';cv.style.maxWidth=w+'px';cv.style.height='auto';cv.style.aspectRatio=w+'/'+h}
  w=+cv.dataset.w;h=+cv.dataset.h;var k=Math.min(3,(window.devicePixelRatio||1)*Math.max(1,SCALE));if(cv.width!==Math.round(w*k)){cv.width=Math.round(w*k);cv.height=Math.round(h*k)}
  var x=cv.getContext('2d');x.setTransform(k,0,0,k,0,0);x.W=w;x.H=h;x.fillStyle=C.bg;x.fillRect(0,0,w,h);return x}
function T(x,s,X,Y,col,size,al,wt){x.fillStyle=col||C.text;x.font=(wt||400)+' '+(size||14)+'px '+FONT;x.textAlign=al||'left';x.textBaseline='middle';x.fillText(s,X,Y)}
function RR(x,X,Y,w,h,r){x.beginPath();if(x.roundRect)x.roundRect(X,Y,w,h,r);else x.rect(X,Y,w,h)}
function kp(el,arr){el.innerHTML=arr.map(function(k){return '<div class="kpi"><b class="'+(k[2]||'')+'">'+k[0]+'</b><span>'+k[1]+'</span></div>'}).join('')}
function press(btns,on){btns.forEach(function(b){b.setAttribute('aria-pressed',b===on?'true':'false')})}
function stamp(x,s){x.save();x.font='700 11px '+FONT;var w=x.measureText(s).width+14;RR(x,x.W-w-8,8,w,20,10);x.fillStyle='rgba(241,182,70,.14)';x.fill();x.strokeStyle='rgba(241,182,70,.7)';x.stroke();x.fillStyle=C.amber;x.textBaseline='middle';x.textAlign='left';x.fillText(s,x.W-w-1,18);x.restore()}

/* ===== 캐릭터 ===== */
function fillCast(){$$('img[data-who]').forEach(function(i){var k=i.dataset.who+'_'+(i.dataset.mood||'');k=(SPRITE_ALIAS[k]||k);i.src=SPRITE[k]||SPRITE[SPRITE_ALIAS[i.dataset.who+'_front']]||'';i.setAttribute('aria-hidden','true')})}


/*MODS*/
/* ===== 슬라이드 엔진 ===== */
var SL=$$('.slide'),cur=0,noteOn=false,lastMain=0;
var mainList=SL.filter(function(s){return !s.classList.contains('appx')}),appList=SL.filter(function(s){return s.classList.contains('appx')});
function label(s){var a=appList.indexOf(s);return a>=0?'A'+(a+1):String(mainList.indexOf(s)+1)}
SL.forEach(function(s){var keys=(s.dataset.terms||'').split(',').filter(function(k){return TERM[k]});
  if(keys.length){s.classList.add('hasterms');var d=document.createElement('div');d.className='terms';d.innerHTML=keys.map(function(k){var t=TERM[k];return '<span class="term"><b>'+t[0]+'</b> <i>'+t[1]+'</i> · '+t[2]+'</span>'}).join('');s.appendChild(d)}
  var f=document.createElement('div');f.className='foot';f.innerHTML='<span>'+(s.dataset.sec?s.dataset.sec+' · ':'')+DECK.foot+' · '+(s.classList.contains('appx')?'부록 '+(appList.indexOf(s)+1)+' / '+appList.length:(mainList.indexOf(s)+1)+' / '+mainList.length)+'</span>';s.appendChild(f)});
function fit(){var vw=window.innerWidth,vh=window.innerHeight-(window.innerWidth<700?52:0);SCALE=Math.min(vw/1280,vh/720)*0.98;$('#stage').style.transform='scale('+SCALE+')';show(cur,true)}
function show(i,keep){cur=clamp(i,0,SL.length-1);var s=SL[cur];SL.forEach(function(x,j){x.classList.toggle('on',j===cur)});TICK=null;
  if(!s.classList.contains('appx'))lastMain=cur;
  (s.dataset.mod||'').split(',').forEach(function(m){if(m&&MOD[m]){try{MOD[m](s)}catch(e){console.error(e)}}});
  var ap=s.classList.contains('appx');$('#num').textContent=ap?'부록 '+(appList.indexOf(s)+1)+' / '+appList.length:label(s)+' / '+mainList.length;
  $('#bar').style.width=ap?((appList.indexOf(s)+1)/appList.length*100)+'%':((mainList.indexOf(s)+1)/mainList.length*100)+'%';$('#bar').style.background=ap?'var(--info)':'var(--gfp)';
  $('#notes').innerHTML='<b>노트 · '+label(s)+'. '+s.dataset.title+'</b><br>'+(s.dataset.note||'');
  if(!keep){try{history.replaceState(null,'','#s'+(cur+1))}catch(e){}}if(window.AUD)AUD.stop();}
function go(d){show(cur+d)}
function goId(id){var el=document.getElementById(id);if(el)show(SL.indexOf(el))}
$('#prev').onclick=function(){go(-1)};$('#next').onclick=function(){go(1)};
$('#noteBtn').onclick=function(){noteOn=!noteOn;$('#notes').hidden=!noteOn;this.setAttribute('aria-pressed',noteOn)};
function tocBtn(s){return '<button data-i="'+SL.indexOf(s)+'"><span>'+label(s)+'</span>'+s.dataset.title+'</button>'}
$('#tocGrid').innerHTML='<div style="grid-column:1/-1;color:var(--gfp);font-weight:700">본편 '+mainList.length+'장</div>'+mainList.map(tocBtn).join('')+'<div style="grid-column:1/-1;color:var(--info);font-weight:700;margin-top:10px">부록</div>'+appList.map(tocBtn).join('');
$('#tocGrid').onclick=function(e){var b=e.target.closest('[data-i]');if(b){show(+b.dataset.i);$('#toc').hidden=true}};
$('#tocBtn').onclick=function(){$('#toc').hidden=!$('#toc').hidden};
$('#glList').innerHTML=Object.keys(TERM).map(function(k){var t=TERM[k];return '<div><b>'+t[1]+'</b><i>'+t[0]+'</i><span>'+t[2]+'</span></div>'}).join('');
$('#glBtn').onclick=function(){$('#gloss').hidden=!$('#gloss').hidden};$('#glClose').onclick=function(){$('#gloss').hidden=true};
$('#fsBtn').onclick=function(){var el=document.documentElement;try{if(document.fullscreenElement)document.exitFullscreen();else if(el.requestFullscreen)el.requestFullscreen().catch(function(){})}catch(e){}};
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('[data-go],.applink.back');if(!a)return;e.preventDefault();if(a.classList.contains('back'))show(lastMain);else goId(a.dataset.go)});
document.addEventListener('keydown',function(e){if(e.target.tagName==='INPUT'&&e.target.type==='number')return;if(e.target.tagName==='SELECT')return;var k=e.key;
  if(k==='ArrowRight'||k==='PageDown'||(k===' '&&e.target.tagName!=='BUTTON')){e.preventDefault();go(1)}else if(k==='ArrowLeft'||k==='PageUp'){e.preventDefault();go(-1)}
  else if(k==='Home')show(0);else if(k==='End')show(mainList.length-1);else if(k==='n'||k==='N')$('#noteBtn').click();else if(k==='t'||k==='T')$('#tocBtn').click();else if(k==='g'||k==='G')$('#glBtn').click();else if(k==='f'||k==='F')$('#fsBtn').click();else if(k==='v'||k==='V')$('#audBtn').click();else if(k==='Escape'){$('#toc').hidden=true;$('#gloss').hidden=true;if($('#kgPanel'))$('#kgPanel').hidden=true}});
var tx=null;$('#viewport').addEventListener('touchstart',function(e){tx=e.touches[0].clientX},{passive:true});$('#viewport').addEventListener('touchend',function(e){if(tx===null)return;var dx=e.changedTouches[0].clientX-tx;if(Math.abs(dx)>60&&!(e.target.closest&&e.target.closest('input')))go(dx<0?1:-1);tx=null},{passive:true});
window.addEventListener('resize',fit);
window.addEventListener('hashchange',function(){var m=/^#s(\d+)$/.exec(location.hash);if(m)show(+m[1]-1,true)});
var LT=0;function loop(ts){var dt=LT?Math.min(.05,(ts-LT)/1000):.016;LT=ts;if(TICK)TICK(dt);requestAnimationFrame(loop)}
fillCast();
var h=/^#s(\d+)$/.exec(location.hash);cur=h?+h[1]-1:0;fit();requestAnimationFrame(loop);


/* ===== 음성 (직접 만든 음성 파일이 있으면 그것을, 없으면 브라우저 음성으로 임시 재생) ===== */
var AUD=(function(){var a=null,on=false,btn=null;
  function txt(s){var d=document.createElement('div');d.innerHTML=s.dataset.note||'';return (s.dataset.title||'')+'. '+d.textContent}
  function mark(v){on=v;if(btn){btn.setAttribute('aria-pressed',v?'true':'false');btn.textContent=v?'■ 음성 멈춤':'🔊 음성'}}
  function stop(){if(a){try{a.pause()}catch(e){}a=null}try{if(window.speechSynthesis)speechSynthesis.cancel()}catch(e){}mark(false)}
  function tts(s){try{if(!window.speechSynthesis){mark(false);return}var u=new SpeechSynthesisUtterance(txt(s));u.lang='ko-KR';u.rate=1.02;u.onend=function(){mark(false)};speechSynthesis.cancel();speechSynthesis.speak(u);mark(true);$('#audSrc').textContent='브라우저 음성(임시)'}catch(e){mark(false)}}
  function play(){var s=SL[cur],n=cur+1;stop();a=new Audio(DECK.audio+'s'+(n<10?'0':'')+n+'.mp3');a.onended=function(){mark(false)};a.onerror=function(){a=null;tts(s)};
    var p=a.play();if(p&&p.catch)p.catch(function(){if(a){a=null;tts(s)}});mark(true);$('#audSrc').textContent='음성 파일'}
  function init(){btn=$('#audBtn');if(!btn)return;btn.onclick=function(){if(on)stop();else play()}}
  return {init:init,stop:stop,play:play}})();
AUD.init();
if($('#kgBtn'))$('#kgBtn').onclick=function(){$('#kgPanel').hidden=!$('#kgPanel').hidden};
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('[data-open-kg]');if(b){e.preventDefault();$('#kgPanel').hidden=false}});
if($('#kgClose'))$('#kgClose').onclick=function(){$('#kgPanel').hidden=true};
window.addEventListener('hashchange',function(){if(/^#s\d+$/.test(location.hash)&&$('#kgPanel'))$('#kgPanel').hidden=true});
