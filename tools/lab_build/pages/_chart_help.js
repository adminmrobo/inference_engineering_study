
var C=L.C,F=L.FONT||'"IBM Plex Sans KR",system-ui,sans-serif',fit=L.fit,grid=L.grid,stamp=L.stamp;
function f(v,d){return Number(v).toLocaleString('ko-KR',{maximumFractionDigits:d==null?1:d})}
function hbars(cv,H0,rows,o){o=o||{};var nw=(cv.clientWidth||cv.parentElement.clientWidth||600)<480,H=nw?Math.max(H0,30+rows.length*(Math.min(30,(H0-40)/rows.length)+24)):H0,W=fit(cv,H),x=cv.getContext('2d');x.clearRect(0,0,W,H);grid(x,W,H);
  var L0=nw?12:(o.l||128),R=W-16,T=nw?22:10,step=nw?(H-T-30)/rows.length:0,bh=nw?Math.min(30,step-22):Math.min(34,(H-T-30)/rows.length-10),mx=o.max||100;
  rows.forEach(function(r,i){var y=nw?T+i*step:T+i*(bh+10);x.fillStyle=r.hi?C.text:C.muted;x.font=(r.hi?'700 ':'')+(nw?'12px ':'13px ')+F;x.textAlign=nw?'left':'right';x.fillText(r.lab,nw?L0:L0-8,nw?y-5:y+bh/2+4);var acc=0;
    r.parts.forEach(function(p){var w=(R-L0)*p[0]/mx;x.fillStyle=p[1];x.globalAlpha=r.hi===false?.45:1;x.fillRect(L0+(R-L0)*acc/mx,y,w,bh);x.globalAlpha=1;var lb=p[2]!=null?p[2]:f(p[0]);if(w>34&&lb!==''&&p[3]!==false){x.font='700 12px '+F;if(x.measureText(lb).width<w-6){x.fillStyle='#fff';x.textAlign='center';x.fillText(lb,L0+(R-L0)*acc/mx+w/2,y+bh/2+4);}}acc+=p[0];});
    if(r.tail){x.fillStyle=C.text;x.font='700 12px '+F;x.textAlign='left';var tw=x.measureText(r.tail).width;x.fillText(r.tail,Math.min(R-tw,L0+(R-L0)*acc/mx+6),y+bh/2+4);}});
  x.strokeStyle=C.rule;x.beginPath();x.moveTo(L0,T-4);x.lineTo(L0,H-18);x.stroke();if(o.xl){x.fillStyle=C.muted;var fs=12;x.font=fs+'px '+F;while(fs>9&&x.measureText(o.xl).width>W-16){fs--;x.font=fs+'px '+F;}x.textAlign='center';x.fillText(o.xl,(L0+R)/2,H-4);}return {x:x,W:W};}
/* 선 그래프: xs=[라벨], ser=[{n,c,v:[...],dash}] */
function lines(cv,H0,xs,ser,o){o=o||{};var H=H0+ser.length*16,W=fit(cv,H),x=cv.getContext('2d');x.clearRect(0,0,W,H);grid(x,W,H);var nw=W<480,L0=nw?40:60,R=W-(nw?12:20),T=36+ser.length*16+8,B=H-34,mn=o.min||0,mx=o.max;
  if(mx==null){mx=0;ser.forEach(function(s){s.v.forEach(function(v){if(v!=null&&v>mx)mx=v})});mx*=1.1;}
  function X(i){return xs.length<2?(L0+R)/2:L0+(R-L0)*i/(xs.length-1)}function Y(v){return B-(B-T)*(v-mn)/(mx-mn)}
  x.strokeStyle=C.rule;x.lineWidth=1;x.beginPath();x.moveTo(L0,T-6);x.lineTo(L0,B);x.lineTo(R,B);x.stroke();
  x.fillStyle=C.muted;x.font='11px '+F;x.textAlign='right';for(var k=0;k<=4;k++){var v=mn+(mx-mn)*k/4;x.fillText(o.yf?o.yf(v):f(v,1),L0-4,Y(v)+4);x.strokeStyle='rgba(91,104,116,.12)';x.beginPath();x.moveTo(L0,Y(v));x.lineTo(R,Y(v));x.stroke();}
  x.textAlign='center';xs.forEach(function(t,i){if(!nw||xs.length<=9||i%2===0)x.fillText(t,X(i),B+16);});
  if(o.mark!=null){x.strokeStyle=C.amber;x.setLineDash([4,4]);x.beginPath();x.moveTo(X(o.mark),T-6);x.lineTo(X(o.mark),B);x.stroke();x.setLineDash([]);}
  ser.forEach(function(s,si){x.strokeStyle=s.c;x.lineWidth=2.5;x.setLineDash(s.dash?[6,5]:[]);x.beginPath();var st=false;s.v.forEach(function(v,i){if(v==null)return;if(!st){x.moveTo(X(i),Y(v));st=true}else x.lineTo(X(i),Y(v));});x.stroke();x.setLineDash([]);
    s.v.forEach(function(v,i){if(v==null)return;x.fillStyle=s.c;x.beginPath();x.arc(X(i),Y(v),3.5,0,7);x.fill();});
    var ly=40+si*16;x.fillStyle=s.c;x.fillRect(12,ly-6,14,4);x.font='700 12px '+F;x.textAlign='left';x.fillText(s.n+(s.dash?' (점선)':''),32,ly);});
  if(o.yl){x.fillStyle=C.muted;x.font='11px '+F;x.textAlign='left';x.fillText('세로: '+o.yl,12,18);}
  if(o.xl){x.fillStyle=C.muted;x.font='11px '+F;x.textAlign='center';x.fillText(o.xl,(L0+R)/2,H-4);}return {x:x,W:W};}
