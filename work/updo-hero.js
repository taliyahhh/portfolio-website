/* Updo Clip hero: replays one Heads Up round on the clip's screen.
   Screens copied from updo_clip_esp32.ino (240x280, classic 5x7 font, same colors and cursor spots). */
(function(){
  var F=[0, 0, 0, 0, 0, 0, 0, 95, 0, 0, 0, 7, 0, 7, 0, 20, 127, 20, 127, 20, 36, 42, 127, 42, 18, 35, 19, 8, 100, 98, 54, 73, 86, 32, 80, 0, 8, 7, 3, 0, 0, 28, 34, 65, 0, 0, 65, 34, 28, 0, 42, 28, 127, 28, 42, 8, 8, 62, 8, 8, 0, 128, 112, 48, 0, 8, 8, 8, 8, 8, 0, 0, 96, 96, 0, 32, 16, 8, 4, 2, 62, 81, 73, 69, 62, 0, 66, 127, 64, 0, 114, 73, 73, 73, 70, 33, 65, 73, 77, 51, 24, 20, 18, 127, 16, 39, 69, 69, 69, 57, 60, 74, 73, 73, 49, 65, 33, 17, 9, 7, 54, 73, 73, 73, 54, 70, 73, 73, 41, 30, 0, 0, 20, 0, 0, 0, 64, 52, 0, 0, 0, 8, 20, 34, 65, 20, 20, 20, 20, 20, 0, 65, 34, 20, 8, 2, 1, 89, 9, 6, 62, 65, 93, 89, 78, 124, 18, 17, 18, 124, 127, 73, 73, 73, 54, 62, 65, 65, 65, 34, 127, 65, 65, 65, 62, 127, 73, 73, 73, 65, 127, 9, 9, 9, 1, 62, 65, 65, 81, 115, 127, 8, 8, 8, 127, 0, 65, 127, 65, 0, 32, 64, 65, 63, 1, 127, 8, 20, 34, 65, 127, 64, 64, 64, 64, 127, 2, 28, 2, 127, 127, 4, 8, 16, 127, 62, 65, 65, 65, 62, 127, 9, 9, 9, 6, 62, 65, 81, 33, 94, 127, 9, 25, 41, 70, 38, 73, 73, 73, 50, 3, 1, 127, 1, 3, 63, 64, 64, 64, 63, 31, 32, 64, 32, 31, 63, 64, 56, 64, 63, 99, 20, 8, 20, 99, 3, 4, 120, 4, 3, 97, 89, 73, 77, 67, 0, 127, 65, 65, 65, 2, 4, 8, 16, 32, 0, 65, 65, 65, 127, 4, 2, 1, 2, 4, 64, 64, 64, 64, 64, 0, 3, 7, 8, 0, 32, 84, 84, 120, 64, 127, 40, 68, 68, 56, 56, 68, 68, 68, 40, 56, 68, 68, 40, 127, 56, 84, 84, 84, 24, 0, 8, 126, 9, 2, 24, 164, 164, 156, 120, 127, 8, 4, 4, 120, 0, 68, 125, 64, 0, 32, 64, 64, 61, 0, 127, 16, 40, 68, 0, 0, 65, 127, 64, 0, 124, 4, 120, 4, 120, 124, 8, 4, 4, 120, 56, 68, 68, 68, 56, 252, 24, 36, 36, 24, 24, 36, 36, 24, 252, 124, 8, 4, 4, 8, 72, 84, 84, 84, 36, 4, 4, 63, 68, 36, 60, 64, 64, 32, 124, 28, 32, 64, 32, 28, 60, 64, 48, 64, 60, 68, 40, 16, 40, 68, 76, 144, 144, 144, 124, 68, 100, 84, 76, 68, 0, 8, 54, 65, 0, 0, 0, 119, 0, 0, 0, 65, 54, 8, 0, 2, 1, 2, 4, 2];
  var PINK="#ff69b4", GREEN="#00c85a", WHITE="#ffffff", ORANGE="#ffa500";
  var root=document.querySelector(".updo-hero"); if(!root) return;
  var cv=root.querySelector("canvas.uh-big"), g=cv.getContext("2d"), mini=root.querySelector("canvas.uh-mini").getContext("2d"); mini.imageSmoothingEnabled=false;
  var bow=root.querySelector(".uh-bow"), dot=root.querySelector(".uh-dot"), res=root.querySelector(".uh-res"), sc=root.querySelector(".uh-score");
  function txt(s,x,y,size,col){
    g.fillStyle=col;
    for(var i=0;i<s.length;i++){
      var c=s.charCodeAt(i)-32; if(c<0||c>94) c=0;
      if(x+6*size>240){x=0;y+=8*size;}
      for(var col5=0;col5<5;col5++){var bits=F[c*5+col5];
        for(var r=0;r<8;r++) if(bits>>r&1) g.fillRect(x+col5*size,y+r*size,size,size);}
      x+=6*size;
    }
  }
  function clear(){g.fillStyle="#000";g.fillRect(0,0,240,280);}
  function msg(s,col){clear();txt(s,20,120,3,col);}
  var WORDS=[["Pizza",1],["Sushi",0],["Ice cream",1],["Pancake",1],["Ramen",0]];
  var START=2600, CD=3000, PER=2000, END=2500, PLAY=WORDS.length*PER, TOTAL=START+CD+PLAY+END;
  function ease(x){return x<.5?2*x*x:1-Math.pow(-2*x+2,2)/2;}
  function render(t){
    t=((t%TOTAL)+TOTAL)%TOTAL;
    var tilt=0, lit="", score=0, passes=0;
    if(t<START){
      msg("press start",PINK); txt("deck: Food",20,170,2,WHITE); txt("connected",20,240,2,GREEN);
    } else if(t<START+CD){
      msg(String(3-Math.floor((t-START)/1000)),PINK);
    } else if(t<START+CD+PLAY){
      var p=t-START-CD, i=Math.floor(p/PER), q=p%PER, w=WORDS[i];
      for(var k=0;k<i;k++){WORDS[k][1]?score++:passes++;}
      clear(); txt(String(60-Math.floor(p/1000)),20,20,3,PINK);
      txt(w[0],0,100,w[0].length>12?2:3,WHITE);
      if(q>1200){var a=(q-1200)/800, s=Math.sin(Math.PI*Math.min(1,a*1.25));
        tilt=(w[1]?1:-1)*24*ease(Math.max(0,s)); lit=w[1]?"c":"p";
        if(a>.15){w[1]?score++:passes++;}}
    } else {
      WORDS.forEach(function(w){w[1]?score++:passes++;});
      msg("time's up!",GREEN);
    }
    mini.drawImage(cv,0,0);
    var idle=Math.sin(t/900)*1.6;
    bow.style.transform="translateY("+(Math.abs(tilt)*0.25).toFixed(1)+"%) rotateX("+(tilt*1.4).toFixed(2)+"deg) rotateZ("+idle.toFixed(2)+"deg)";
    dot.className="uh-dot"+(lit?" "+lit:"");
    res.textContent=lit=="c"?"Correct":lit=="p"?"Pass":"";
    res.className="uh-res"+(lit?" on "+lit:"");
    sc.textContent=score+" correct · "+passes+" passed";
  }
  window.__updoRender=render;
  var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if(reduce||window.__updoManual){render(0);return;}
  var t0=null,vis=true;
  if("IntersectionObserver" in window){new IntersectionObserver(function(e){vis=e[0].isIntersecting;}).observe(root);}
  function loop(ts){if(t0===null)t0=ts; if(vis&&!document.hidden) render(ts-t0); requestAnimationFrame(loop);}
  requestAnimationFrame(loop);
})();
