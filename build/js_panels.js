/* ===================== 실험 패널 (13 장면·풍부한 표정 편) ===================== */
function ext(p,o){var q=FP(p);for(var k in o)q[k]=o[k];return q;}
function lab(s,x,y,t,o){o=o||{};ktxt(s,x,y,t,{size:o.size||13,anchor:o.anchor||'middle',fill:o.fill||C.ink,weight:o.weight||'bold'});}
var MK={moa:'moa',haru:'haru',doctor:'doctor',sia:''};
function nmOf(k){return NAMED[k]?NAMED[k][0]:k;}

/* ---------- 공용 표정 패널: data-spec(JSON)으로 조작판과 얼굴을 잇는다 ----------
   base: 기본값 · sel{이름:{값:{부품}}} · on{이름:{부품}} · rng{이름:[부품,배율,더할값]} · keys: 평가단 후보 · tip{후보:문장}
   gauges: [[이름, 식, 최소, 최대]] · fx: 읽음 아래에 붙는 식(문자열) · cmp: 오른쪽에 기준 얼굴을 함께 그림 */
P.gen=function(h){var S=JSON.parse(h.getAttribute('data-spec'));var W=560,H=330;
  var FX=S.fx?new Function('v','p','r','f2','NAMED',S.fx.indexOf('var ')===0?S.fx:'return '+S.fx):null;var GX=(S.gauges||[]).map(function(g){return [g[0],new Function('v','p','return '+g[1]),g[2],g[3]];});
  function build(v){var p=FP(S.base||{});for(var k in (S.sel||{})){var o=S.sel[k][v[k]];if(o)for(var j in o)p[j]=o[j];}
    for(var c in (S.on||{}))if(v[c]){var q=S.on[c];for(var j2 in q)p[j2]=q[j2];}
    for(var r in (S.rng||{})){var a=S.rng[r];p[a[0]]=v[r]*(a[1]==null?1:a[1])+(a[2]||0);}
    if(S.post)new Function('p','v','NAMED',S.post)(p,v,NAMED);return p;}
  function draw(){var v=vals(h),p=build(v);var mk=S.mk?v[S.mk]:S.m;var s=svgOf(h,W,H);bg(s,W,H);
    if(S.cmp){face(s,140,150,78,FP(S.cmp[1]),{mark:MK[mk]||''});lab(s,140,318,S.cmp[0]);face(s,330,150,78,p,{mark:MK[mk]||''});lab(s,330,318,'지금 얼굴');}
    else face(s,170,150,88,p,{mark:MK[mk]||''});
    var x=S.cmp?440:330,y=40;
    if(!S.cmp){GX.forEach(function(g){var val=g[1](v,p);gauge(s,x,y,200,g[0],val,g[2],g[3],C.teal,f2(val,2));y+=48;});
      var act=[];for(var c in (S.on||{}))if(v[c]){var lb=h.parentNode.querySelector('[name='+c+']');if(lb)act.push(lb.parentNode.textContent.trim());}
      if(act.length){ktxt(s,x,y+6,'켠 것',{size:13,fill:C.muted,weight:'bold'});act.slice(0,6).forEach(function(a,i){ktxt(s,x,y+28+i*22,'● '+a,{size:12.5,fill:C.green});});}}
    var c=classify(p,S.keys||Object.keys(NAMED));var tp=S.tip&&S.tip[c[0]];var t='<b>평가단이 읽은 표정</b>: '+(tp&&tp.indexOf(c[1])===0?tp:c[1]+(tp?' — '+tp:''));if(FX)t+='<br>'+FX(v,p,c[0],f2,NAMED);out(h).innerHTML=t;}
  allIn(h,draw);draw();};

/* ---------- 목차: 표정 지도 (25가지) ---------- */
var MAPG=[['1관 장면 표정',[['shy','01_romance'],['doki','01_romance'],['jealous','01_romance'],['longing','01_romance'],['yummy','02_food'],['yuck','02_food'],['drunk','02_food'],['hungry','02_food'],['tired','03_rest'],['asleep','03_rest'],['wake','03_rest']]],
 ['2관 풍부한 표정',[['serious','04_positive1'],['joke','04_positive1'],['fresh','04_positive1'],['doya','04_positive1'],['moved','05_positive2'],['comfy','05_positive2'],['please','05_positive2'],['beg','05_positive2'],['amazed','06_negative1'],['endure','06_negative1'],['pain','06_negative1'],['cold','06_negative1'],['madness','07_negative2'],['scheme','07_negative2'],['sneer','07_negative2'],['cover','07_negative2']]]];
