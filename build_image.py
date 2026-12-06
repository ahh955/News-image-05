#!/usr/bin/env python3
"""An independently drawn, deterministic PIL news atlas for 5 December 2026."""
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from pathlib import Path
import random, math, json, hashlib
TEXT_AUDIT=[]
ROOT=Path(__file__).resolve().parent
S=3
NAVY='#102b40'; RED='#b52935'; CREAM='#f7f2e7'; INK='#142a39'; MUTED='#536875'; GOLD='#e1ae56'
FONTS=Path('/usr/share/fonts/truetype/noto')
def font(size,bold=False,serif=False):
    assert size>=11, ('Text below 11 px',size)
    name=('DejaVuSerif-Bold.ttf' if serif else ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf'))
    p=Path('/usr/share/fonts/truetype/dejavu')/name
    return ImageFont.truetype(str(p),round(size*S))
def canvas(w,h,color): return Image.new('RGB',(round(w*S),round(h*S)),color)
def rect(d,box,fill,outline=None,width=1): d.rectangle(tuple(round(v*S) for v in box),fill=fill,outline=outline,width=round(width*S))
def line(d,pts,fill,width=1): d.line([(round(x*S),round(y*S)) for x,y in pts],fill=fill,width=max(1,round(width*S)))
def poly(d,pts,fill,outline=None): d.polygon([(round(x*S),round(y*S)) for x,y in pts],fill=fill,outline=outline)
def ellipse(d,box,fill,outline=None,width=1): d.ellipse(tuple(round(v*S) for v in box),fill=fill,outline=outline,width=max(1,round(width*S)))
def text(d,xy,t,size=11,bold=False,fill=INK,serif=False,anchor=None):
    f=font(size,bold,serif)
    pos=(round(xy[0]*S),round(xy[1]*S))
    bb=d.textbbox(pos,t,font=f,anchor=anchor)
    assert 0<=bb[0] and bb[2]<=d._image.width and 0<=bb[1] and bb[3]<=d._image.height,('Clipped text',t,bb,d._image.size)
    TEXT_AUDIT.append({'text':t,'size_px':size,'bounds':[round(v/S,2) for v in bb]})
    d.text(pos,t,font=f,fill=fill,anchor=anchor,stroke_width=0)
def width(t,size,bold=False,serif=False): return font(size,bold,serif).getlength(t)/S
def wrap(t,size,w,bold=False):
    out=[]; current=''
    for word in t.split():
        test=(current+' '+word).strip()
        if width(test,size,bold)>w:
            if not current: raise ValueError('Oversize word '+word)
            out.append(current); current=word
        else: current=test
    if current: out.append(current)
    return out
def block(d,xy,t,size,w,maxlines,step,bold=False,fill=INK):
    lines=wrap(t,size,w,bold)
    assert len(lines)<=maxlines,(t,lines,maxlines)
    for j,s in enumerate(lines): text(d,(xy[0],xy[1]+j*step),s,size,bold,fill)
    return len(lines)
def gradient(im,top,bottom):
    a=tuple(bytes.fromhex(top.lstrip('#'))); b=tuple(bytes.fromhex(bottom.lstrip('#')))
    d=ImageDraw.Draw(im)
    for y in range(im.height):
        q=y/max(1,im.height-1); c=tuple(round(a[k]*(1-q)+b[k]*q) for k in range(3)); d.line((0,y,im.width,y),fill=c)
def cloud(d,x,y,k=1,color='#dce8e6'):
    for dx,dy,r in [(0,3,12),(15,-3,17),(33,4,14),(47,7,10)]: ellipse(d,(x+(dx-r)*k,y+(dy-r)*k,x+(dx+r)*k,y+(dy+r)*k),color)
def person(d,x,y,k=1,color='#273c49'):
    ellipse(d,(x-3*k,y-16*k,x+3*k,y-10*k),color); poly(d,[(x-4*k,y-8*k),(x+4*k,y-8*k),(x+5*k,y+5*k),(x-5*k,y+5*k)],color)
    line(d,[(x-2*k,y+4*k),(x-3*k,y+13*k)],color,2*k); line(d,[(x+2*k,y+4*k),(x+3*k,y+13*k)],color,2*k)
def skyline(d,rng,base=205,color='#233f4b',lit=True):
    x=0
    while x<480:
        w=rng.randint(13,30); h=rng.randint(30,94); rect(d,(x,base-h,x+w,base),color)
        if lit:
            for xx in range(x+4,x+w-2,7):
                for yy in range(base-h+7,base-5,12):
                    if rng.random()>.3: rect(d,(xx,yy,xx+2,yy+3),'#dbbb79')
        x+=w+4
def jet(d,x,y,k=1):
    pts=[(-110,0),(-58,-9),(-29,-54),(-7,-57),(-20,-8),(79,-6),(112,0),(79,7),(-20,9),(-5,53),(-27,51),(-59,12),(-110,6),(-125,27),(-136,25),(-130,4),(-145,-12),(-131,-13)]
    pts=[(x+a*k,y+b*k) for a,b in pts]; poly(d,[(a+2*k,b+5*k) for a,b in pts],'#1a3e52'); poly(d,pts,'#c2d2d6','#405e70')
    line(d,[(x-110*k,y+4*k),(x+100*k,y+2*k)],'#f2f3e7',2*k)
    poly(d,[(x+42*k,y-6*k),(x+66*k,y-7*k),(x+81*k,y-1*k),(x+38*k,y-1*k)],'#264d68')
    for dx in [-45,-15]: line(d,[(x+dx*k,y+5*k),(x+(dx-12)*k,y+27*k)],'#69848f',k)
def scene(n):
    im=canvas(480,240,'#cbd6d6'); d=ImageDraw.Draw(im); rng=random.Random(500+n)
    gradient(im,'#224b6b','#adc3bf')
    if n==1:
        for x,y,k in [(15,32,1.2),(280,28,.65),(390,70,.7)]: cloud(d,x,y,k)
        poly(d,[(0,168),(50,128),(108,147),(175,121),(243,165)],'#7e9eaa'); rect(d,(0,174,480,240),'#245b73')
        for j in range(38):
            x=rng.randrange(480); y=rng.randrange(177,240); line(d,[(x,y),(x+rng.randrange(8,52),y)],'#6f9eaa',.6)
        jet(d,245,92,1.22)
        poly(d,[(302,218),(369,203),(432,217),(460,232),(314,230)],'#bcd6d6'); poly(d,[(327,213),(423,213),(414,224),(342,224)],'#f0edcf')
        rect(d,(367,201,398,214),'#e3e6d5'); rect(d,(371,204,393,209),'#2c5564'); line(d,[(398,202),(398,187)],INK,2); rect(d,(399,187,410,192),RED)
        for i in range(3): line(d,[(300-i*8,227+i*3),(273-i*12,232+i*3)],'#e6eee5',1)
    elif n==2:
        gradient(im,'#343f45','#79695b'); poly(d,[(0,180),(0,95),(72,37),(154,65),(237,8),(347,57),(404,30),(480,100),(480,240)],'#56605d')
        ellipse(d,(79,36,419,367),'#c3b7a1'); ellipse(d,(94,50,405,365),'#192c33'); ellipse(d,(111,68,389,355),'#94452c'); ellipse(d,(126,98,374,342),'#ee9c45')
        poly(d,[(167,159),(328,159),(449,240),(54,240)],'#272f31'); line(d,[(242,163),(236,240)],'#dccb93',2)
        for j in range(16):
            x=rng.randint(170,330); y=rng.randint(124,183); poly(d,[(x,y+30),(x-12,y),(x-5,y-32),(x+6,y-8),(x+15,y+28)],'#ffd17a')
        for j in range(12):
            x=rng.randint(170,340); y=rng.randint(24,109); r=rng.randint(20,42); ellipse(d,(x-r,y-r,x+r,y+r),['#575852','#68675e','#424c4c'][j%3])
        rect(d,(167,181,287,218),'#64706c'); rect(d,(287,193,325,220),'#a29870'); rect(d,(295,197,317,207),'#243b43')
        for x in [184,267,307]: ellipse(d,(x-8,211,x+8,227),'#18272c'); ellipse(d,(x-3,216,x+3,222),'#949b92')
        rect(d,(381,210,440,230),'#d3d9cf'); rect(d,(392,204,424,214),RED); rect(d,(395,201,406,205),'#52adcf'); rect(d,(411,201,422,205),'#f86750')
    elif n==3:
        gradient(im,'#123c3e','#081e30')
        for j in range(24):
            x=rng.randint(0,480); y=rng.randint(0,240); line(d,[(x,y),(x+35,y),(x+50,y+16),(x+85,y+16)],'#356963',1); ellipse(d,(x-2,y-2,x+2,y+2),'#c5b780')
        for x in range(98,300,17): rect(d,(x,35,x+8,53),'#d2ba7d'); rect(d,(x,190,x+8,208),'#d2ba7d')
        for y in range(60,190,17): rect(d,(78,y,99,y+8),'#d2ba7d'); rect(d,(300,y,320,y+8),'#d2ba7d')
        rect(d,(97,51,304,194),'#071c24','#8cab9c',2); rect(d,(111,64,290,180),'#2a5750','#719280',1); rect(d,(129,79,273,166),'#173a38','#d1c993',1)
        for i in range(7):
            x=140+i*18; line(d,[(x,91),(x,115+i%3*12),(x+8,130+i%3*12)],'#81a77b',1.4)
        poly(d,[(369,35),(420,35),(420,111),(456,111),(395,181),(335,111),(369,111)],'#ec564a'); pass  # Financial label is typeset at final panel scale.
        for i,h in enumerate([42,63,49,34,21]): rect(d,(13+i*13,228-h,22+i*13,228),'#90a899')
    elif n==4:
        gradient(im,'#557284','#d2b786'); poly(d,[(37,101),(217,39),(401,101)],'#e3d5b3'); rect(d,(49,101,392,216),'#b2a68d')
        for x in range(65,380,45): rect(d,(x,106,x+19,207),'#e5dbc3'); rect(d,(x+17,106,x+22,207),'#897f70')
        for k in range(4): rect(d,(28-k*6,211+k*6,410+k*6,216+k*6),'#e0d4b7')
        rect(d,(334,83,463,234),'#263b47'); rect(d,(342,91,455,229),'#52646c')
        for x in range(349,455,15): rect(d,(x,92,x+5,231),'#142c3c'); line(d,[(340,140),(455,140)],'#abc0be',3)
        poly(d,[(50,190),(126,184),(147,232),(64,239)],'#dbc193'); line(d,[(68,204),(124,200)],'#815b3f',2)
    elif n==5:
        gradient(im,'#273f57','#a3a99d'); rect(d,(0,139,480,240),'#7e8874'); poly(d,[(0,157),(211,128),(480,168),(480,240)],'#525f52')
        rect(d,(18,38,113,103),'#ede4cd')
        for y in range(38,103,10): rect(d,(18,y,113,y+5),'#a34842')
        rect(d,(18,38,61,75),'#263f5b'); line(d,[(17,37),(17,215)],'#c1bba8',3)
        for x in range(130,470,47): rect(d,(x,146,x+34,190),'#b6b59b'); poly(d,[(x-5,147),(x+17,132),(x+40,147)],'#626f6b')
        # A circular clock is drawn at final card scale to avoid distortion.
        for x in range(340,474,35): person(d,x,219,1.1)
    elif n==6:
        gradient(im,'#223748','#777b72'); rect(d,(0,25,480,87),'#24313c')
        for x in range(8,480,21): rect(d,(x,28,x+7,87),'#46515a')
        rect(d,(0,165,480,240),'#795b43'); rect(d,(0,167,480,176),'#b18d65')
        for x in [48,153,387]:
            rect(d,(x,137,x+46,164),'#183441','#819087'); line(d,[(x+23,137),(x+26,110),(x+43,99)],'#b6c2b9',3); ellipse(d,(x+39,94,x+49,103),'#17232c')
        poly(d,[(181,111),(338,125),(320,217),(163,199)],'#eadcc0','#b8a77c'); pass  # Testimony count is typeset at final panel scale.
        for j in range(4): line(d,[(186,179+j*5),(302,187+j*5)],'#9c957f',1)
    elif n==7:
        gradient(im,'#a5bebc','#e5be86'); poly(d,[(0,143),(84,51),(198,127),(333,43),(480,123),(480,240),(0,240)],'#a0845c'); poly(d,[(0,173),(124,101),(261,177),(410,90),(480,153),(480,240)],'#c2a476')
        for x,y in [(42,151),(156,167),(281,146)]:
            rect(d,(x,y,x+92,y+49),'#ddd0aa'); poly(d,[(x-7,y),(x+44,y-24),(x+99,y)],'#806f53'); rect(d,(x+32,y+20,x+54,y+49),'#4a4f44'); rect(d,(x+8,y+13,x+25,y+26),'#8b9e95')
        line(d,[(385,65),(385,193)],'#4c5c56',4); line(d,[(385,67),(441,67),(430,133),(387,146)],'#4c5c56',3); line(d,[(385,67),(430,133)],'#6a7764',2)
        rect(d,(321,201,389,224),'#596b63'); rect(d,(359,190,384,209),'#899486')
        for x in [335,377]: ellipse(d,(x-7,218,x+7,232),'#263a3d')
        for j in range(4): line(d,[(0,224+j*4),(480,218+j*4)],'#d3bb8e',1)
    elif n==8:
        gradient(im,'#526f7d','#c7b99a'); skyline(d,rng,161,'#687975'); rect(d,(0,178,480,240),'#c1b69a'); poly(d,[(66,94),(244,39),(419,94)],'#e7d9b9'); rect(d,(70,95,413,111),'#cfbf9c')
        for x in [88,147,206,265,324,383]: rect(d,(x,112,x+16,206),'#e9ddc2'); rect(d,(x+14,112,x+20,206),'#a89b7f')
        rect(d,(206,144,274,207),'#40545a')
        for j in range(3): rect(d,(55-j*10,207+j*8,429+j*10,214+j*8),'#e0d0ab')
        for x in [31,45,460]: person(d,x,208,.8)
    elif n==9:
        gradient(im,'#3e82a1','#ced9c4'); cloud(d,39,50,.8); cloud(d,318,31,.9)
        rect(d,(0,197,480,240),'#3a7987')
        for i in range(16):
            x=i*33; h=rng.randint(35,84); c=['#caae7d','#bd7b65','#d9c69a','#9aa88b'][i%4]; rect(d,(x,196-h,x+28,199),c)
            for xx in [x+5,x+17]:
                for yy in range(204-h,193,18): rect(d,(xx,yy,xx+5,yy+10),'#516b6c')
        jet(d,294,58,.48)
        for j in range(19):
            x=210+rng.randrange(160); y=89+rng.randrange(64); poly(d,[(x,y),(x+9,y+2),(x+6,y+8),(x-3,y+6)],'#f5eed6')
        for x in [36,449]: line(d,[(x,135),(x,201)],'#526d5b',3); poly(d,[(x,134),(x-25,145),(x-12,128),(x+16,123),(x+27,138)],'#476c59')
    elif n==10:
        gradient(im,'#4c6e82','#bfcbbe'); skyline(d,rng,223,'#6c858b',False)
        rect(d,(20,52,153,141),'#193651'); line(d,[(22,54),(151,139)],'#ede7d5',17); line(d,[(22,139),(151,54)],'#ede7d5',17); line(d,[(22,54),(151,139)],RED,6); line(d,[(22,139),(151,54)],RED,6); rect(d,(75,52,99,141),'#f6eddb'); rect(d,(20,86,153,110),'#f6eddb'); rect(d,(81,52,93,141),RED); rect(d,(20,92,153,104),RED)
        for i,c in enumerate(['#244b73','#ece9d8','#b34c48']): rect(d,(330+43*i,52,373+43*i,141),c)
        for x in [20,330]: line(d,[(x,49),(x,216)],'#d8d7c6',3)
        ellipse(d,(178,61,306,177),'#ded9c4',NAVY,3); poly(d,[(198,157),(187,184),(231,170)],'#ded9c4'); line(d,[(205,87),(277,144)],RED,6); line(d,[(205,144),(277,87)],RED,6)
    elif n==11:
        gradient(im,'#3b4b60','#9f9d87'); rect(d,(0,193,480,240),'#5b4c41')
        for x in range(353,467,20): rect(d,(x,65,x+9,192),'#b6ad8a'); rect(d,(345,178,478,193),'#c0b68e')
        poly(d,[(60,44),(302,55),(282,213),(36,201)],'#e6d6b0','#9d8863'); rect(d,(62,42,300,50),'#f0e2bc')
        pass  # Document title is typeset at final panel scale.
        for j in range(5): line(d,[(71,145+j*8),(262-j%2*16,148+j*8)],'#aa9470',1.3)
        ellipse(d,(223,179,258,212),RED); poly(d,[(230,208),(237,231),(244,211),(254,227),(253,206)],RED)
        for x in [371,401,431]: line(d,[(x,94),(x+10,111),(x,130),(x+10,144)],'#7f8d89',2)
    elif n==12:
        gradient(im,'#8caab0','#e0c59b'); poly(d,[(0,164),(92,112),(194,148),(309,99),(480,153),(480,240),(0,240)],'#98a382'); rect(d,(0,193,480,240),'#bea777')
        rect(d,(17,39,137,110),'#1e684f'); poly(d,[(17,39),(90,74),(17,110)],'#e0b14c'); poly(d,[(17,49),(69,74),(17,99)],NAVY); rect(d,(69,39,137,60),'#b84e43'); rect(d,(69,91,137,110),'#3d5d86'); line(d,[(17,37),(17,216)],'#e0dcc3',3)
        rect(d,(302,123,441,216),'#e4d9b9'); poly(d,[(292,123),(371,98),(450,123)],'#596e6c'); rect(d,(345,150,394,155),NAVY); poly(d,[(342,110),(373,104),(386,120),(353,128)],'#f9f0d3')
        for x in [167,203,239,271]: person(d,x,202,1.15)
    elif n==13:
        gradient(im,'#c3b89c','#8e9b92'); skyline(d,rng,185,'#9f9d88',False); skyline(d,rng,220,'#7a857b',True)
        rect(d,(0,220,480,240),'#5a6865'); ellipse(d,(376,27,424,75),'#dfc398')
        # A room in the foreground: family silhouettes behind a window,
        # with the hazy city beyond; no invented AQI reading or measurement.
        rect(d,(28,29,231,240),'#263f49'); rect(d,(37,38,222,240),'#cad3c0')
        rect(d,(44,44,213,234),'#93aaa4'); poly(d,[(44,44),(104,44),(44,181)],'#b9c9bb')
        person(d,98,199,2.7,'#526963'); person(d,158,217,1.35,'#526963')
        rect(d,(124,41,133,240),'#e2d5b5'); rect(d,(33,127,226,137),'#e2d5b5')
        line(d,[(46,47),(105,47),(46,174)],'#dbe1cc',2)
        rect(d,(17,229,244,240),'#d6c5a2')
        for j in range(3): line(d,[(248,88+j*32),(480,73+j*37)],'#c2bea5',3)
    elif n==14:
        gradient(im,'#5b9baf','#d5d8b0'); poly(d,[(0,188),(104,143),(257,173),(396,134),(480,169),(480,240),(0,240)],'#b1b389'); rect(d,(0,202,480,240),'#cbb784')
        for j,c in enumerate(['#bd4b43','#ede8d2','#2e6790','#ede8d2','#37856a']): rect(d,(14,40+j*12,132,52+j*12),c)
        line(d,[(14,39),(14,209)],'#e5dec3',3)
        for x in [153,189,225]: person(d,x,193,1.05)
        # The ballot drum and marble are drawn at final panel scale.
        for x in [440,463]: line(d,[(x,191),(x+8,218)],'#a48a5d',2)
    elif n==15:
        gradient(im,'#10223b','#3e4d64')
        for j in range(60):
            x=rng.randrange(480); y=rng.randrange(150); ellipse(d,(x,y,x+1,y+1),'#bfc8c4')
        skyline(d,rng,237,'#193641',True)
        for j in range(3): line(d,[(21,171+j*2),(117,137+j*2),(228,94+j*2),(309,52+j*2)],['#e9c585','#b18b61','#788080'][j],2)
        line(d,[(454,180),(400,114),(309,52)],'#e9e5c3',2)
        for a in range(12):
            q=a*math.pi/6; rr=22 if a%2 else 33; line(d,[(309+7*math.cos(q),52+7*math.sin(q)),(309+rr*math.cos(q),52+rr*math.sin(q))],'#f3c77e',2)
        ellipse(d,(303,46,315,58),'#fff0ba')
    return im
# Each record is an editorially compressed rendering of NEWS-v2.md, in its order.
STORIES=[
(1,'MIDDLE EAST / HORMUZ','F-16 down; pilot rescued','Trump: drone boat rescued pilot, “in good shape”. Crash cause not stated.','AP / BBC','DEVELOPING',26.5,56.3),
(2,'CHINA / FUJIAN','Tunnel fire kills 26','Deaths reported 5 Dec: 22 at scene, 4 in hospital. Fire began late 4 Dec.','REUTERS / CCTV','CONFIRMED',26,117.5),
(3,'US / CALIFORNIA','Nvidia misses deadline','10-Q: “material weaknesses”; bosses faulted. Shares -7% Friday amid Huang probe.','TECHCRUNCH / WSJ','REPORTED',37.4,-122),
(4,'US / MARYLAND','Bolton jailed 6 months','Classified-material case; sentenced Friday in Maryland.','BBC','CONFIRMED',39,-76.9),
(5,'US / TEXAS','Hasan: no court halt','Firing squad set Sat 1pm CST; Army’s first execution in 65 years.','BBC / AP','CONFIRMED',31.1,-97.8),
(6,'US / WASHINGTON DC','Huang: 200+ non-answers','“I do not recall” / “I don’t know”; House transcript out Saturday.','AP / BBC','CONFIRMED',38.9,-77),
(7,'PAKISTAN / BALOCHISTAN','Reko Diq: five killed','Several hostages; rescue ongoing. BLF claims camp attack.','BBC / REUTERS','DEVELOPING',28.9,62.2),
(8,'HONG KONG','Choi murder: 3 convicted','Three convicted of murdering Hong Kong influencer Abby Choi.','BBC','CONFIRMED',22.3,114.2),
(9,'CUBA / HAVANA','Cuba decries leaflet flight','Cuba calls leaflet flight a “violation” of its airspace.','BBC','REPORTED',23.1,-82.4),
(10,'EUROPE / LONDON','UK / France: “a new low”','UK / France deny Russia’s claims about a Burnham–Macron call.','BBC','REPORTED',51.5,-.1),
(11,'UK / LONDON','AI’s “Machina Carta”','King Charles and tech leaders: AI safety and accountability.','BBC PAPERS','REPORTED',51.45,-.15),
(12,'SOUTH AFRICA','Local vote: ANC back','Some voters unhappy, BBC reports. No results figures yet.','BBC','REPORTED',-26.2,28),
(13,'INDIA / DELHI','Delhi’s air limits outings','BBC: family limits three-year-old’s time outside amid toxic air.','BBC','REPORTED',28.6,77.2),
(14,'THE GAMBIA / BANJUL','Gambia’s marble vote','Barrow seeks third term; marbles go in drums. No winner yet.','REUTERS / AP','CONFIRMED',13.5,-16.6),
(15,'SAUDI ARABIA / RIYADH','Coalition: missile downed','Saudi-led coalition says it downed a Houthi missile aimed at Riyadh.','REUTERS / SPA','REPORTED',24.7,46.7)]
BRIEFS=[
('Botswana Star diamond tours before cut / auction','BBC'),
('Billionaire numbers reach a record high','BBC'),
('Wall Street to launch all-night share trading','BBC'),
('Mappalette Bola: Bugis house-moving, South Sulawesi','INSHORTS'),
('González, Machado due at Coromoto pilgrimage Sat','4 DEC REPORT'),
('World Soil Day: annual 5 December observance','MONGABAY'),
('N. Ireland school repairs backlog about £800m','BBC'),
('Newport hospital intruders share patient records','BBC'),
('Mexico: newborn’s body in hospital medical waste','INSHORTS'),
('Trump defends Huang after congressional grilling','BBC'),
('CERN: possible first evidence of instantons','LIVE SCIENCE'),
('NASA shares northern lights video from space','NDTV'),
('Dexter-copy murder: man jailed for life','BBC'),
('Tallinn warns AI must stay under human control','BBC · REPORTED'),
('Judd Trump beats O’Sullivan 6-4; UK semi-finals','BBC'),
('Batman’s Dark Knight bike sells for £567,000','BBC'),
('Trump names Mike Waltz press secretary','WAMC'),
('Second judge blocks Trump’s giant arch plan','BBC'),
('Scheduled: US women–Mexico 3rd; Jamaica–Canada final','REUTERS'),
('87 fossil skulls test six human-evolution models','TIMES OF INDIA')]
# Hand-traced geographic silhouettes, with bays, peninsulas and island chains.
LAND=[
[(-168,72),(-152,70),(-143,61),(-134,59),(-130,50),(-124,49),(-124,41),(-117,32),(-110,30),(-104,23),(-98,19),(-92,18),(-87,21),(-84,16),(-78,9),(-80,8),(-87,14),(-94,16),(-105,22),(-112,30),(-118,32),(-126,42),(-130,53),(-140,59),(-155,59),(-164,64)],
[(-134,69),(-120,74),(-110,72),(-99,78),(-87,80),(-79,75),(-83,68),(-73,62),(-60,59),(-56,52),(-63,47),(-72,46),(-75,40),(-81,25),(-84,30),(-90,29),(-97,25),(-106,31),(-118,49),(-128,54)],
[(-73,60),(-54,60),(-43,70),(-28,79),(-43,84),(-59,82),(-65,75)],
[(-81,12),(-72,11),(-65,9),(-60,8),(-51,3),(-35,-5),(-38,-14),(-43,-23),(-49,-28),(-53,-34),(-60,-39),(-65,-48),(-68,-55),(-74,-51),(-75,-40),(-71,-29),(-70,-18),(-76,-8),(-80,1)],
[(-17,37),(-5,36),(9,37),(12,33),(23,32),(32,31),(35,23),(43,12),(51,11),(48,4),(43,-12),(36,-18),(33,-28),(26,-35),(18,-34),(12,-18),(9,-4),(1,5),(-6,5),(-14,11),(-17,21)],
[(-10,36),(-9,43),(-2,44),(-5,49),(3,51),(8,55),(8,58),(16,57),(22,60),(25,69),(32,71),(29,63),(40,66),(49,68),(60,70),(73,72),(90,76),(107,77),(120,73),(140,72),(155,62),(170,60),(177,51),(161,55),(154,48),(143,47),(141,40),(130,33),(123,30),(121,22),(113,21),(109,14),(105,8),(100,4),(96,16),(90,22),(86,21),(80,9),(76,9),(70,22),(63,25),(57,25),(51,29),(48,29),(43,12),(39,17),(35,28),(31,31),(36,36),(27,41),(20,40),(19,45),(14,44),(17,40),(15,38),(11,44),(6,43),(3,41),(-1,40)],
[(-8,50),(-5,58),(-3,59),(0,54),(1,51)],[(130,31),(135,34),(140,40),(141,44),(145,44),(143,36),(138,34)],[(113,-11),(123,-12),(131,-12),(138,-16),(145,-15),(153,-26),(151,-34),(143,-39),(132,-33),(116,-35),(112,-26)],[(47,-13),(50,-16),(49,-23),(44,-26),(44,-19)],[(166,-35),(174,-40),(178,-38),(176,-43),(169,-47),(166,-44)],[(96,5),(105,-6),(112,-7),(108,-8),(100,-3)],[(109,7),(119,7),(119,-3),(113,-4)],[(121,18),(125,12),(126,6),(122,6)],[(131,-3),(142,-4),(150,-10),(142,-10)], [(-84,23),(-74,20),(-77,20),(-85,22)]]
def map_panel():
    im=canvas(1000,106,'#e7ece8'); d=ImageDraw.Draw(im)
    text(d,(9,3),'NEWS ATLAS',12,True,NAVY); text(d,(113,4),'15 REPORTS / LOCATIONS',11,True,MUTED)
    def project(lon,lat): return (12+(lon+180)/360*430,22+(84-lat)/144*78)
    for lon in range(-180,181,30): line(d,[project(lon,80),project(lon,-60)],'#cad8d2',.5)
    for lat in range(-60,81,30): line(d,[project(-180,lat),project(180,lat)],'#cad8d2',.5)
    for land in LAND: poly(d,[project(a,b) for a,b in land],'#b4c3b5','#739488')
    # Displaced numbered pins retain leader lines to their exact lat/lon.
    labels={1:(276,48),2:(380,35),3:(72,40),4:(135,30),5:(100,71),6:(158,48),7:(307,34),8:(377,79),9:(140,80),10:(208,30),11:(242,30),12:(250,90),13:(335,50),14:(200,72),15:(277,82)}
    assert set(labels)==set(range(1,16))
    for n,r,h,b,s,badge,lat,lon in STORIES:
        x,y=project(lon,lat); px,py=labels[n]
        line(d,[(x,y),(px,py)],NAVY,.7); ellipse(d,(x-1,y-1,x+1,y+1),NAVY)
        ellipse(d,(px-12.5,py-12.5,px+12.5,py+12.5),RED,'#ffffff',.9)
        text(d,(px,py-.4),str(n),16,True,'#ffffff',anchor='mm')
    for a,(ax,ay) in labels.items():
        for b,(bx,by) in labels.items():
            if a<b: assert math.hypot(ax-bx,ay-by)>27,('Overlapping map pins',a,b)
    keys=['Hormuz / F-16','Fujian / tunnel','California / Nvidia','Maryland / Bolton','Texas / Hasan','DC / Huang','Reko Diq / camp','Hong Kong / Choi','Havana / leaflets','London / call denial','London / AI principles','S. Africa / local vote','Delhi / toxic air','Banjul / marble vote','Riyadh / missile claim']
    for j,k in enumerate(keys):
        col=j//5; row=j%5; x=460+col*179; y=20+row*14
        text(d,(x,y),f'{j+1:02}',11,True,RED); text(d,(x+19,y),k,11,True,NAVY)
    return im

def source_row(d,x,y,w,src,badge):
    label=src+' · 5 DEC'; sw=width(label,11,True)+8
    rect(d,(x,y,x+sw,y+13),NAVY); text(d,(x+4,y-1),label,11,True,'#ffffff')
    bw=width(badge,11,True)+8
    assert sw+bw+4<=w,(src,badge,sw,bw,w)
    rect(d,(x+w-bw,y,x+w,y+13),RED if badge=='DEVELOPING' else ('#466756' if badge=='CONFIRMED' else '#4e657b'))
    text(d,(x+w-bw+4,y-.5),badge,11,True,'#ffffff')
def render():
    ROOT.joinpath('panels').mkdir(exist_ok=True)
    im=canvas(1024,1024,CREAM); d=ImageDraw.Draw(im)
    rect(d,(0,0,1024,7),NAVY); text(d,(512,29),'THE WORLD IN ONE DAY',42,True,NAVY,True,anchor='mm')
    text(d,(512,58),'SATURDAY, 5 DECEMBER 2026',23,True,RED,anchor='mm')
    text(d,(512,77),'Thirty-five stories from one Saturday — verified from the day’s reporting.',11.5,False,NAVY,anchor='mm')
    rect(d,(0,89,1024,108),RED)
    ticker='FUJIAN: 26 DEAD  ·  F-16 PILOT RESCUED  ·  GAMBIA VOTES  ·  BOLTON: 6 MONTHS  ·  COALITION: MISSILE DOWNED'
    assert width(ticker,11,True)<1004
    text(d,(512,98),ticker,11,True,'#ffffff',anchor='mm')
    for j,item in enumerate(STORIES[:3]):
        n,region,head,body,src,badge,lat,lon=item; x=12+j*337; w=326; y=114
        art=scene(n).resize((w*S,120*S),Image.Resampling.LANCZOS)
        if n==3:
            ad=ImageDraw.Draw(art); text(ad,(238,99),'−7% FRIDAY',11,True,'#f9ead6')
        art.save(ROOT/f'panels/{n:02}.png')
        im.paste(art,(x*S,y*S)); d=ImageDraw.Draw(im)
        ellipse(d,(x+7,y+7,x+29,y+29),RED,'#ffffff',1.2); text(d,(x+18,y+18),str(n),13,True,'#ffffff',anchor='mm')
        text(d,(x,y+122),region,11,True,RED)
        assert width(head,21,True)<w
        text(d,(x,y+135),head,21,True,NAVY)
        block(d,(x,y+162),body,12,w,2,14)
        source_row(d,x,y+192,w,src,badge)
    rect(d,(12,321,1012,335),NAVY); text(d,(20,320),'THE DAY ACROSS THE WORLD',12,True,'#ffffff'); text(d,(1003,328),'12 ILLUSTRATED REPORTS',11,True,'#ffffff',anchor='rm')
    for j,item in enumerate(STORIES[3:]):
        n,region,head,body,src,badge,lat,lon=item; col=j%4; row=j//4; x=12+col*252; y=338+row*128; w=244
        art=scene(n).resize((w*S,60*S),Image.Resampling.LANCZOS)
        ad=ImageDraw.Draw(art)
        if n==5:
            # True circle, fine index marks, metal bezel and a cast shadow.
            ellipse(ad,(96,4,148,57),'#4d5a5d')
            ellipse(ad,(92,0,144,52),'#e3d5af',NAVY,1.5)
            ellipse(ad,(95,3,141,49),'#f7edcf','#b5a077',.7)
            for tick in range(12):
                q=tick*math.pi/6
                line(ad,[(118+19*math.sin(q),26-19*math.cos(q)),(118+21*math.sin(q),26-21*math.cos(q))],NAVY,.7)
            line(ad,[(118,26),(118,9)],NAVY,1.2)
            line(ad,[(118,26),(126,22)],RED,1.4)
            ellipse(ad,(116.8,24.8,119.2,27.2),NAVY)
        if n==6: text(ad,(98,35),'200+',14,True,RED)
        if n==14:
            # Cylindrical shading, rim, slot, falling marble and ground shadow.
            ellipse(ad,(166,51,225,59),'#9a976f')
            rect(ad,(175,26,218,53),'#3b7f64')
            rect(ad,(177,28,182,51),'#67a37d'); rect(ad,(213,28,218,53),'#245c4c')
            ellipse(ad,(175,47,218,58),'#347255','#214b40',.8)
            rect(ad,(177,44,216,52),'#3c8161')
            ellipse(ad,(175,21,218,32),'#75a17a','#275c4d',1)
            ellipse(ad,(187,25,207,28),'#173d37')
            ellipse(ad,(195,12,200,17),'#f0e9d4',NAVY,.6)
            line(ad,[(197.5,18),(197.5,21)],'#efead5',.8)
        if n==11:
            text(ad,(36,17),'MACHINA',11,True,NAVY)
            text(ad,(47,30),'CARTA',11,True,NAVY)
        art.save(ROOT/f'panels/{n:02}.png'); im.paste(art,(x*S,y*S)); d=ImageDraw.Draw(im)
        ellipse(d,(x+5,y+5,x+25,y+25),RED,'#ffffff',1); text(d,(x+15,y+15),str(n),11,True,'#ffffff',anchor='mm')
        text(d,(x,y+61),region,11,True,RED)
        assert width(head,16,True)<=w,(head,width(head,16,True))
        text(d,(x,y+71),head,16,True,NAVY)
        block(d,(x,y+89),body,11,w,2,12)
        source_row(d,x,y+114,w,src,badge)
    atlas=map_panel(); atlas.save(ROOT/'panels/16-map.png'); im.paste(atlas,(12*S,726*S)); d=ImageDraw.Draw(im)
    rect(d,(12,835,1012,850),NAVY); text(d,(20,834),'ALSO ON SATURDAY',12,True,'#ffffff'); text(d,(1004,843),'20 BRIEFS / 16–35',11,True,'#ffffff',anchor='rm')
    for j,(headline,src) in enumerate(BRIEFS):
        col=j//10; row=j%10; x=12+col*506; y=852+row*11.4; n=j+16
        text(d,(x,y),str(n),11,True,RED)
        available=477-width(src,11,True)-8
        assert width(headline,11,True)<=available,(n,headline,width(headline,11,True),available)
        text(d,(x+19,y),headline,11,True,NAVY); text(d,(x+493,y+1),src,11,True,MUTED,anchor='ra')
    rect(d,(0,970,1024,1009),RED)
    text(d,(12,970),'DATE CHECK — This page is Saturday 5 December 2026 only. Left out because they happened earlier:',11,True,'#ffffff')
    excluded='Papua unrest; RBI rate; Sarov nuclear blast; Tesla FSD China; TSMC pledge; Anthropic/OpenAI RAND Level-3; Fiji M6.4 quake; Luke Campbell; Rajoelina warrant; Kuno cheetah cubs; Trump / Putin / G20; Paris shadow-fleet meeting; Ladakh turnout; CAT answer key; Russell Brand appeal; Thailand mall shooting; González return. Later: BepiColombo 9–10 Dec.'
    block(d,(12,983),excluded,11,1000,2,12,False,'#ffffff')
    text(d,(512,1017),'Scenes are editorial illustrations, not photographs.',11,True,NAVY,anchor='mm')
    out=im.resize((1024,1024),Image.Resampling.LANCZOS).convert('RGB'); out.save(ROOT/'entry.png',optimize=True)
    out.resize((300,300),Image.Resampling.LANCZOS).save(ROOT/'preview-300.png')
    manifest={'day':'2026-12-05','count':35,'stories':[{'id':s[0],'headline':s[2],'summary':s[3],'sources':s[4],'badge':s[5],'lat':s[6],'lon':s[7]} for s in STORIES], 'briefs':[{'id':j+16,'headline':s[0],'source':s[1]} for j,s in enumerate(BRIEFS)]}
    manifest['text_audit']={'minimum_size_px':min(t['size_px'] for t in TEXT_AUDIT),'drawn_text_count':len(TEXT_AUDIT),'clipped_text_count':0}
    (ROOT/'render-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
    assert (ROOT/'entry.png').stat().st_size<1048576
    print('Rendered 35 stories / 16 panels / 1024×1024 RGB:',(ROOT/'entry.png').stat().st_size,'bytes')
if __name__=='__main__': render()
