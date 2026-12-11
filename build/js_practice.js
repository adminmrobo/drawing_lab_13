/* ===================== 실전 연습장 (13 장면·풍부한 표정 편) ===================== */
function practice(){tpl();var root=document.getElementById('practice');if(!root)return;var tabs=root.querySelectorAll('.tabs button'),scenes=root.querySelectorAll('.scene');
  function show(id){tabs.forEach(function(b){b.classList.toggle('on',b.dataset.t===id);});scenes.forEach(function(s){s.classList.toggle('on',s.id===id);});if(history.replaceState)history.replaceState(null,'','#'+id);}
  tabs.forEach(function(b){b.addEventListener('click',function(){show(b.dataset.t);});});var hsh=(location.hash||'').slice(1);show([].some.call(scenes,function(s){return s.id===hsh;})?hsh:'assemble');
  assemble();guessDesk();workshop();desk();}
function wire(S,f){S.querySelectorAll('.ctrl input,.ctrl select').forEach(function(i){i.addEventListener(i.tagName==='SELECT'||i.type==='checkbox'?'change':'input',f);});}
function sv(S,cls,W,H,label){var s=el('svg',{viewBox:'0 0 '+W+' '+H,role:'img','aria-label':label});var g=S.querySelector(cls);g.innerHTML='';g.appendChild(s);el('rect',{x:0,y:0,width:W,height:H,fill:'#fbfcfd'},s);return s;}
var ITK=['blush','sweat','gloom','pale','jolt','tear'];

/* 아이템 조립대: 목표 장면마다 판정 규칙 */
var ASM={shyangry:['부끄러워 화냄','shyangry','haru',function(v,n){return [['눈썹 머리 내림(−0.4 이하)',v.bIn<=-0.4],['입꼬리 아래(−0.1 이하) + 이',v.mC<=-0.1&&v.teeth],['홍조 켬',v.blush],['아이템 둘 이하',n<=2]];}],
 drunk:['거나하게 취함','drunk','doctor',function(v,n){return [['홍조 켬',v.blush],['초점 풀림 0.5 이상',v.focus>=0.5],['입꼬리 위(0.3 이상)',v.mC>=0.3],['둥근 기호',v.bubble]];}],
 tired:['밤샘 피곤','tired','sia',function(v,n){return [['눈 반쯤(0.3~0.6)',v.open>=0.3&&v.open<=0.6],['눈 밑 그늘',v.dark],['입꼬리 올리지 않음(0.2 이하)',v.mC<=0.2],['홍조 없음',!v.blush]];}],
 cold:['추위','cold','doctor',function(v,n){return [['미간 모음(0.5 이상)',v.bGap>=0.5],['이 악묾',v.teeth],['창백 + 떨림',v.pale&&v.shake],['땀 없음',!v.sweat]];}]};