var PMODEL={'01_romance':'haru','02_food':'moa','03_rest':'sia','04_positive1':'moa','05_positive2':'haru','06_negative1':'doctor','07_negative2':'sia'};
P.p0_map=function(h){var cur=null;function draw(){var nar=(h.clientWidth||800)<600;var cols=nar?3:7,cw=nar?140:112,ch=132;var all=[];MAPG.forEach(function(g){all.push(['H',g[0]]);g[1].forEach(function(k){all.push(k);});});
    var rows=0,col=0,pos=[];all.forEach(function(it){if(it[0]==='H'){if(col)rows++;col=0;pos.push([it,rows]);rows+=0.5;return;}pos.push([it,rows,col]);col++;if(col>=cols){col=0;rows++;}});if(col)rows++;
    var W=cols*cw+20,H=Math.ceil(rows*ch)+30;var s=svgOf(h,W,H,'표정 지도 — 장면 표정 11가지와 풍부한 표정 16가지');bg(s,W,H);
    pos.forEach(function(q){var it=q[0];if(it[0]==='H'){ktxt(s,12,q[1]*ch+50,it[1],{size:15,fill:C.navy,weight:'bold'});return;}
      var x=20+q[2]*cw+cw/2-10,y=q[1]*ch+30+ch/2;var g=el('g',{style:'cursor:pointer'},s);var on=cur&&cur[0]===it[0];
      el('rect',{x:x-cw/2+8,y:y-ch/2+6,width:cw-16,height:ch-12,rx:10,fill:on?'#fff7ec':'#fff',stroke:on?C.orange:'#d5dbe2','stroke-width':on?2.5:1.2},g);
      face(g,x,y-12,30,FP(NAMED[it[0]][1]),{mark:MK[it[0]==='drunk'?'doctor':PMODEL[it[1]]],body:false});var nm0=nmOf(it[0]);ktxt(g,x,y+52,nm0,{size:nm0.length>19?8.5:nm0.length>15?9.5:nm0.length>12?10.5:12,anchor:'middle',fill:C.ink});
      g.addEventListener('click',function(){cur=it;draw();});});
    out(h).innerHTML=cur?'<b>'+nmOf(cur[0])+'</b> — 자세히 배우는 곳: <a href="'+cur[1]+'.html">'+'{n}부'.replace('{n}',+cur[1].slice(0,2))+'</a>':'얼굴을 눌러 보세요. 같은 실험 얼굴에 눈썹·눈·입과 아이템만 바꿔 27가지 표정을 그렸습니다.';}
  window.addEventListener('resize',function(){});draw();};

/* ---------- 8부: 바탕 표정 × 아이템 여섯 ---------- */
var BASE7=[['neutral','무표정'],['joy','기쁨'],['anger','분노'],['sad','슬픔'],['surprise','놀람'],['fear','공포'],['disgust','혐오']];
var ITEMREAD={neutral:['기쁨을 숨긴 얼굴','곤란한 얼굴','속으로 화난 얼굴','불안이 스친 얼굴','움찔한 얼굴','저절로 눈물이 난 얼굴'],
 joy:['행복한 얼굴','웃지만 속으로 "어라?"','웃음 뒤의 불안','지쳐 보이는 웃음','"들켰다!"','기뻐서 우는 얼굴'],
 anger:['부끄러워서 화냄','"어쩌지…" 초조함','몹시 화남','절체절명','"욱!"','분해서 우는 얼굴'],
 sad:['애틋함·설렘','겁먹음','걱정','몸이 안 좋음','"에?!"','슬퍼서 우는 얼굴'],
 surprise:['당황하면서도 기쁨','곤혹스러운 초조함','공포가 섞인 놀람','충격','더 큰 놀람','"가지 마!"'],
 fear:['기쁘면서도 곤란함','겁에 질림','어두운 속사정','"뭐?!" 노려봄','움찔','무서워서 울음'],
 disgust:['싫어서 부끄러움','"이거 큰일인데…"','짜증','질겁','싫은 것을 알아챔','참던 눈물']};
