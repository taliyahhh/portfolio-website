/* Updo Clip, playable. Mirrors updo-clips.cpp (bag charm) and updo_clip_esp32.ino (clip):
   Blynk V0 start/stop, V1-V3 flash color (previews on set), V4 deck, V5/V6 score and passes;
   bag charm button starts a round and a 2nd press stops it early; 3 beeps + 3-2-1, 60 sec rounds,
   green/high beep for correct, red/low beep for pass, double flash + ta-da at the end.
   Words are from the clip's decks; the clues are written for this page. */
(function(){
  var F=[0, 0, 0, 0, 0, 0, 0, 95, 0, 0, 0, 7, 0, 7, 0, 20, 127, 20, 127, 20, 36, 42, 127, 42, 18, 35, 19, 8, 100, 98, 54, 73, 86, 32, 80, 0, 8, 7, 3, 0, 0, 28, 34, 65, 0, 0, 65, 34, 28, 0, 42, 28, 127, 28, 42, 8, 8, 62, 8, 8, 0, 128, 112, 48, 0, 8, 8, 8, 8, 8, 0, 0, 96, 96, 0, 32, 16, 8, 4, 2, 62, 81, 73, 69, 62, 0, 66, 127, 64, 0, 114, 73, 73, 73, 70, 33, 65, 73, 77, 51, 24, 20, 18, 127, 16, 39, 69, 69, 69, 57, 60, 74, 73, 73, 49, 65, 33, 17, 9, 7, 54, 73, 73, 73, 54, 70, 73, 73, 41, 30, 0, 0, 20, 0, 0, 0, 64, 52, 0, 0, 0, 8, 20, 34, 65, 20, 20, 20, 20, 20, 0, 65, 34, 20, 8, 2, 1, 89, 9, 6, 62, 65, 93, 89, 78, 124, 18, 17, 18, 124, 127, 73, 73, 73, 54, 62, 65, 65, 65, 34, 127, 65, 65, 65, 62, 127, 73, 73, 73, 65, 127, 9, 9, 9, 1, 62, 65, 65, 81, 115, 127, 8, 8, 8, 127, 0, 65, 127, 65, 0, 32, 64, 65, 63, 1, 127, 8, 20, 34, 65, 127, 64, 64, 64, 64, 127, 2, 28, 2, 127, 127, 4, 8, 16, 127, 62, 65, 65, 65, 62, 127, 9, 9, 9, 6, 62, 65, 81, 33, 94, 127, 9, 25, 41, 70, 38, 73, 73, 73, 50, 3, 1, 127, 1, 3, 63, 64, 64, 64, 63, 31, 32, 64, 32, 31, 63, 64, 56, 64, 63, 99, 20, 8, 20, 99, 3, 4, 120, 4, 3, 97, 89, 73, 77, 67, 0, 127, 65, 65, 65, 2, 4, 8, 16, 32, 0, 65, 65, 65, 127, 4, 2, 1, 2, 4, 64, 64, 64, 64, 64, 0, 3, 7, 8, 0, 32, 84, 84, 120, 64, 127, 40, 68, 68, 56, 56, 68, 68, 68, 40, 56, 68, 68, 40, 127, 56, 84, 84, 84, 24, 0, 8, 126, 9, 2, 24, 164, 164, 156, 120, 127, 8, 4, 4, 120, 0, 68, 125, 64, 0, 32, 64, 64, 61, 0, 127, 16, 40, 68, 0, 0, 65, 127, 64, 0, 124, 4, 120, 4, 120, 124, 8, 4, 4, 120, 56, 68, 68, 68, 56, 252, 24, 36, 36, 24, 24, 36, 36, 24, 252, 124, 8, 4, 4, 8, 72, 84, 84, 84, 36, 4, 4, 63, 68, 36, 60, 64, 64, 32, 124, 28, 32, 64, 32, 28, 60, 64, 48, 64, 60, 68, 40, 16, 40, 68, 76, 144, 144, 144, 124, 68, 100, 84, 76, 68, 0, 8, 54, 65, 0, 0, 0, 119, 0, 0, 0, 65, 54, 8, 0, 2, 1, 2, 4, 2], CLUES={"Food": [["Pizza", "Round, sliced, covered in cheese and toppings"], ["Sushi", "Rice and raw fish, rolled up"], ["Taco", "Folded shell, best on Tuesdays"], ["Ice cream", "Cold scoop on a cone"], ["Pancake", "Flat breakfast stack with syrup"], ["Popcorn", "Movie theater snack that pops"], ["Ramen", "Noodle soup, often from a packet"], ["Croissant", "Flaky French breakfast crescent"], ["Guacamole", "Mashed avocado dip"], ["Churros", "Fried dough sticks in cinnamon sugar"], ["Watermelon", "Green outside, red inside, lots of seeds"], ["Milkshake", "Ice cream you drink through a straw"]], "Slang": [["Rizz", "Charm, the ability to flirt"], ["No cap", "For real, no lie"], ["Ghosting", "Suddenly never replying again"], ["Delulu", "Delusional, but make it cute"], ["Slay", "Did amazing, looked amazing"], ["Situationship", "More than friends, not quite dating"], ["Touch grass", "Go outside, get off your phone"], ["Glow up", "A big transformation for the better"], ["Red flag", "A warning sign in a partner"], ["Main character", "Acting like the star of the movie"], ["Girl dinner", "Snacks on a plate counted as a meal"], ["The ick", "A sudden turn-off"]], "Brands": [["Starbucks", "Mermaid logo, your name spelled wrong on the cup"], ["Netflix", "Are you still watching?"], ["Lego", "Plastic bricks you always step on"], ["Nike", "Swoosh. Just do it"], ["Spotify", "Green app that Wraps your year in music"], ["Ikea", "Flat-pack furniture and meatballs"], ["Tesla", "Electric car named after an inventor"], ["Oreo", "Twist, lick, dunk"], ["Roblox", "Game platform full of user-made worlds"], ["Disney", "Mouse ears and castles"], ["Red Bull", "Gives you wings"], ["Minecraft", "Blocky world where you mine and craft"]], "Memes": [["Rickroll", "Never gonna give you up"], ["Baby Shark", "Doo doo doo doo doo doo"], ["This is fine", "Dog in a burning room, totally calm"], ["Bottle flip", "Toss a water bottle so it lands upright"], ["Grumpy Cat", "Famously frowning cat"], ["Chill Guy", "Dog in a sweater, just vibing"], ["Moo Deng", "Viral baby pygmy hippo"], ["Brat summer", "Lime green album era of 2024"], ["Ice Bucket Challenge", "Freezing water on your head for charity"], ["Surprised Pikachu", "Shocked yellow face"], ["Duolingo owl", "Green bird that guilt trips you into lessons"], ["Dubai chocolate", "Pistachio-filled chocolate bar everyone hunted for"]], "Emotions": [["Happy", "Big smile"], ["Nervous", "Butterflies before a presentation"], ["Jealous", "Wanting what someone else has"], ["Sleepy", "Yawning, eyes closing"], ["Embarrassed", "Face turns red after tripping in public"], ["Proud", "Chest out after a big win"], ["Bored", "Nothing to do, staring at the ceiling"], ["Homesick", "Missing your family and your own bed"], ["Nostalgic", "Missing the good old days"], ["Confused", "Scratching your head, what's going on?"], ["Relieved", "Phew, it's finally over"], ["Surprised", "Jaw drop"]], "Christmas": [["Reindeer", "They pull Santa's sleigh"], ["Candy cane", "Striped peppermint with a hook"], ["Hot chocolate", "Warm cocoa with marshmallows"], ["Mistletoe", "Hang it up, someone owes you a kiss"], ["Snowman", "Carrot nose, coal eyes"], ["Gingerbread man", "Run, run, as fast as you can"], ["Stocking", "Hung by the chimney with care"], ["The Grinch", "Green, grumpy, stole Christmas"], ["Home Alone", "Kid left behind booby traps the house"], ["Elf", "Santa's little helper"], ["Secret Santa", "Gift swap where nobody knows who drew whom"], ["Ugly Christmas jumper", "Tacky holiday sweater"]], "Celebrities": [["Beyonce", "Queen B"], ["Taylor Swift", "The Eras Tour"], ["Rihanna", "Fenty founder"], ["Zendaya", "Euphoria and Spider-Man star"], ["Simone Biles", "Most decorated gymnast ever"], ["LeBron James", "King James on the court"], ["Oprah Winfrey", "You get a car!"], ["Bad Bunny", "Puerto Rican reggaeton superstar"], ["Sabrina Carpenter", "Sang Espresso"], ["Keanu Reeves", "John Wick and Neo"], ["Serena Williams", "Tennis legend with 23 Grand Slam singles titles"], ["Usain Bolt", "Fastest man alive"]]};
  var PINK="#ff69b4", GREEN="#00c85a", WHITE="#ffffff";
  var root=document.querySelector(".updo-hero"); if(!root) return;
  var q=function(s){return root.querySelector(s);};
  var cv=q("canvas.uh-big"), g=cv.getContext("2d"), mini=q("canvas.uh-mini").getContext("2d"); mini.imageSmoothingEnabled=false;
  var bow=q(".uh-bow"), res=q(".uh-res"), sw=q(".bl-btn"), selb=q(".bl-sel"), sel=q(".bl-sel b"), menu=q(".bl-menu"),
      wheel=q(".bl-wheel"), pick=q(".bl-pick"), rgbT=q(".bl-rgb"), swatch=q(".bl-swatch"), vs=q(".bl-score"), vp=q(".bl-pass"),
      led=q(".ch-led"), cbtn=q(".ch-btn"), note=q(".ch-note"), cover=q(".uh-cover"), clue=q(".uh-clue"), form=q(".uh-form"),
      inp=q(".uh-form input"), passB=q(".uh-pass"), msgEl=q(".uh-msg"), mute=q(".uh-mute");
  // ---- tiny pixel font (same 5x7 font the clip uses) ----
  function txt(s,x,y,size,col){g.fillStyle=col;for(var i=0;i<s.length;i++){var c=s.charCodeAt(i)-32;if(c<0||c>94)c=0;if(x+6*size>240){x=0;y+=8*size;}
    for(var k=0;k<5;k++){var b=F[c*5+k];for(var r=0;r<8;r++)if(b>>r&1)g.fillRect(x+k*size,y+r*size,size,size);}x+=6*size;}}
  function clear(){g.fillStyle="#000";g.fillRect(0,0,240,280);}
  function msg(s,col){clear();txt(s,20,120,3,col);}
  // ---- buzzer ----
  var ac=null, muted=false;
  function tone(f,ms,at){if(muted)return;try{ac=ac||new (window.AudioContext||window.webkitAudioContext)();var o=ac.createOscillator(),v=ac.createGain(),t=ac.currentTime+(at||0)/1000;
    o.type="square";o.frequency.value=f;v.gain.setValueAtTime(.04,t);v.gain.setValueAtTime(0,t+ms/1000);o.connect(v);v.connect(ac.destination);o.start(t);o.stop(t+ms/1000+.02);}catch(e){}
    note.style.opacity=1;setTimeout(function(){note.style.opacity=0;},(at||0)+Math.min(ms,250));}
  // ---- state ----
  var S={deck:"Food",clipDeck:"Food",color:[255,0,255],phase:"idle",score:0,passes:0,word:null,bag:[],t0:0,tilt:null,leds:[],reveal:null,lastN:0};
  function now(){return performance.now();}
  function rgbStr(c){return "rgb("+c[0]+","+c[1]+","+c[2]+")";}
  function flash(c,delay,ms){var t=now()+(delay||0);S.leds.push({c:c,a:t,b:t+(ms||300)});}
  function norm(s){return s.normalize("NFD").replace(/[̀-ͯ]/g,"").toLowerCase().replace(/^the /,"").replace(/[^a-z0-9]/g,"");}
  function lev(a,b){var m=[],i,j;for(i=0;i<=a.length;i++){m[i]=[i];}for(j=0;j<=b.length;j++)m[0][j]=j;
    for(i=1;i<=a.length;i++)for(j=1;j<=b.length;j++)m[i][j]=Math.min(m[i-1][j]+1,m[i][j-1]+1,m[i-1][j-1]+(a[i-1]==b[j-1]?0:1));return m[a.length][b.length];}
  function isRight(guess,word){var a=norm(guess),b=norm(word);if(!a)return false;if(a==b||a+"s"==b||a==b+"s")return true;return b.length>4&&lev(a,b)<=Math.max(1,Math.floor(b.length/7));}
  function nextWord(){if(!S.bag.length){S.bag=CLUES[S.deck].slice().sort(function(){return Math.random()-.5;});}S.word=S.bag.pop();clue.innerHTML="<span>Clue</span>"+S.word[1];inp.value="";}
  function setDeck(d){S.deck=d;S.bag=[];sel.textContent=d;menu.hidden=true;setTimeout(function(){S.clipDeck=d;},400);
    [].forEach.call(menu.children,function(o){o.classList.toggle("hi",o.textContent==d);});}
  function startRound(){if(S.phase!="idle")return;S.phase="count";S.t0=now();S.score=0;S.passes=0;S.lastN=0;flash(S.color);
    for(var i=0;i<3;i++)tone(800,150,i*1000);sw.classList.add("on");sw.textContent="ON";form.hidden=true;
    clue.innerHTML="Get ready. The word goes on your head, so you'll only see a clue.";msgEl.textContent="";}
  function play(){S.phase="play";S.t0=now();S.bag=[];nextWord();form.hidden=false;try{inp.focus({preventScroll:true});}catch(e){}}
  function endRound(){if(S.phase=="idle"||S.phase=="end")return;S.phase="end";S.t0=now();flash(S.color,0);flash(S.color,450);
    var notes=[523,659,784,1047],d=[150,150,150,400],at=600;for(var i=0;i<4;i++){tone(notes[i],d[i],at);at+=d[i]*1.3;}
    sw.classList.remove("on");sw.textContent="OFF";form.hidden=true;
    clue.innerHTML="Time's up! You got <b>"+S.score+"</b> and passed <b>"+S.passes+"</b>. Press Start Round to play again.";msgEl.textContent="";}
  function answer(ok){if(S.phase!="play")return;if(ok){S.score++;flash([0,255,0]);tone(1000,300);}else{S.passes++;flash([255,0,0]);tone(300,300);}
    S.tilt={dir:ok?1:-1,t:now()};S.reveal={w:S.word[0],ok:ok,t:now()};res.textContent=ok?"Correct":"Pass";res.className="uh-res on "+(ok?"c":"p");
    setTimeout(function(){res.className="uh-res";},900);msgEl.textContent="";nextWord();}
  // ---- controls ----
  function toggle(){if(S.phase=="idle")startRound();else endRound();}
  sw.addEventListener("click",toggle);
  cbtn.addEventListener("click",function(){cbtn.classList.add("press");setTimeout(function(){cbtn.classList.remove("press");},160);toggle();});
  selb.addEventListener("click",function(){menu.hidden=!menu.hidden;});
  [].forEach.call(menu.children,function(o){o.addEventListener("click",function(){setDeck(o.textContent);});});
  wheel.addEventListener("click",function(e){var r=wheel.getBoundingClientRect(),x=e.clientX-r.left-r.width/2,y=e.clientY-r.top-r.height/2,R=r.width/2,d=Math.min(1,Math.sqrt(x*x+y*y)/R);
    var h=(Math.atan2(x,-y)*180/Math.PI+360)%360,sat=d,f=function(n){var k=(n+h/60)%6;return 1-sat*Math.max(0,Math.min(k,4-k,1));};
    S.color=[f(5),f(3),f(1)].map(function(v){return Math.round(v*255);});
    var dr=Math.sqrt(x*x+y*y)/R,sc=dr>1?1/dr:1;pick.style.left=(50+x/R*50*sc)+"%";pick.style.top=(50+y/R*50*sc)+"%";
    rgbT.textContent=S.color.join(" ");swatch.style.background=rgbStr(S.color);flash(S.color);});
  form.addEventListener("submit",function(e){e.preventDefault();if(!inp.value.trim())return;
    if(isRight(inp.value,S.word[0]))answer(true);else{msgEl.textContent="Not quite. Try again or pass.";form.classList.remove("shake");void form.offsetWidth;form.classList.add("shake");}});
  passB.addEventListener("click",function(){answer(false);});
  mute.addEventListener("click",function(){muted=!muted;mute.textContent=muted?"Sound Off":"Sound On";mute.setAttribute("aria-pressed",String(!muted));});
  document.addEventListener("click",function(e){if(!selb.parentNode.contains(e.target))menu.hidden=true;});
  // ---- frame ----
  function frame(){var t=now(),hide=false;
    if(S.phase=="idle"){msg("press start",PINK);txt("deck: "+S.clipDeck,20,170,2,WHITE);txt("connected",20,240,2,GREEN);}
    else if(S.phase=="count"){var n=3-Math.floor((t-S.t0)/1000);if(n<=0)play();else msg(String(n),PINK);}
    if(S.phase=="play"){var left=60-Math.floor((t-S.t0)/1000);if(left<=0)endRound();else{clear();txt(String(left),20,20,3,PINK);var w=S.word[0];txt(w,0,100,w.length>12?2:3,WHITE);
      hide=!(S.reveal&&t-S.reveal.t<900);}}
    if(S.phase=="end"){if(t-S.t0<3000)msg("time's up!",GREEN);else S.phase="idle";}
    cover.style.opacity=hide?1:0;
    if(S.reveal&&t-S.reveal.t<900&&S.phase=="play"){clear();txt(S.reveal.w,0,100,S.reveal.w.length>12?2:3,S.reveal.ok?GREEN:"#ff3b3b");}
    mini.drawImage(cv,0,0); q("canvas.uh-mini").style.filter=hide?"blur(3px)":"none";
    var tilt=0;if(S.tilt){var k=(t-S.tilt.t)/800;if(k<1)tilt=S.tilt.dir*16*Math.sin(Math.PI*k);else S.tilt=null;}
    bow.style.transform="rotateZ("+(tilt+Math.sin(t/900)*1.6).toFixed(2)+"deg)";
    var lit=null;S.leds=S.leds.filter(function(l){return t<l.b;});S.leds.forEach(function(l){if(t>=l.a)lit=l.c;});
    led.style.opacity=lit?1:0;if(lit){led.style.background=rgbStr(lit);led.style.boxShadow="0 0 6px 2px "+rgbStr(lit)+",0 0 18px 8px "+rgbStr(lit)+",0 0 40px 16px "+rgbStr(lit).replace("rgb","rgba").replace(")",",.6)");}
    vs.textContent=S.score;vp.textContent=S.passes;
    requestAnimationFrame(frame);}
  swatch.style.background=rgbStr(S.color);
  requestAnimationFrame(frame);
})();
