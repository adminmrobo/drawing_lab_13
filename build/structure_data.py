# -*- coding: utf-8 -*-
"""구조 분해 페이지의 자료. 좌표는 600×900 그림에서 눈으로 짚은 위치이고, 비율과 각도는 이 좌표로 계산한다."""
import math
def D(a, b): return math.hypot(a[0]-b[0], a[1]-b[1])
def tilt(a, b):
    t = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])); return "거의 수평" if abs(t) < 1.5 else f"{abs(t):.0f}°, 화면 {'오른쪽' if t > 0 else '왼쪽'}이 낮음"
HARU = "Haru, an adult woman in her twenties, long straight pink hair with navy streaks, one thick navy streak down the center of the bangs, two round hair buns, blue eyes"
SIA = "Sia, an adult woman in her twenties, long straight jet-black hair, gray eyes, small silver drop earrings"
MOA = "Moa, an adult woman in her twenties, long wavy ash-beige hair, white frilled headband, white ribbon over her LEFT ear (viewer's right), amber eyes"
DOC = "the Professor, an adult man in his thirties, spiky charcoal hair with a white streak at the front, very thick black eyebrows, teal rectangular glasses"
TEA = "the Art Teacher, an adult woman in her late thirties, chin-length dark navy bob, a small yellow pencil-shaped hairpin on the viewer's right, calm narrow eyes"
def P(c,*d,w=5): return [("path",q,c,w) for q in d]
def L(c,*p,w=3): return [("line",list(q),c,w) for q in p]
def dots(c,r,*p): return [("dot",q,c,r) for q in p]
def cir(cx,cy,r,c="T"): return P(c,f"M{cx-r},{cy} a{r},{r} 0 1,0 {2*r},0 a{r},{r} 0 1,0 {-2*r},0")
def ew(p): return max(x for x,_ in p)-min(x for x,_ in p)
def eh(p): return max(y for _,y in p)-min(y for _,y in p)
def face_o(cx,top,eye,hw,chin,cc=None):
    k=cx if cc is None else cc
    return P("out",f"M{cx},{top} C{cx-hw*.8:g},{top} {cx-hw-8},{eye-90} {cx-hw},{eye} C{cx-hw+3},{eye+(chin-eye)*.5:g} {k-hw*.6:g},{chin-28} {k},{chin} C{k+hw*.6:g},{chin-28} {cx+hw-3},{eye+(chin-eye)*.5:g} {cx+hw},{eye} C{cx+hw+8},{eye-90} {cx+hw*.8:g},{top} {cx},{top}Z",w=3)
FT="구조 분해 방식은 18편 포즈 구조도에서 이어졌습니다. 자리는 자동 추출이 아니라 그림을 보고 직접 짚었습니다."
APR=", wearing a black dress with a white frilled apron and a gray bow";HOOD=", wearing a lavender hoodie and a white lab coat";CARD=", wearing a camel cardigan over a white blouse with a plaid bow"
def wig(who,style,eyes): return who.split(", an adult")[0]+", an adult woman in her twenties; HAIRSTYLE CHANGE (a wig, ignore the hairstyle of the reference): "+style+"; "+eyes+" eyes"
def hx(*ps): return [("poly",p,"eye",.16) for p in ps]
def br(a,b): return f"{abs(math.degrees(math.atan2(b[1]-a[1],b[0]-a[0]))):.0f}°"
CLOSE="Framing: close-up portrait, the head fills most of the picture, cropped at the upper chest; not a full-body picture."
UP="Framing: upper body from the top of the head to the waist, the figure fills the picture; not a full-body picture."
FULL="Framing: full body, head to toe inside the frame, front view."
FACE_EN="It is a facial expression map: red lines = eyebrows, blue shapes = eyes with filled blue irises, orange shape = mouth, golden dots = sweat drops, golden lines = tears, magenta lines = symbols such as blush, gloom or trembling, golden arrow = gaze direction, yellow = the character's right arm and hand, red limb with dots = left arm and hand, teal = face center and eye level, gray = outlines."
ITEM_EN="It is a facial expression map: red lines = eyebrows, blue shapes = eyes with filled blue irises, orange shape = mouth, golden dots = sweat drops, magenta lines = symbols such as blush hatching, a vein mark, a sleep mark or a shadow on the upper face, yellow = the character's right arm and hand, red limb = left arm and hand, teal = face center and eye level, gray = outlines and props."
META = dict(repo="drawing_lab_13", series="구조 먼저 그리기 연구실 13 · 장면·풍부한 표정 편", short="장면·풍부한 표정 편", h1="구조 분해 — 바탕 표정과 아이템을 따로 꺼낸다",
 desc="완성 그림 6장에서 바탕 표정(눈썹·눈·입)과 그 위의 아이템(홍조·땀·그늘·기호)을 따로 꺼내고, 그 구조를 문장으로 옮겨 다시 만듭니다.",
 lead="같은 얼굴도 홍조 한 줄, 땀 한 방울에 속마음이 달라집니다. 부끄러움, 신맛, 잠, 우쭐함, 참기, 광기 연기의 얼굴을 하나씩 골라 바탕과 아이템을 나누어 봅니다.",
 how="그림마다 완성 그림, 구조만, 겹쳐 보기를 나란히 놓았습니다. 빨간 선이 눈썹, 파란 도형이 눈, 주황이 입입니다. 자주색은 홍조나 그늘 같은 아이템이고, 노란 점은 땀입니다.",
 note="애니풍 표정의 값입니다. 앞머리에 가린 눈썹과 얼굴 겉선은 이어서 짐작했습니다.",
 key=[("con","눈썹"),("eye","눈"),("ten","입"),("add","홍조·그늘·기호"),("sun","땀"),("RA","오른팔"),("LA","왼팔"),("T","안경"),("ln","얼굴 가운데와 눈 높이"),("out","겉선과 소품")],guide_en=ITEM_EN,foot=FT)