P.p8_items=function(h){function draw(){var v=vals(h);var b=v.base;var nar=(h.clientWidth||800)<600;var W=nar?420:760,H=nar?820:420;var s=svgOf(h,W,H,'바탕 표정 × 아이템 여섯');bg(s,W,H);
    var bp=FP(EMO6[b][1]);var x0=nar?210:110,y0=nar?95:205;face(s,x0,y0-12,nar?46:56,bp,{mark:MK[v.who],body:false});lab(s,x0,y0+(nar?58:70),'바탕: '+EMO6[b][0]);
    ITEMS.forEach(function(it,i){var cx,cy;if(nar){cx=75+(i%3)*135;cy=250+Math.floor(i/3)*250;}else{cx=270+(i%3)*165;cy=105+Math.floor(i/3)*200;}
      var p=ext(bp,it[2]);if(v.two&&i>0)p=ext(p,ITEMS[0][2]);face(s,cx,cy,40,p,{mark:MK[v.who],body:false});lab(s,cx,cy+60,'+ '+it[1]+(v.two&&i>0?' + 홍조':''),{size:12.5,fill:C.navy});
      wtxt(s,cx,cy+78,ITEMREAD[b][i],12,15,{size:11.5,anchor:'middle',fill:C.muted});});
    out(h).innerHTML='바탕 <b>'+EMO6[b][0]+'</b>에 아이템 하나씩. 같은 얼굴인데 아이템이 속마음을 바꿉니다'+(v.two?' — 지금은 홍조를 함께 얹었습니다. 아이템이 둘이 되면 읽힘이 갈립니다(3단계).':'.');}
  allIn(h,draw);draw();};

/* ---------- 8부: 아이템 겹치기 — 읽힘 점수(예시 모형) ---------- */
P.p8_stack=function(h){var W=560,H=330;function draw(){var v=vals(h);var p=FP(EMO6[v.base][1]);var n=0;ITEMS.forEach(function(it){if(v[it[0]]){p=ext(p,it[2]);n++;}});
    var s=svgOf(h,W,H);bg(s,W,H);face(s,170,150,88,p,{mark:MK.haru});var clar=Math.max(0,1-0.25*Math.max(0,n-1)-(n>=1&&v.clash?0.2:0));
    gauge(s,330,60,200,'얹은 아이템 수',n,0,6,C.blue,String(n));gauge(s,330,120,200,'읽힘(예시)',clar,0,1,clar>=0.75?C.green:clar>=0.5?C.orange:C.red,f2(clar,2));
    ktxt(s,330,200,n<=1?'하나 — 또렷함':n===2?'둘 — 아직 읽힘':'셋 이상 — 흐려짐',{size:15,fill:C.navy,weight:'bold'});
    out(h).innerHTML='읽힘 = 1 − 0.25 × (아이템 수 − 1)'+(v.clash?' − 0.2(서로 부딪히는 짝)':'')+' = <b>'+f2(clar,2)+'</b>. '+(n>=3?'아이템이 셋을 넘으면 무엇을 느끼는지 흐려집니다. 장면에 꼭 필요한 하나를 남기세요.':n===2?'둘까지는 겹친 속마음(예: 부끄러운 당황)으로 읽힙니다.':'아이템 하나가 표정의 속마음을 정합니다.');}
  allIn(h,draw);draw();};