function assemble(){var S=document.getElementById('assemble');if(!S)return;var q=function(n){return S.querySelector('[name='+n+']');};var touched=false,hit={};
  function upd(e){if(e)touched=true;var tk=q('target').value,A=ASM[tk];var v={};['bIn','bGap','open','focus','mC','mO'].forEach(function(n){v[n]=+q(n).value;});['teeth','blush','sweat','gloom','pale','jolt','tear','dark','bubble','shake'].forEach(function(n){v[n]=q(n).checked;});
    var n=ITK.filter(function(k){return v[k];}).length;var it=A[3](v,n);var all=it.every(function(x){return x[1];});if(all&&touched)hit[tk]=1;
    board(S.querySelector('.board'),it.map(function(x){return [x[0],x[1]?'맞음':'아직',x[1]];}));
    var p={bIn:v.bIn,bGap:v.bGap,open:v.open,cc:0,focus:v.focus,mC:v.mC,mO:v.mO,teeth:v.teeth?1:0,blush:v.blush?0.8:0,lines:v.blush?4:0,sweat:v.sweat?1:0,gloom:v.gloom?0.6:0,pale:v.pale?0.6:0,jolt:v.jolt?1:0,tear:v.tear?1:0,dark:v.dark?0.9:0,bubble:v.bubble?1:0,shake:v.shake?1:0,wave:tk==='cold'&&v.teeth?0.5:0};
    var s=sv(S,'.g1',430,320,'내 얼굴');face(s,215,140,80,p,{mark:MK[A[2]]});lab(s,215,312,'내 얼굴 · 아이템 '+n+'개');
    var s2=sv(S,'.g2',360,320,'목표 견본');face(s2,180,140,80,FP(NAMED[A[1]][1]),{mark:MK[A[2]]});lab(s2,180,312,'목표: '+A[0]+(hit[tk]?' ✓':''));
    var M=[!!hit.shyangry,!!hit.cold,Object.keys(hit).length===4];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','박사','목표: '+A[0]+'. 맞은 항목 '+it.filter(function(x){return x[1];}).length+' / 4.'],['moa','e10','모아',all?'평가단이 '+A[0]+'(으)로 읽었어요!':'아직 맞지 않은 곳이 있어요. 위 판에서 빨간 줄을 보세요.'],['fruitfly','e09','초파리',{shyangry:'화난 바탕에 홍조 층. 아이템은 둘까지.',drunk:'홍조만으론 부끄러움이야. 초점을 풀어.',tired:'피곤은 빼는 표정. 눈 밑 그늘을 잊지 마.',cold:'추위는 힘이 들어가. 땀이 아니라 창백과 떨림.'}[tk]]]);}
  wire(S,upd);upd();}

/* 장면 감별대 */
var G1=['shy','doki','jealous','longing','yummy','yuck','drunk','hungry','tired','asleep','wake'],G2=['serious','joke','fresh','doya','moved','comfy','please','beg','amazed','endure','pain','cold','madness','scheme','sneer','cover'];
var GPOOL=['shy','doki','jealous','longing','yummy','drunk','tired','asleep','serious','joke','doya','moved','endure','cold','scheme','cover'];
var GMOD={shy:'haru',doki:'haru',jealous:'haru',longing:'haru',yummy:'moa',drunk:'doctor',tired:'sia',asleep:'sia',serious:'moa',joke:'moa',doya:'moa',moved:'haru',endure:'doctor',cold:'doctor',scheme:'sia',cover:'sia'};
function guessDesk(){var S=document.getElementById('guess');if(!S)return;var r=rng(Date.now()%9973+3);var cur=null,streak=0,s1={},s2={},wrong=0,touched=false;
  var box=S.querySelector('.gopts');box.innerHTML='<div class="opts erow">'+GPOOL.map(function(e){return '<button type="button" data-e="'+e+'">'+NAMED[e][0]+'</button>';}).join('')+'</div>';
  function next(){var k;do{k=GPOOL[Math.floor(r()*GPOOL.length)];}while(k===cur&&GPOOL.length>1);cur=k;box.querySelectorAll('button').forEach(function(b){b.classList.remove('ok','no');});draw();}
  function draw(){var s=sv(S,'.g1',430,300,'맞힐 얼굴');face(s,215,130,80,FP(NAMED[cur][1]),{mark:MK[GMOD[cur]]});S.querySelector('.g1').setAttribute('data-ans',cur);upd();}
  box.querySelectorAll('[data-e]').forEach(function(b){b.addEventListener('click',function(){touched=true;var ok=b.dataset.e===cur;if(ok){streak++;if(G1.indexOf(cur)>=0)s1[cur]=1;else s2[cur]=1;b.classList.add('ok');}else{streak=0;wrong++;b.classList.add('no');}
    var said='정답: '+NAMED[cur][0];upd(said);if(ok)setTimeout(next,600);});});
  function upd(said){var n1=Object.keys(s1).length,n2=Object.keys(s2).length;board(S.querySelector('.board'),[['연속 정답',streak,streak>=3],['1관 장면 표정',n1+' / 5',n1>=5],['2관 풍부한 표정',n2+' / 5',n2>=5],['틀림',wrong,wrong===0]]);
    var M=[streak>=3,n1>=5,n2>=5];if(touched)missions(S.querySelector('.missions'),M,true);
    var s2v=sv(S,'.g2',360,200,'맞힌 표정');GPOOL.forEach(function(e,i){var x=12+(i%4)*86,y=12+Math.floor(i/4)*46;var ok=s1[e]||s2[e];el('rect',{x:x,y:y,width:80,height:38,rx:7,fill:ok?'#e8f6ec':'#f2f4f7',stroke:ok?C.green:'#d5dbe2'},s2v);ktxt(s2v,x+40,y+24,NAMED[e][0].replace('(섬뜩한 웃음)','')+(ok?' ✓':''),{size:11.5,anchor:'middle',fill:C.ink});});
    say(S.querySelector('.talk'),[['doctor','e10','박사',said||'표정 하나를 고르세요. 바탕 → 시선 → 아이템 → 몸짓 순서로 보세요.'],['haru','e10','하루','홍조가 있으면 연애·취함·감동 가운데 하나예요. 초점과 눈썹을 보세요.'],['fruitfly','e09','초파리','웃는 입인데 눈이 안 웃으면 꿍꿍이나 얼버무림이야.']]);}
  next();}

/* 장면 문장 공방 */
var XK=['scene','base','gaze','item','gest','who','frame'],XN={scene:'장면',base:'바탕 표정',gaze:'시선·고개',item:'아이템(개수)',gest:'몸짓·소품',who:'인물·고정값',frame:'구도·배경'};
var XS={scene:[['','(고르기)'],['shy','칭찬받아 부끄러움'],['tired','밤샘 다음 날'],['yummy','맛있는 첫입'],['doya','발표를 마친 우쭐함']],
 base:[['','(고르기)'],['shysmile','부끄러운 웃음'],['tired','피곤(빼는 표정)'],['yummy','먹는 중(부푼 볼·감은 눈)'],['doya','위로 향한 부품'],['joy','그냥 웃음']],
 gaze:[['','(고르기)'],['away','옆으로 피함'],['down','아래로'],['front','정면'],['food','음식에서 살짝 벗어남']],
 item:[['','(고르기)'],['blush2','ONLY 홍조 + 땀 하나'],['blush1','ONLY 홍조'],['dark1','ONLY 눈 밑 그늘'],['spark1','ONLY 반짝임'],['many','홍조, 땀, 눈물(개수 없이)']],
 gest:[['','(고르기)'],['cheek','손을 볼에'],['chin','턱을 괴고 책상에'],['bun','빵을 들고 입가에 부스러기'],['hip','손을 허리에'],['none','(몸짓 없음)']],
 who:[['','(고르기)'],['haru','하루(고정값 + 기준 시트, 성인)'],['name','이름만']],frame:[['','(고르기)'],['bust','가슴 위, 흰 배경'],['none','(적지 않음)']]};
var XE={shy:{base:'shysmile',gaze:['away','down'],item:['blush2','blush1'],gest:['cheek']},tired:{base:'tired',gaze:['down'],item:['dark1'],gest:['chin']},yummy:{base:'yummy',gaze:['food'],item:['blush1'],gest:['bun']},doya:{base:'doya',gaze:['front'],item:['spark1'],gest:['hip']}};
var XT={scene:{shy:'Scene: she was just praised by the Professor.',tired:'Scene: the morning after an all-night experiment.',yummy:'Scene: first bite of a cream bun.',doya:'Scene: just finished a successful presentation.'},
 base:{shysmile:'Expression: brows slightly raised in the middle, eyes softly curved, small shy smile.',tired:'Expression: brows and eye corners drooping, eyes half-open, lips slightly parted.',yummy:'Expression: eyes closed in bliss, brows relaxed and lowered, cheeks puffed while chewing.',doya:'Expression: brow tails, cheeks and mouth corners all lifted, confident grin.',joy:'Expression: smiling.'},
 gaze:{away:'Gaze: glancing away to the side.',down:'Gaze: looking down.',front:'Gaze: straight at the viewer, chin slightly raised.',food:'Gaze: drifting away from the food.'},
 item:{blush2:'Symbols: ONLY a blush with short diagonal lines and one sweat drop; no other symbols.',blush1:'Symbols: ONLY a soft blush; no other symbols.',dark1:'Symbols: ONLY dark circles under the eyes; no other symbols.',spark1:'Symbols: ONLY small sparkles; no other symbols.',many:'Symbols: blush, sweat, tears.'},
 gest:{cheek:'Gesture: one hand touching her cheek.',chin:'Gesture: chin resting on her hand at the desk.',bun:'Gesture: holding the bun, a crumb at the corner of the mouth.',hip:'Gesture: hand on her hip.',none:'(no gesture)'}};
function wsPrompt(o){var L=[],score=0,miss=[],warn=[];var ex=XE[o.scene];
  if(o.scene){score++;L.push(XT.scene[o.scene]);}else miss.push('장면');
  if(o.base){score++;L.push(XT.base[o.base]);if(ex&&ex.base!==o.base)warn.push('바탕 표정이 장면과 맞지 않습니다 — 장면이 읽히지 않을 수 있어요(10부 ①).');}else miss.push('바탕 표정');
  if(o.gaze){score++;L.push(XT.gaze[o.gaze]);if(ex&&ex.gaze.indexOf(o.gaze)<0)warn.push(o.scene==='doya'&&o.gaze==='down'?'우쭐함에 내려다보는 시선 — 비웃음으로 넘어갑니다(10부 ②).':'시선이 장면과 맞지 않습니다(10부 ②).');}else miss.push('시선');
  if(o.item){score++;L.push(XT.item[o.item]);if(o.item==='many')warn.push('개수를 적지 않아 AI가 아이템을 덧붙입니다(9부 3단계).');else if(ex&&ex.item.indexOf(o.item)<0)warn.push('아이템이 장면과 부딪힙니다(10부 ③).');}else miss.push('아이템');
  if(o.gest){score++;L.push(XT.gest[o.gest]);if(ex&&o.gest!=='none'&&ex.gest.indexOf(o.gest)<0)warn.push('몸짓·소품이 장면과 맞지 않습니다(10부 ④).');}else miss.push('몸짓');
  if(o.who){score++;L.push(o.who==='haru'?'Character: Haru, adult in her twenties with adult proportions — EXACTLY TWO hair buns, ONE navy streak in the CENTER of the bangs; attach the reference sheet.':'Character: Haru.');if(o.who==='name')warn.push('이름만 적으면 고정값과 나이가 흔들립니다(10부 ⑤).');}else miss.push('인물');
  if(o.frame){score++;L.push(o.frame==='bust'?'Bust portrait, plain white background.':'(framing not set)');}else miss.push('구도');
  return {text:L.join('\n'),score:score,miss:miss,warn:warn};}
function workshop(){var S=document.getElementById('workshop');if(!S)return;var touched=false;var box=S.querySelector('.ow');
  box.innerHTML=XK.map(function(k){return '<label>'+XN[k]+' <select name="'+k+'">'+XS[k].map(function(o){return '<option value="'+o[0]+'">'+o[1]+'</option>';}).join('')+'</select></label>';}).join('');
  var job=S.querySelector('[name=job]');var hitA=false,hitB=false;
  function get(){var o={};XK.forEach(function(k){o[k]=S.querySelector('[name='+k+']').value;});return o;}
  function upd(e){if(e)touched=true;var o=get(),r=wsPrompt(o);var add=job.value==='edit'?'\nInpaint ONLY the brows, eyes, mouth and cheeks; keep the hair buns, navy streak, clothes and framing unchanged.':job.value==='sheet'?'\nSame framing and size as the attached base image (12-scene sheet).':'';S.querySelector('.g1 pre').textContent=r.text+add;
    var need={key:o.who==='haru'&&o.frame==='bust',edit:o.who==='haru'&&!!o.base,sheet:o.who==='haru'&&o.frame==='bust'&&!!o.item&&o.item!=='many'}[job.value];
    if(touched&&o.scene==='shy'&&o.base==='shysmile'&&(o.gaze==='away'||o.gaze==='down')&&o.item==='blush2')hitA=true;
    if(touched&&o.scene==='tired'&&o.base==='tired'&&o.gaze==='down'&&o.item==='dark1')hitB=true;
    board(S.querySelector('.board'),[['점검표',r.score+' / 7',r.score===7],['요청 상황 맞춤',need?'맞음':'부족',need],['충돌 경고',r.warn.length+'개',r.warn.length===0],['부끄러움·밤샘',(hitA?'부끄러움 ✓ ':'부끄러움 · ')+(hitB?'밤샘 ✓':'밤샘'),hitA&&hitB]]);
    var s=sv(S,'.g2',360,300,'문장대로 그린 견본');var p=o.base?FP(NAMED[o.base][1]):FP();
    if(o.gaze==='away')p.gx=-0.8;if(o.gaze==='down'){p.gy=0.6;p.pitch=o.scene==='doya'?0.5:-0.2;if(o.scene==='doya'){p.gloom=0.3;p.bGap=0.5;}}if(o.gaze==='front'){p.gx=0;p.gy=0;}
    if(o.item==='many'){p.blush=0.8;p.lines=4;p.sweat=2;p.tear=1;p.jolt=1;}if(o.item==='blush2'){p.blush=0.8;p.lines=4;p.sweat=1;}if(o.item==='blush1'){p.blush=0.6;p.sweat=0;}if(o.item==='dark1'){p.dark=0.9;p.sweat=0;}if(o.item==='spark1')p.spark=1;
    if(o.gest==='cheek')p.hand='cheek';if(o.gest==='chin')p.hand='chin';if(o.gest==='bun')p.crumb=1;if(o.gest==='none')p.hand='';
    face(s,180,130,74,p,{mark:o.who==='haru'?'haru':''});
    var M=[r.score===7&&r.warn.length===0,hitA,hitB];if(touched)missions(S.querySelector('.missions'),M,true);
    say(S.querySelector('.talk'),[['doctor','e10','박사','요청 상황: '+job.options[job.selectedIndex].text+'. '+(need?'필요한 조각이 들어 있다.':'이 상황에 꼭 필요한 조각이 빠졌다(인물·고정값과 구도부터).')],['haru','e10','하루','점검표 '+r.score+' / 7'+(r.miss.length?', 빠진 것: '+r.miss.join(', '):'!')],['fruitfly','e09','초파리',r.warn.length?r.warn[0]:'충돌 없음. 조각이 서로 맞아.']]);}
  wire(S,upd);var cp=S.querySelector('.copy');if(cp)cp.addEventListener('click',function(){var t=S.querySelector('.g1 pre').textContent;if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){cp.textContent='복사했습니다';},function(){cp.textContent='직접 선택해 복사하세요';});});upd();}

