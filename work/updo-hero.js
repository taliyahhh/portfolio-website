/* Updo Clip hero: one round replayed across the Blynk app, the bag charm and the clip.
   Behavior follows updo-clips.cpp (bag charm) and updo_clip_esp32.ino (clip):
   Blynk V0 start/stop, V1-V3 flash color (previews on set), V4 deck, V5/V6 score and passes;
   the bag charm button also starts a round, and a 2nd press stops it early. */
(function(){
  var F=[0, 0, 0, 0, 0, 0, 0, 95, 0, 0, 0, 7, 0, 7, 0, 20, 127, 20, 127, 20, 36, 42, 127, 42, 18, 35, 19, 8, 100, 98, 54, 73, 86, 32, 80, 0, 8, 7, 3, 0, 0, 28, 34, 65, 0, 0, 65, 34, 28, 0, 42, 28, 127, 28, 42, 8, 8, 62, 8, 8, 0, 128, 112, 48, 0, 8, 8, 8, 8, 8, 0, 0, 96, 96, 0, 32, 16, 8, 4, 2, 62, 81, 73, 69, 62, 0, 66, 127, 64, 0, 114, 73, 73, 73, 70, 33, 65, 73, 77, 51, 24, 20, 18, 127, 16, 39, 69, 69, 69, 57, 60, 74, 73, 73, 49, 65, 33, 17, 9, 7, 54, 73, 73, 73, 54, 70, 73, 73, 41, 30, 0, 0, 20, 0, 0, 0, 64, 52, 0, 0, 0, 8, 20, 34, 65, 20, 20, 20, 20, 20, 0, 65, 34, 20, 8, 2, 1, 89, 9, 6, 62, 65, 93, 89, 78, 124, 18, 17, 18, 124, 127, 73, 73, 73, 54, 62, 65, 65, 65, 34, 127, 65, 65, 65, 62, 127, 73, 73, 73, 65, 127, 9, 9, 9, 1, 62, 65, 65, 81, 115, 127, 8, 8, 8, 127, 0, 65, 127, 65, 0, 32, 64, 65, 63, 1, 127, 8, 20, 34, 65, 127, 64, 64, 64, 64, 127, 2, 28, 2, 127, 127, 4, 8, 16, 127, 62, 65, 65, 65, 62, 127, 9, 9, 9, 6, 62, 65, 81, 33, 94, 127, 9, 25, 41, 70, 38, 73, 73, 73, 50, 3, 1, 127, 1, 3, 63, 64, 64, 64, 63, 31, 32, 64, 32, 31, 63, 64, 56, 64, 63, 99, 20, 8, 20, 99, 3, 4, 120, 4, 3, 97, 89, 73, 77, 67, 0, 127, 65, 65, 65, 2, 4, 8, 16, 32, 0, 65, 65, 65, 127, 4, 2, 1, 2, 4, 64, 64, 64, 64, 64, 0, 3, 7, 8, 0, 32, 84, 84, 120, 64, 127, 40, 68, 68, 56, 56, 68, 68, 68, 40, 56, 68, 68, 40, 127, 56, 84, 84, 84, 24, 0, 8, 126, 9, 2, 24, 164, 164, 156, 120, 127, 8, 4, 4, 120, 0, 68, 125, 64, 0, 32, 64, 64, 61, 0, 127, 16, 40, 68, 0, 0, 65, 127, 64, 0, 124, 4, 120, 4, 120, 124, 8, 4, 4, 120, 56, 68, 68, 68, 56, 252, 24, 36, 36, 24, 24, 36, 36, 24, 252, 124, 8, 4, 4, 8, 72, 84, 84, 84, 36, 4, 4, 63, 68, 36, 60, 64, 64, 32, 124, 28, 32, 64, 32, 28, 60, 64, 48, 64, 60, 68, 40, 16, 40, 68, 76, 144, 144, 144, 124, 68, 100, 84, 76, 68, 0, 8, 54, 65, 0, 0, 0, 119, 0, 0, 0, 65, 54, 8, 0, 2, 1, 2, 4, 2];
  var PINK="#ff69b4", GREEN="#00c85a", WHITE="#ffffff";
  var root=document.querySelector(".updo-hero"); if(!root) return;
  var q=function(s){return root.querySelector(s);};
  var cv=q("canvas.uh-big"), g=cv.getContext("2d"), mini=q("canvas.uh-mini").getContext("2d"); mini.imageSmoothingEnabled=false;
  var bow=q(".uh-bow"), res=q(".uh-res"), phone=q(".bl"), tap=q(".bl-tap"),
      sw=q(".bl-btn"), sel=q(".bl-sel b"), menu=q(".bl-menu"), pick=q(".bl-pick"), rgb=q(".bl-rgb"), sw2=q(".bl-swatch"),
      vs=q(".bl-score"), vp=q(".bl-pass"), led=q(".ch-led"), cbtn=q(".ch-btn"), note=q(".ch-note"), log=q(".uh-log");
  function txt(s,x,y,size,col){
    g.fillStyle=col;
    for(var i=0;i<s.length;i++){
      var c=s.charCodeAt(i)-32; if(c<0||c>94) c=0;
      if(x+6*size>240){x=0;y+=8*size;}
      for(var k=0;k<5;k++){var bits=F[c*5+k];
        for(var r=0;r<8;r++) if(bits>>r&1) g.fillRect(x+k*size,y+r*size,size,size);}
      x+=6*size;
    }
  }
  function clear(){g.fillStyle="#000";g.fillRect(0,0,240,280);}
  function msg(s,col){clear();txt(s,20,120,3,col);}
  function start(deck){msg("press start",PINK);txt("deck: "+deck,20,170,2,WHITE);txt("connected",20,240,2,GREEN);}
  var PURPLE=[255,0,255], NEWC=[255,105,180];
  var WORDS=[["Reindeer",1],["Candy cane",0],["Hot chocolate",1],["Mistletoe",1]];
  var T={menu:2000,pickDeck:3000,deckClip:3700,color:4700,flashPrev:4800,start:6300,count:6600,play:9600,per:2000,stop:17800,end:17900,back:20900,total:23200};
  function on(t,a,b){return t>=a&&t<b;}
  function ease(x){return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;}
  function rgbStr(c){return "rgb("+c[0]+","+c[1]+","+c[2]+")";}
  function tapAt(el,t,t0){
    if(!el||!on(t,t0-150,t0+450)){tap.style.opacity=0;return;}
    var a=el.getBoundingClientRect(), p=phone.getBoundingClientRect(), k=(t-t0+150)/600;
    tap.style.left=(a.left-p.left+a.width/2)+"px"; tap.style.top=(a.top-p.top+a.height/2)+"px";
    tap.style.opacity=(1-k).toFixed(2); tap.style.transform="translate(-50%,-50%) scale("+(0.6+k*0.8).toFixed(2)+")";
  }
  function render(t){
    t=((t%T.total)+T.total)%T.total;
    var deck=t>=T.pickDeck+300?"Christmas":"Food";
    var clipDeck=t>=T.deckClip?"Christmas":"Food";
    var col=t>=T.color?NEWC:PURPLE;
    var playing=t>=T.start&&t<T.end;
    var score=0,passes=0,tilt=0,lit=null,beep=false,line="";
    // clip screen + game state
    if(t<T.start){ start(clipDeck); }
    else if(t<T.count){ start(clipDeck); }
    else if(t<T.play){ var n=3-Math.floor((t-T.count)/1000); msg(String(n),PINK); beep=((t-T.count)%1000)<220; line="3 beeps, clip counts down"; }
    else if(t<T.stop){
      var p=t-T.play, i=Math.min(WORDS.length-1,Math.floor(p/T.per)), r=p%T.per, w=WORDS[i];
      for(var k=0;k<i;k++){WORDS[k][1]?score++:passes++;}
      clear(); txt(String(60-Math.floor(p/1000)),20,20,3,PINK); txt(w[0],0,100,w[0].length>12?2:3,WHITE);
      if(r>1200&&i<WORDS.length){var a=(r-1200)/800, s=Math.sin(Math.PI*Math.min(1,a*1.25)); tilt=(w[1]?1:-1)*16*ease(Math.max(0,s));
        if(a>.12){w[1]?score++:passes++; if(a<.55){lit=w[1]?[0,255,0]:[255,0,0]; beep=true;}}
        res.textContent=w[1]?"Correct":"Pass"; res.className="uh-res on "+(w[1]?"c":"p");}
      else res.className="uh-res";
      line=w[1]?"Lean one way: correct":"Lean the other way: pass";
    }
    else if(t<T.back){ WORDS.forEach(function(w){w[1]?score++:passes++;}); msg("time's up!",GREEN); line="Round over"; }
    else { WORDS.forEach(function(w){w[1]?score++:passes++;}); start(clipDeck); }
    if(!(t>=T.play&&t<T.stop)) res.className="uh-res";
    // LED flashes with the Blynk color
    if(on(t,T.flashPrev,T.flashPrev+300)||on(t,T.start,T.start+300)||on(t,T.end,T.end+300)||on(t,T.end+450,T.end+750)) lit=col;
    // narration
    if(on(t,T.menu,T.pickDeck+700)) line="Pick a deck in Blynk";
    else if(on(t,T.pickDeck+700,T.color-100)) line="Clip shows the new deck";
    else if(on(t,T.color-300,T.start-200)) line="Set the flash color, it previews on the charm";
    else if(on(t,T.start-200,T.count)) line="Start from the app";
    else if(on(t,T.stop-300,T.end+900)) line="Or press the charm's button to stop early";
    else if(t<T.menu) line="Ready";
    log.textContent=line;
    // Blynk UI
    sw.classList.toggle("on",playing); sw.textContent=playing?"ON":"OFF";
    sel.textContent=deck; menu.style.display=on(t,T.menu,T.pickDeck+300)?"block":"none";
    var opts=menu.children; for(var o=0;o<opts.length;o++) opts[o].classList.toggle("hi",opts[o].textContent=="Christmas"&&t>=T.pickDeck);
    pick.style.left=(t>=T.color?"78%":"50%"); pick.style.top=(t>=T.color?"34%":"12%");
    sw2.style.background=rgbStr(col); rgb.textContent=col.join("  ");
    vs.textContent=score; vp.textContent=passes;
    tap.style.opacity=0;
    tapAt(q(".bl-sel"),t,T.menu); tapAt(opts[5],t,T.pickDeck); tapAt(q(".bl-wheel"),t,T.color-100); tapAt(sw,t,T.start-100);
    // bag charm
    led.style.opacity=lit?1:0; if(lit){led.style.background=rgbStr(lit);led.style.boxShadow="0 0 0 3px rgba(255,255,255,.7),0 0 22px 12px "+rgbStr(lit)+",0 0 50px 22px "+rgbStr(lit);}
    cbtn.classList.toggle("press",on(t,T.stop-150,T.stop+350)); note.style.opacity=beep?1:0;
    // clip
    mini.drawImage(cv,0,0);
    bow.style.transform="rotateZ("+(tilt+Math.sin(t/900)*1.6).toFixed(2)+"deg)";
  }
  window.__updoRender=render;
  var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if(reduce||window.__updoManual){render(0);return;}
  var t0=null,vis=true;
  if("IntersectionObserver" in window){new IntersectionObserver(function(e){vis=e[0].isIntersecting;}).observe(root);}
  function loop(ts){if(t0===null)t0=ts; if(vis&&!document.hidden) render(ts-t0); requestAnimationFrame(loop);}
  requestAnimationFrame(loop);
})();