/* ---------- 8부: 입 벌림과 캐릭터 무너짐 ---------- */
P.p8_jaw=function(h){var W=560,H=330;function draw(){var v=vals(h);var s=svgOf(h,W,H);bg(s,W,H);var mo=v.mo,sz=v.sz,way=v.way;
    var drop=0.7*mo*sz,lim=0.35;var R=78,cx=170,cy=140;var p={mO:mo,mW:0.7+0.5*sz,open:0.8+0.5*sz,pupil:0.8+0.4*sz,mC:0.6,teeth:mo>0.4?1:0};
    var g=el('g',{transform:way==='real'?'translate('+cx+' '+cy+') scale(1 '+f2(1+drop*0.35,3)+') translate('+(-cx)+' '+(-cy)+')':''},s);face(g,cx,cy,R,p,{mark:MK.moa,body:false});
    if(way==='burst')el('ellipse',{cx:cx,cy:cy+R*1.12,rx:R*0.25,ry:R*0.12,fill:FC.lip,stroke:FC.ink,'stroke-width':2},s);
    var bad=way==='real'&&drop>lim;gauge(s,330,60,200,'턱이 내려가는 몫(예시)',way==='real'?drop:0,0,0.8,bad?C.red:C.teal,f2(way==='real'?drop:0,2));
    ktxt(s,330,140,{real:'현실대로 턱을 내림',share:'대처 1 — 윤곽과 입선 함께 쓰기',burst:'대처 2 — 입이 윤곽 밖으로'}[way],{size:14,fill:C.navy,weight:'bold'});
    ktxt(s,330,170,bad?'⚠ 다른 사람처럼 보임(무너짐)':'✔ 같은 사람으로 보임',{size:14,fill:bad?C.red:C.green,weight:'bold'});
    out(h).innerHTML='턱이 내려가는 몫 = 0.7 × 입 벌림 × 부품 크기 = 0.7 × '+f2(mo,2)+' × '+f2(sz,2)+' = <b>'+f2(drop,2)+'</b>'+(way==='real'?(bad?' → 0.35를 넘어 얼굴이 길어지고 다른 사람처럼 보입니다. 대처 1·2를 골라 보세요.':' → 아직 같은 사람입니다.'):' → 윤곽은 그대로 둡니다. 만화식 표현이라 무너짐이 덜 보입니다.');}
  allIn(h,draw);draw();};

/* ---------- 9부: 아이템 개수 쏠림, 장면 시트 확률 ---------- */
P.p9_count=function(h){var W=560,H=300;function draw(){var v=vals(h);var asked=+v.n,got=v.num?asked:Math.max(asked,Math.round(1+0.6*asked+(v.cute?1:0)));var s=svgOf(h,W,H);bg(s,W,H);
    var p=FP(NAMED.shy[1]);p.sweat=0;p.tear=0;p.lines=0;p.blush=0;var order=[['blush',{blush:0.8,lines:4}],['sweat',{sweat:1}],['tear',{tear:1}],['pale',{pale:0.6}],['jolt',{jolt:1}],['gloom',{gloom:0.5}]];
    for(var i=0;i<Math.min(6,got);i++)p=ext(p,order[i][1]);face(s,150,135,80,p,{mark:MK.haru});gauge(s,320,60,210,'요청한 아이템 수',asked,0,6,C.blue,String(asked));gauge(s,320,120,210,'나온 아이템 수(예시)',got,0,6,got>asked?C.red:C.green,String(got));
    out(h).innerHTML=v.num?'"only '+asked+' item(s), no other symbols"처럼 개수와 금지를 적으면 요청한 만큼만 나옵니다(예시).':'개수를 적지 않으면 AI가 장면 낱말에 어울리는 아이템을 덧붙입니다. 나온 수 ≈ 1 + 0.6 × 요청 수'+(v.cute?' + 1(귀여운 장면 낱말)':'')+' = <b>'+got+'</b>(예시).';}
  allIn(h,draw);draw();};
P.p9_sheet=function(h){var W=560,H=300;function draw(){var v=vals(h);var n=+v.n,p=+v.p,prob=Math.pow(p,n);var s=svgOf(h,W,H);bg(s,W,H);var r=rng(11);
    for(var i=0;i<n;i++){var x=20+(i%6)*62,y=20+Math.floor(i/6)*88;var ok=v.one?true:r()<p;el('rect',{x:x,y:y,width:54,height:78,rx:6,fill:ok?'#fff':'#fdecec',stroke:ok?'#d5dbe2':C.red},s);face(s,x+27,y+34,17,FP(NAMED[SCN[i%SCN.length]][1]),{mark:ok?'haru':'',body:false});}
    gauge(s,400,60,140,'한 장 맞을 확률',p,0.5,1,C.teal,f2(p,2));gauge(s,400,120,140,'모두 맞을 확률',v.one?1:prob,0,1,(v.one||prob>0.5)?C.green:C.red,f2(v.one?1:prob,3));
    out(h).innerHTML=v.one?'기준 그림을 첨부하고 한 장씩 얼굴만 부분 수정하면, 틀린 장만 다시 만들면 됩니다(모두 맞을 때까지 고침).':'한 번에 '+n+'장을 그리면 모두 맞을 확률 = '+f2(p,2)+'^'+n+' = <b>'+f2(prob,3)+'</b>. 빨간 테두리는 고정값(번·남색 줄)이 흔들린 장입니다.';}
  allIn(h,draw);draw();};