# 1 부끄러움 (하루)
A1=[(172,322),(195,315),(228,320),(242,345),(232,363),(205,366),(180,352)];A2=[(312,305),(340,298),(380,308),(393,330),(378,349),(340,353),(318,336)]
BL=[(205,385,222,360),(245,388,262,363),(288,388,305,363),(330,386,347,361),(366,382,382,358)]
s1=face_o(285,75,335,120,478)+P("ln","M272,250 L238,388 L285,478","M165,346 L400,328",w=3)+hx(A1,A2)+dots("eye",14,(212,343),(340,331))+P("con","M135,282 Q180,266 215,262","M290,256 Q330,258 365,273",w=8)+P("ten","M263,423 Q272,417 281,422 Q291,417 305,423",w=6)+P("add",*[f"M{a},{b} L{c},{d}" for a,b,c,d in BL],w=4)
# 2 신맛 (모아)
MS=[(238,378),(250,393),(262,388),(273,393),(277,378)]
s2=face_o(272,60,318,125,440)+P("ln","M278,250 L270,440","M150,318 L390,302",w=3)+P("eye","M150,316 Q200,292 255,318","M300,308 Q340,286 385,300",w=9)+P("con","M140,268 Q200,270 258,298","M296,292 L372,262",w=8)+[("poly",MS,"ten",.35)]+P("add","M190,355 L203,335","M210,357 L223,337","M318,350 L331,330","M340,350 L353,330",w=4)+cir(200,440,62,"out")+L("RA",[(60,640),(110,500),(150,455)],w=10)
# 3 잠든 얼굴 (시아)
s3=P("out","M215,160 C180,215 150,275 152,305 L185,352 C215,378 262,382 292,366 L330,330 C348,280 340,225 300,188 Z",w=3)+P("ln","M245,200 L275,372","M168,345 L318,238",w=3)+P("eye","M180,332 Q200,340 220,310","M255,270 Q285,275 312,243",w=9)+P("con","M153,288 L188,268","M225,235 Q260,218 300,212",w=8)+[("poly",[(264,348),(272,343),(283,345),(281,352),(270,353)],"ten",.35)]+dots("add",5,(410,128),(410,143),(410,157))+P("add","M392,76 L426,74 L392,108 L428,106",w=5)+L("RA",[(100,372),(215,372),(300,395)],w=10)
# 4 우쭐함 (모아)
B1=[(200,255),(222,243),(250,248),(254,270),(245,286),(222,288),(205,275)];B2=[(310,248),(335,235),(365,245),(371,262),(358,276),(330,276),(312,265)]
s4=face_o(285,95,265,112,386,290)+P("ln","M285,95 L276,300 L290,386","M180,270 L395,255",w=3)+hx(B1,B2)+dots("eye",14,(236,267),(337,258))+P("con","M197,221 Q215,212 240,213","M303,211 Q335,198 370,215",w=8)+P("ten","M264,326 Q290,341 313,318",w=7)+P("add","M205,300 L218,290","M222,303 L235,293","M340,290 L353,280","M357,290 L370,280",w=4)+L("LA",[(495,545),(588,650),(385,770)],w=10)
# 5 참기 (박사)
MT=[(190,445),(245,437),(270,450),(255,461),(195,463)]
_g5=P("out","M150,215 C120,260 118,340 128,395 L160,470 L215,520 L255,530 L360,455 C385,400 390,330 372,280 C350,220 250,180 150,215",w=3)+P("ln","M215,225 L190,410 L255,530","M110,348 L370,318",w=3)+P("eye","M130,342 L180,347","M240,334 L305,322",w=9)+P("con","M113,282 L186,318","M226,322 L297,264",w=15)+[("poly",MT,"ten",.35)]+P("add","M312,278 L322,290 L326,276","M330,282 L328,296 L340,298","M196,290 L203,312","M212,292 L208,314",w=4)+dots("sun",8,(316,398))
s5=_g5+P("T","M88,328 L180,318 L195,380 L105,392 Z M225,313 L320,302 L325,368 L240,378 Z M180,325 L225,318 M322,310 L390,316",w=5)+dots("sun",6,(66,316),(38,221))
# 6 광기 연기 (시아)
C1=[(170,290),(192,275),(222,275),(233,293),(222,311),(195,314),(175,305)];C2=[(295,262),(318,248),(348,250),(363,268),(350,286),(318,286),(300,275)]
MM=[(253,358),(300,347),(306,362),(290,381),(268,383),(255,370)]
s6=face_o(280,95,280,115,412,287)+P("ln","M268,110 L256,326 L287,412","M160,300 L385,258",w=3)+hx(C1,C2)+dots("eye",9,(220,291),(331,268))+P("con","M165,252 L225,246","M275,222 Q310,208 355,215",w=8)+[("poly",MM,"ten",.35)]+P("add",*[f"M{x},{205-(x-170)//9} L{x},{238-(x-170)//6}" for x in range(185,366,30)],w=4)
def mw(m,hw): return ("입 너비 ÷ 얼굴 너비",f"{ew(m)/(2*hw)*100:.0f}%","얼굴에서 가장 넓은 곳을 100%로 봅니다.")
ITEMS=[
dict(id="shy",key="st13_shy",img="m1_1a",vb="60 50 440 660",name="부끄러움 — 홍조가 콧등을 건너 이어진다",lead="홍조가 두 볼에 따로 놓이지 않고 콧등을 건너 한 줄로 이어집니다. 바탕 표정은 곤란한 눈썹과 작게 다문 입입니다.",**{"from":("01_romance.html","1부")},
 s=s1,n=[("열쇠 아이템","콧등을 건너는 홍조와 빗금",""),("홍조 너비 ÷ 얼굴 너비",f"{(382-205)/240*100:.0f}%","빗금의 왼쪽 끝에서 오른쪽 끝까지입니다."),("눈썹 기울기",br((135,282),(215,262))+" (안쪽이 높음)","화면 왼쪽 눈썹입니다."),("시선","아래","눈동자가 눈의 아래쪽에 놓였습니다.")],
 pr=[("바탕","눈썹 안쪽을 올리고 입을 작게 다뭅니다.","Base expression: eyebrows with raised inner ends, small closed wavy mouth."),("시선","아래로 비켜 봅니다.","Gaze: eyes turned downward and slightly away from the viewer."),("아이템","홍조 한 줄과 짧은 빗금을 넣습니다.","Item: one band of blush running across both cheeks and over the bridge of the nose, with short diagonal hatch lines.")],
 fix=("땀이 보이지 않아 크게 부끄러운 얼굴의 두 번째 아이템이 빠졌습니다.","Exactly ONE small sweat drop on the temple on the viewer's right; no other marks."),
 to="시아로 옮기기",who=SIA+APR,ref="sia_anime_base.png",fr=CLOSE,why="차분한 인물에게서도 홍조 한 줄이 같은 크기로 읽히는지 봅니다."),
dict(id="sour",key="st13_sour",img="m2_2a",vb="50 20 460 690",name="신맛 — 부품이 얼굴 가운데로 모인다",lead="눈, 눈썹, 입이 모두 코 쪽으로 오그라듭니다. 맛은 모이는 방향으로 그립니다.",**{"from":("02_food.html","2부")},
 s=s2,n=[("열쇠 신호","가운데로 모인 눈썹과 오므린 입",""),mw(MS,125),("눈썹 기울기",f"{br((140,268),(258,298))}, {br((296,292),(372,262))}","화면 왼쪽과 오른쪽 눈썹입니다. 둘 다 안쪽이 낮습니다."),("아이템","홍조 하나","볼에만 옅게 놓였습니다.")],
 pr=[("눈","질끈 감습니다.","Eyes: squeezed shut in two thick lines."),("눈썹","미간으로 모읍니다.","Eyebrows: drawn together and down toward the nose."),("입","작게 오므립니다.","Mouth: tiny puckered mouth, lips pressed together."),("손","레몬 반쪽을 턱 옆에 듭니다.","Hand: her right hand holds a half lemon beside the chin.")],
 fix=("감은 눈이 위로 둥글어 웃는 눈과 헷갈릴 수 있습니다.","The closed eyelids are tight and wrinkled at the outer corners, not happy arcs; a short crease between the eyebrows."),
 to="하루로 옮기기",who=HARU+HOOD,ref="haru_anime_base.png",fr=CLOSE,why="인물이 바뀌어도 부품이 가운데로 모이는지 봅니다."),
dict(id="sleep",key="st13_sleep",img="m3_2a",vb="60 40 440 660",name="잠든 얼굴 — 감은 눈이 아래로 둥글다",lead="웃는 눈은 위로 둥글고 잠든 눈은 아래로 둥급니다. 눈썹은 평평하게 풀립니다.",**{"from":("03_rest.html","3부")},
 s=s3,n=[("열쇠 신호","아래로 둥근 감은 눈",""),("고개 기울기",tilt((200,325),(285,258)),"두 눈을 이은 선으로 쟀습니다."),("눈썹 기울기",br((225,235),(300,212)),"고개 기울기보다 작으면 눈썹이 평평하게 풀린 것입니다."),("아이템","Z 기호 하나","머리 위쪽에 놓였습니다.")],
 pr=[("눈","아래로 둥글게 감습니다.","Eyes: closed, each eyelid line curving downward like a shallow bowl."),("눈썹","힘을 빼고 평평하게 둡니다.","Eyebrows: relaxed and almost flat, no frown."),("입","조금 벌립니다.","Mouth: slightly open, small and loose."),("몸","팔을 베고 책상에 엎드립니다.","Body: head resting sideways on her folded arm on a desk.")],
 fix=("입이 조금만 벌어져 다문 입처럼 보입니다.","The mouth is clearly open in a small relaxed oval; one small sleep mark floats near the head."),
 to="모아로 옮기기",who=MOA+CARD,ref="moa_anime_base.png",fr=UP,why="곱슬머리 인물에게서도 아래로 둥근 눈이 또렷한지 봅니다."),
dict(id="smug",key="st13_smug",img="m4_3a",vb="150 70 450 675",name="우쭐함 — 눈썹 꼬리와 입꼬리가 위로 향한다",lead="눈썹, 볼, 입꼬리가 모두 위를 향하고, 손은 허리에 올라갑니다.",**{"from":("04_positive1.html","4부")},
 s=s4,n=[("열쇠 신호","위로 향한 눈썹 꼬리와 입꼬리",""),("입꼬리 높이 차",f"{326-318}","화면 오른쪽 입꼬리가 더 높습니다(600×900 눈금)."),("눈썹과 눈 사이 ÷ 눈 높이",f"{(243-213)/eh(B1):.2f}배","화면 왼쪽 눈으로 쟀습니다."),("손","허리 위","화면 오른쪽 팔을 굽혀 허리에 올렸습니다.")],
 pr=[("눈썹","꼬리를 올립니다.","Eyebrows: raised, outer ends lifted."),("입","다문 채 한쪽 입꼬리를 더 올립니다.","Mouth: closed confident smile, one corner higher than the other."),("눈","크게 뜨고 정면을 봅니다.","Eyes: wide open, looking straight at the viewer."),("몸","한 손을 허리에 올립니다.","Body: her left hand on her hip, elbow out.")],
 fix=("턱이 들리지 않아 차분한 미소로 읽힙니다.","The chin is lifted a little so she looks slightly down at the viewer."),
 to="시아로 옮기기",who=SIA+APR,ref="sia_anime_base.png",fr=UP,why="차분한 인물도 턱을 들면 우쭐하게 읽히는지 봅니다."),
dict(id="endure",key="st13_endure",img="m6_2a",vb="10 20 460 690",name="참기 — 힘이 미간으로 모인다",lead="눈썹이 미간으로 내려오고 이를 악뭅니다. 핏줄 표시와 땀이 참는 세기를 알려 줍니다.",**{"from":("06_negative1.html","6부")},
 s=s5,g=_g5,n=[("열쇠 신호","미간으로 내려온 눈썹과 악문 이",""),("눈썹 기울기",f"{br((113,282),(186,318))}, {br((226,322),(297,264))}","화면 왼쪽과 오른쪽 눈썹입니다."),("입의 높이 ÷ 너비",f"{eh(MT)/ew(MT):.2f}배","옆으로 넓게 악문 입입니다."),("아이템","핏줄 표시 하나, 땀 여러 방울","핏줄은 관자놀이에, 땀은 볼과 화면 왼쪽 머리 옆에 놓였습니다.")],
 pr=[("눈썹","미간으로 가파르게 내립니다.","Eyebrows: slanted steeply down toward the nose, with two short creases between them."),("눈","질끈 감습니다.","Eyes: squeezed shut in straight tight lines."),("입","이를 악뭅니다.","Mouth: clenched teeth shown in one clean band, corners pulled sideways."),("아이템","핏줄 표시와 땀을 하나씩 넣습니다.","Items: one small red vein mark on the temple and one sweat drop on the cheek.")],
 fix=("땀이 여러 곳에 흩어져 아이템이 둘을 넘습니다. 이 편의 원리는 둘까지입니다.","Exactly TWO marks only: the vein mark and one sweat drop; no other sweat, no steam."),
 to="모아로 옮기기",who=MOA+CARD,ref="moa_anime_base.png",fr=CLOSE,why="안경이 없고 인상이 부드러운 인물에게서도 가운데로 모이는 힘이 읽히는지 봅니다."),
dict(id="mad",key="st13_mad",img="m7_1a",vb="60 50 440 660",name="광기 연기 — 눈과 입이 엇갈린다",lead="입은 크게 웃는데 눈은 웃지 않습니다. 무대 위 악역 연기로 그린 표정입니다.",**{"from":("07_negative2.html","7부")},
 s=s6,n=[("열쇠 신호","웃는 입과 웃지 않는 눈",""),("눈동자 ÷ 눈 너비",f"{18/ew(C1):.2f}배","화면 왼쪽 눈으로 쟀습니다. 눈동자가 작아 흰자가 넓습니다."),("입의 높이 ÷ 얼굴 높이",f"{eh(MM)/(412-95)*100:.0f}%","정수리에서 턱까지를 100%로 봅니다."),("아이템","얼굴 위쪽 그늘","이 그림에서는 옅습니다.")],
 pr=[("눈","크게 뜨고 하이라이트를 뺍니다.","Eyes: wide open, small irises, no highlights, not smiling."),("입","입만 크게 웃습니다.","Mouth: wide open grin, only the mouth is smiling."),("눈썹","힘을 주지 않고 둡니다.","Eyebrows: nearly flat, not angry."),("무대","악역을 연기하는 배우로 그립니다.","Scene: an actress playing a villain on a stage, theatrical acting only.")],
 fix=("얼굴 위쪽 그늘이 옅어 밝은 웃음에 가깝게 읽힙니다.","A soft bluish shadow covers the forehead down to the eyes; the lower half of the face stays bright under a stage spotlight."),
 to="하루로 옮기기",who=HARU+HOOD,ref="haru_anime_base.png",fr=CLOSE,why="밝은 인상의 인물에게서 그늘이 엇갈림을 얼마나 키우는지 봅니다."),
]