/* 진단 데스크 */
var DESK_CA=['① 바탕 표정이 다름(화남)','② 시선이 내려다봄','④ 먹는 중의 볼·소품 없음','① 눈과 입의 엇갈림 없음','③ 아이템 과다','③ 아이템이 장면과 반대','③ 아이템 없음','⑤ 고정값·나이 흔들림'];
var DESK_SYM=['칭찬받아 부끄러운 장면인데 눈썹이 내려가 화난 것 같다','발표를 마친 우쭐한 얼굴인데 턱을 들고 내려다봐 얄밉다','맛있는 첫입인데 입에 아무것도 없이 웃기만 한다','무대 악역의 섬뜩한 웃음인데 입이 웃지 않아 그냥 화났다','얼버무리는 얼굴에 땀·홍조·눈물·창백·깜짝이 모두 붙었다','추운 아침인데 땀이 줄줄 흐르고 볼이 달아올랐다','감동한 얼굴인데 반짝임도 홍조도 눈물도 없어 놀란 것 같다','잠 깬 하루가 아이처럼 보이고 번이 하나뿐이다'];
function desk(){var S=document.getElementById('desk');if(!S)return;var CA=DESK_CA,SYM=DESK_SYM;
  var cur=0,streak=0,seen={},wrong=0,right=0,touched=false;var r=rng(Date.now()%9999+1);
  function next(){cur=Math.floor(r()*8);S.querySelector('.sym').textContent='증상: '+SYM[cur];var o=S.querySelector('.deskopts');o.innerHTML='';
    var opts=[cur];while(opts.length<4){var k=Math.floor(r()*8);if(opts.indexOf(k)<0)opts.push(k);}opts.sort(function(){return r()-.5;});
    opts.forEach(function(k){var b=document.createElement('button');b.type='button';b.textContent=CA[k];b.addEventListener('click',function(){touched=true;if(k===cur){streak++;right++;seen[cur]=1;b.classList.add('ok');setTimeout(next,500);}else{streak=0;wrong++;b.classList.add('no');}upd();});o.appendChild(b);});upd();}
  function upd(){var n=Object.keys(seen).length;board(S.querySelector('.board'),[['연속 정답',streak,streak>=3],['맞힌 종류',n+' / 8',n===8],['맞힘',right,right>0],['틀림',wrong,wrong===0]]);
    var M=[streak>=3,n===8,right>=5&&wrong===0];if(touched)missions(S.querySelector('.missions'),M,true);
    var s=sv(S,'.g2',360,200,'맞힌 실패 종류');CA.forEach(function(t,i){el('rect',{x:16+(i%4)*86,y:20+Math.floor(i/4)*90,width:78,height:70,rx:8,fill:seen[i]?'#e8f6ec':'#f2f4f7',stroke:seen[i]?C.green:'#d5dbe2'},s);ktxt(s,55+(i%4)*86,60+Math.floor(i/4)*90,'f'+(i+1)+(seen[i]?' ✓':''),{size:14,anchor:'middle',fill:C.ink});});
    var F=FCASE[cur][3];var s1=sv(S,'.g1',430,240,'증상 얼굴');face(s1,215,110,72,FP(F.p),{mark:MK[F.m],body:false});
    say(S.querySelector('.talk'),[['doctor','e10','박사','순서: ① 바탕 → ② 시선 → ③ 아이템 → ④ 몸짓·소품 → ⑤ 고정값·나이.'],['sia','e10','시아','연속 '+streak+'개, 맞힌 종류 '+n+' / 8이에요.'],['x2','e09','평가단 X2',wrong?'틀린 건 10부 실패 카드에서 다시 보세요.':'아직 틀린 게 없어요!']]);}
  next();}