/* ---------- 10부: 진단 순서 ---------- */
var FCASE=[
 ['f1','부끄러움인데 화난 얼굴',1,{m:'haru',p:{bIn:-0.7,bOut:0.4,bGap:0.6,open:1.05,mC:-0.4,mO:0.15,teeth:1,blush:0.15}}],
 ['f2','우쭐함인데 비웃음',2,{m:'moa',p:{bIn:-0.4,bOut:0.2,bGap:0.6,open:0.55,pupil:0.7,low:0.4,gy:0.5,mC:0.6,mO:0.15,mAsym:0.5,teeth:1,pitch:0.5,gloom:0.3}}],
 ['f3','맛있음인데 먹고 있지 않음',4,{m:'moa',p:{bIn:0.2,bOut:0.1,open:0.75,low:0.7,mC:0.9,mO:0.45,blush:0.3}}],
 ['f4','광기인데 그냥 화난 얼굴',1,{m:'sia',p:{bIn:-0.7,bOut:0.4,bGap:0.6,open:1.15,pupil:0.65,mC:-0.4,hl:0,gloom:0.4}}],
 ['f5','얼버무림에 아이템이 너무 많음',3,{m:'sia',p:{bIn:0.4,bOut:0.2,open:1,gx:0.8,gy:-0.6,mC:0.5,mO:0.2,sweat:3,blush:0.9,lines:6,tear:1,pale:0.7,jolt:1}}],
 ['f6','추위인데 땀을 흘림',3,{m:'doctor',p:{bIn:0.3,bGap:0.7,open:0.55,mO:0.2,mW:1.2,teeth:1,wave:0.6,sweat:3,sweatLen:1,blush:0.6}}],
 ['f7','감동인데 아이템이 없어 놀람처럼',3,{m:'haru',p:{bIn:0.4,bOut:0.4,open:1.2,mO:0.45,mW:0.6}}],
 ['f8','잠 깬 하루가 어려 보이고 번이 하나',5,{m:'haru',p:{bIn:0.25,open:1.3,pupil:1.1,hl:3,mO:0.6,mW:0.6,puff:1,blush:0.8,lines:4,bubble:1,messy:1}}]];
var CHK=['① 바탕 표정 — 장면의 바탕 감정이 맞나','② 시선·고개 — 누구를, 어디를 보나','③ 아이템 — 장면에 맞는 아이템이 알맞은 수만큼','④ 몸짓·장면 소품 — 손·몸·먹을 것·기호','⑤ 고정값·나이 — 머리 장식·안경·성인 비율'];
P.p10_order=function(h){var step=0,last=-1;var W=560,H=330;function draw(){var v=vals(h);var k=+v.c;if(k!==last){step=0;last=k;}var F=FCASE[k];var s=svgOf(h,W,H);bg(s,W,H);
    face(s,130,140,72,FP(F[3].p),{mark:MK[F[3].m]});lab(s,130,315,F[1],{size:12.5});
    CHK.forEach(function(t,i){var y=40+i*52;var hit=i+1===F[2],done=i<step;var col=done?(hit?C.red:C.green):'#9aa5b1';var g=el('g',{style:'cursor:pointer'},s);
      el('rect',{x:250,y:y-22,width:295,height:42,rx:8,fill:done?(hit?'#fdecec':'#e8f6ec'):'#fff',stroke:col},g);ktxt(g,262,y+4,t,{size:12.5,fill:C.ink});if(done)ktxt(g,535,y+4,hit?'걸림':'통과',{size:12.5,anchor:'end',fill:col,weight:'bold'});
      g.addEventListener('click',function(){if(i===step&&step<F[2]){step++;draw();}});});
    out(h).innerHTML=step<F[2]?'점검표 '+(step+1)+'번 줄을 눌러 짚어 보세요.':'<b>처음 걸린 곳: '+CHK[F[2]-1].split(' — ')[0]+'</b>. 여기 하나만 고치는 문장을 넣어 다시 만듭니다. 아래 줄은 고친 뒤에 다시 봅니다.';}
  allIn(h,draw);draw();};