/* 빈 장면 시트 12장 (practice/sheet.html) */
var SHEET_K=['neutral'].concat(SCN);
var SHEET_TXT={neutral:['기준 무표정','정면','없음','없음'],shy:['부끄러운 웃음','옆으로 피함','홍조 + 땀','손을 볼에'],doki:['눈썹 ↑ · 반짝','상대를 봄','홍조','손을 가슴께'],jealous:['가는 눈·미간','옆(상대)','눈 밑 그늘','없음'],longing:['八자 · 촉촉','살짝 아래','홍조','없음'],
 yummy:['먹는 중(부푼 볼)','음식에서 벗어남','홍조','빵·부스러기'],yuck:['참고 삼킴','아래','창백 + 땀','손으로 입'],drunk:['홍조 · 초점 풀림','흐릿하게','둥근 기호','잔'],hungry:['八자 · 감은 눈','아래','침 · 창백','생각 구름'],
 tired:['표정 × (1 − 피로)','아래','눈 밑 그늘','턱 괴기'],asleep:['평평한 눈썹 · ∪ 눈','—','Z','고개 기울임'],wake:['눈썹–눈 멀어짐','멍하게','둥근 기호','부스스한 머리']};
function tpl(){var T=document.getElementById('tpl');if(!T)return;var sheet=T.querySelector('.tsheet');var mode='blank';
  function render(){sheet.innerHTML='';SHEET_K.forEach(function(k){var d=document.createElement('div');d.className='tcut';var nm=NAMED[k][0];
      var svg=el('svg',{viewBox:'0 0 240 200',role:'img','aria-label':nm+' 그림 자리'});el('rect',{x:0,y:0,width:240,height:200,fill:'#fff'},svg);
      if(mode==='sample')face(svg,120,95,52,FP(NAMED[k][1]),{mark:'haru',body:false});else{el('rect',{x:1,y:1,width:238,height:198,fill:'#fff',stroke:'#3a3f47','stroke-width':2},svg);el('ellipse',{cx:120,cy:100,rx:52,ry:62,fill:'none',stroke:'#d5dbe2','stroke-dasharray':'5 5','stroke-width':1.5},svg);ln(svg,68,104,172,104,{stroke:'#e3e8ee',w:1});ln(svg,120,38,120,162,{stroke:'#e3e8ee',w:1});ktxt(svg,8,18,(k==='neutral'?'기준 · ':(SCNG[k]+' · '))+nm,{size:12,fill:'#9aa5b1'});}
      d.appendChild(svg);var labs=['표정','바탕','시선','아이템','몸짓'];var vals=mode==='sample'?[nm].concat(SHEET_TXT[k]):['','','','',''];
      d.insertAdjacentHTML('beforeend',labs.map(function(l,i){return '<div class="trow'+(i?' small':'')+'"><b>'+l+'</b><span>'+vals[i]+'</span></div>';}).join(''));sheet.appendChild(d);});}
  T.querySelectorAll('[data-mode]').forEach(function(b){b.addEventListener('click',function(){mode=b.dataset.mode;T.querySelectorAll('[data-mode]').forEach(function(x){x.classList.toggle('on',x===b);});
    var f=T.querySelector('.thead');f.querySelectorAll('[data-sample]').forEach(function(x){x.textContent=mode==='sample'?x.dataset.sample:'';});render();});});
  var pr=T.querySelector('[data-print]');if(pr)pr.addEventListener('click',function(){window.print();});render();}
/* 프롬프트 복사 버튼 */
document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.promptbox .copy');if(!b||b.closest('#workshop'))return;var pre=b.parentNode.querySelector('pre');if(!pre)return;var t=pre.textContent;
  if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){b.textContent='복사했습니다';},function(){b.textContent='직접 선택해 복사하세요';});else b.textContent='직접 선택해 복사하세요';});
