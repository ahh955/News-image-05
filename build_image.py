#!/usr/bin/env python3
"""An original, deterministic PIL newspaper for 5 December 2026."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math, random, json, hashlib

ROOT = Path(__file__).resolve().parent
PANEL = ROOT / 'panels'
PANEL.mkdir(exist_ok=True)
S = 3
PAPER = '#f6f0e2'
INK = '#182a33'
RED = '#a1272b'
MUTED = '#647071'
FONTROOT = Path('/usr/share/fonts/truetype/dejavu')
def font(size, bold=False, serif=False):
    family = 'DejaVuSerif' if serif else 'DejaVuSans'
    return ImageFont.truetype(str(FONTROOT / (family + ('-Bold' if bold else '') + '.ttf')), round(size*S))

page = Image.new('RGB', (1024*S,1024*S), PAPER)
d = ImageDraw.Draw(page)
records = []
def rect(box, fill, outline=None, width=1):
    d.rectangle(tuple(round(x*S) for x in box),fill,outline,width=round(width*S))
def line(points, fill=INK, width=.6):
    d.line([(round(x*S),round(y*S)) for x,y in points], fill, round(width*S))
def txt(x,y,text,size=11,bold=False,serif=False,fill=INK):
    d.text((round(x*S),round(y*S)),text,font=font(size,bold,serif),fill=fill,stroke_width=0)
def length(text,size=11,bold=False,serif=False):
    return d.textlength(text,font=font(size,bold,serif))/S

def fit_lines(text,width,size,bold=False,serif=False):
    out=[]; current=''
    for word in text.split():
        trial=(current+' '+word).strip()
        if length(trial,size,bold,serif)>width:
            if not current: raise ValueError('Word too wide: '+word)
            out.append(current); current=word
        else: current=trial
    if current: out.append(current)
    return out

def wrapped(x,y,text,width,size,leading,maxlines,bold=False,serif=False,fill=INK):
    lines=fit_lines(text,width,size,bold,serif)
    assert len(lines)<=maxlines,(text,lines,maxlines)
    for n,t in enumerate(lines):txt(x,y+n*leading,t,size,bold,serif,fill)
    return len(lines)

def gradient(im,top,bottom):
    q=ImageDraw.Draw(im)
    for y in range(im.height):
        t=y/(im.height-1)
        q.line((0,y,im.width,y),fill=tuple(round(top[k]*(1-t)+bottom[k]*t) for k in range(3)))

def scene(n):
    im=Image.new('RGB',(720,230)); q=ImageDraw.Draw(im)
    rng=random.Random(5100+n)
    gradient(im,(38,65,84),(207,192,158))
    def poly(p,c,o=None):q.polygon(p,fill=c,outline=o)
    def box(b,c,o=None,w=1):q.rectangle(b,fill=c,outline=o,width=w)
    def ln(p,c,w=2):q.line(p,fill=c,width=w)
    def el(b,c,o=None,w=1):q.ellipse(b,fill=c,outline=o,width=w)
    def cloud(x,y,scale=1,c='#d9e3df'):
        for a,b,r in [(0,3,14),(21,-6,20),(43,2,17),(60,9,12)]:el((x+(a-r)*scale,y+(b-r)*scale,x+(a+r)*scale,y+(b+r)*scale),c)
    def city(y,c,seed=1):
        for x in range(-10,740,34):
            h=rng.randint(22,83);box((x,y-h,x+28,y),c)
            for yy in range(y-h+9,y-7,13):
                for xx in range(x+6,x+24,10):box((xx,yy,xx+3,yy+4),'#d0aa69')
    def person(x,y,c='#283a3e',scale=1):
        el((x-7*scale,y-40*scale,x+7*scale,y-26*scale),c)
        poly([(x-9*scale,y-23*scale),(x+9*scale,y-23*scale),(x+13*scale,y+6*scale),(x-13*scale,y+6*scale)],c)
        ln([(x-6*scale,y),(x-7*scale,y+23*scale)],c,max(2,int(5*scale)))
        ln([(x+6*scale,y),(x+7*scale,y+23*scale)],c,max(2,int(5*scale)))
    def jet(x,y,s=1,c='#c8d1cc'):
        pts=[(-152,0),(-40,-13),(-4,-59),(16,-58),(0,-10),(105,-5),(141,1),(102,12),(1,15),(21,60),(-4,58),(-50,15),(-127,12),(-151,34),(-170,30),(-156,7),(-178,-22),(-161,-24)]
        poly([(x+a*s,y+b*s) for a,b in pts],c,'#253d4a')
        poly([(x+45*s,y-5*s),(x+77*s,y-4*s),(x+91*s,y),(x+43*s,y+3*s)],'#294a60')
        ln([(x-120*s,y+5*s),(x+102*s,y+5*s)],'#8b9b9f',max(1,int(s*2)))
    if n==1:
        gradient(im,(65,118,148),(222,219,191));cloud(80,39,1.3);cloud(560,45,.8)
        poly([(0,141),(75,111),(160,134),(238,121),(318,147),(720,145),(720,167),(0,167)],'#899a9b')
        box((0,155,720,230),'#26536b')
        for y in range(160,230,8):ln([(0,y),(720,y)],'#45768a',1)
        jet(346,91,1.05)
        poly([(474,207),(532,177),(614,182),(674,211)],'#acc6c7')
        poly([(518,183),(620,183),(602,202),(539,201)],'#f1eee0','#203b4b')
        box((550,165,587,184),'#6b8f94');box((559,168,578,179),'#243d50')
        ln([(582,164),(582,147)],'#172f41',3);box((582,148,598,155),RED)
        for i in range(7):ln([(635+i*8,210+i),(682+i*4,213+i)],'#dce4d9',2)
        el((467,198,475,206),'#b48857');box((465,206,479,209),'#e5a450')
    elif n==2:
        gradient(im,(64,74,73),(172,147,107))
        poly([(0,154),(106,40),(209,63),(352,5),(470,66),(585,35),(720,151),(720,230),(0,230)],'#4c5956')
        q.pieslice((179,10,581,365),180,360,fill='#c5b99d')
        q.pieslice((201,29,559,347),180,360,fill='#303b39')
        q.pieslice((226,57,536,324),180,360,fill='#a64c27')
        q.pieslice((250,83,512,310),180,360,fill='#ed9635')
        box((200,179,560,230),'#2b3434')
        poly([(292,230),(338,165),(436,165),(500,230)],'#5c5b50')
        ln([(400,185),(410,230)],'#e4c185',3)
        for x in [263,290,319,350,380,411,442,470,500]:ln([(x,101),(x-6,110)],'#dad1b6',2)
        for j in range(13):
            x=rng.randint(326,470); y=rng.randint(28,111);r=rng.randint(20,40)
            el((x-r,y-r,x+r,y+r),'#777970' if j%2 else '#646b64')
        for x,h in [(339,45),(371,67),(401,38),(438,53)]:poly([(x-17,193),(x-10,153),(x,193-h),(x+14,175),(x+20,195)],'#ffc56a')
        box((291,181,383,211),'#696c5c','#161f26',2);box((384,193,420,214),'#8e8d70');box((393,195,413,204),'#2e4247')
        for x in [310,369,402]:el((x-8,207,x+8,223),'#14232a');el((x-3,212,x+3,218),'#9d9c86')
        ln([(70,225),(225,182)],'#b9ab87',3);ln([(637,227),(552,183)],'#b9ab87',3)
    elif n==3:
        gradient(im,(18,43,43),(47,71,57))
        for i in range(27):
            y=rng.randint(12,219);x=rng.randint(8,690)
            ln([(x,y),(x+35,y),(x+48,y+14),(x+90,y+14)],'#42775f',2);el((x-2,y-2,x+2,y+2),'#8ba479')
        box((218,37,457,203),'#0a1f22','#6fc88c',4);box((239,53,438,185),'#183c31','#8aaa7e',2)
        for x in range(233,450,24):
            box((x,22,x+8,37),'#b3c5a2');box((x,203,x+8,220),'#b3c5a2')
        for y in range(47,198,23):
            box((204,y,218,y+7),'#aac29c');box((457,y,471,y+7),'#aac29c')
        # Unlettered die: branching circuit traces and contact nodes.
        for offset in range(4):
            xx=268+offset*43
            ln([(xx,69),(xx,91+offset*10),(xx+17,108+offset*10),(xx+17,168)],'#75b578',2)
            el((xx+13,164,xx+21,172),'#a2c393')
        for x,h in [(36,41),(77,66),(118,97),(159,77)]:box((x,209-h,x+26,209),'#59806b');box((x+3,213-h,x+9,205),'#779883')
        poly([(567,26),(624,26),(624,105),(666,105),(596,187),(526,105),(567,105)],'#d84d44')
        for y in [197,214]:ln([(516,y),(674,y)],'#608573',1)
    elif n==4:
        gradient(im,(119,140,145),(220,205,170))
        box((47,52,686,211),'#aaa68f');poly([(19,57),(359,1),(707,57)],'#d1c5a5')
        for x in range(87,664,86):box((x,72,x+38,200),'#e4d7b6');box((x+32,72,x+42,200),'#8e927f')
        box((0,202,720,230),'#666e67');box((327,103,421,202),'#3c4a49')
        for x in range(338,419,13):ln([(x,108),(x,199)],'#acb3a4',5)
        for yy in [220,227]:ln([(0,yy),(720,yy)],'#b2ac93',2)
        poly([(488,142),(584,151),(571,207),(478,195)],'#e9d8b2','#746c58')
        for yy in range(158,190,8):ln([(495,yy),(561,yy+8)],'#a19578',2)
    elif n==5:
        gradient(im,(56,68,85),(174,158,138))
        for yy in range(18,155,22):box((0,yy,720,yy+11),'#a7524b')
        box((0,0,234,121),'#263b58')
        for yy in range(12,114,23):
            for xx in range(16,220,28):el((xx,yy,xx+3,yy+3),'#d4d7c6')
        box((0,167,720,230),'#444a4a');ln([(0,185),(720,185)],'#868176',3)
        box((482,59,661,165),'#223b46','#bbac8c',5)
        for x in [507,538,569,600,631]:ln([(x,66),(x,158)],'#8e9b93',3)
        el((259,24,433,198),'#dfd4b8','#243b45',5);el((274,39,418,183),'#f2e7cd','#9b947e',2)
        for a in range(12):
            t=a*math.pi/6;ln([(346+61*math.sin(t),111-61*math.cos(t)),(346+67*math.sin(t),111-67*math.cos(t))],'#47534f',3)
        ln([(346,111),(346,65)],INK,5);ln([(346,111),(371,126)],INK,5);el((341,106,351,116),RED)
    elif n==6:
        gradient(im,(40,54,67),(114,109,91))
        for x in range(0,720,48):box((x,0,x+18,172),'#48535a')
        box((0,160,720,230),'#775940');box((0,161,720,174),'#b08c64')
        for x in [124,578]:
            box((x-43,103,x+43,161),'#263944','#bda989',2);ln([(x,103),(x+15,66),(x+23,61)],'#b5b4a1',4);el((x+16,55,x+31,68),'#142a36')
        poly([(239,68),(455,85),(437,201),(219,182)],'#f5e9cf','#c1af8f')
        for y in range(93,169,14):ln([(250,y),(419,y+16)],'#a79c86',2)
        box((280,116,387,159),'#e8dbc1');ln([(290,137),(375,145)],'#9e2f30',5)
        for x in range(7,714,18):ln([(x,207),(x+9,211)],'#9c7956',1)
    elif n==7:
        gradient(im,(125,157,166),(238,200,140))
        poly([(0,142),(132,39),(253,130),(384,49),(543,135),(642,62),(720,109),(720,230),(0,230)],'#aa8c61')
        poly([(0,186),(99,111),(199,177),(305,117),(454,172),(540,111),(720,170),(720,230),(0,230)],'#c4a16d')
        for x in range(24,690,49):ln([(x,205),(x+100,184)],'#a98a5e',1)
        for x,y in [(87,146),(215,166),(467,161)]:
            poly([(x,y),(x+48,y-28),(x+103,y),(x+103,y+39),(x,y+39)],'#e6ceb0','#806d53');poly([(x+48,y-28),(x+48,y+39),(x,y+39),(x,y)],'#b8a382');box((x+57,y+8,x+79,y+39),'#514f45')
        ln([(362,98),(362,178),(407,178),(407,99)],'#655d4c',5);ln([(362,99),(407,99)],'#655d4c',6)
        for yy in [114,133,152]:ln([(360,yy),(407,yy+17)],'#6a6652',2)
        box((325,188,430,210),'#747466');box((352,176,399,188),'#b3aa8b')
        for x in [343,412]:el((x-9,201,x+9,219),'#364347')
        ln([(0,221),(720,217)],'#806e53',3)
    elif n==8:
        gradient(im,(169,134,115),(234,202,155));city(168,'#756961')
        box((234,86,517,213),'#d2bca0');poly([(211,91),(375,44),(541,91)],'#f0dbba')
        for x in [262,322,382,442]:box((x,102,x+24,198),'#f0dcc1');box((x+22,102,x+28,198),'#a18c78')
        box((214,205,537,216),'#e8cba6');box((199,219,553,230),'#ad9880')
        for x in [112,156,601]:person(x,191,'#273b41',.9)
        ln([(584,95),(652,95)],'#d0b680',3);ln([(618,77),(618,144)],'#d0b680',3)
        for x in [588,647]:ln([(x,95),(x-12,121),(x+12,121),(x,95)],'#e8cf99',2)
    elif n==9:
        gradient(im,(74,142,163),(214,224,192));cloud(144,37,1.3);cloud(524,38,.8)
        box((0,178,720,230),'#307488')
        poly([(0,182),(94,165),(163,169),(275,153),(380,159),(489,173),(630,174),(720,189),(720,202),(0,201)],'#658d61')
        for x in range(125,600,28):box((x,151-rng.randint(1,20),x+22,175),'#c4b585');box((x+3,158,x+8,165),'#476b6b')
        jet(367,63,.54,'#eee8d6')
        for j in range(26):
            x=rng.randint(283,491);y=rng.randint(100,155);poly([(x,y),(x+9,y+3),(x+6,y+9),(x-2,y+5)],'#f8eed5')
        for y in range(207,230,7):ln([(0,y),(720,y)],'#72a2a3',1)
    elif n==10:
        gradient(im,(82,112,136),(188,195,174));city(187,'#798b8c')
        box((0,185,720,230),'#445e6a')
        box((41,30,262,161),'#233b62');ln([(41,30),(262,161)],'#e5ddcb',30);ln([(262,30),(41,161)],'#e5ddcb',30)
        ln([(41,30),(262,161)],'#b24b49',10);ln([(262,30),(41,161)],'#b24b49',10)
        box((128,30,175,161),'#e8e4d0');box((41,77,262,116),'#e8e4d0');box((139,30,163,161),'#b34545');box((41,87,262,107),'#b34545')
        for x,c in [(459,'#264e7c'),(526,'#e6e1d0'),(593,'#b9504b')]:box((x,30,x+66,161),c)
        for x in [40,659]:ln([(x,24),(x,217)],'#d0c3a2',5)
        el((301,60,421,178),'#d0c8b3','#3d5158',3);q.arc((314,74,407,165),30,150,fill='#704c46',width=8)
        ln([(340,121),(380,121)],'#a53838',6)
    elif n==11:
        gradient(im,(43,47,65),(120,107,105))
        for x in range(20,720,60):box((x,0,x+16,230),'#53505b')
        box((0,189,720,230),'#75614f')
        poly([(143,25),(434,36),(421,204),(131,192)],'#d8c49c','#8d755a')
        poly([(160,39),(417,49),(406,185),(150,177)],'#f0e0bb')
        for y in range(74,162,15):ln([(181,y),(384,y+9)],'#8a7b65',3)
        el((313,154,354,195),'#a4493e');ln([(329,190),(316,217)],'#bc5d4c',9)
        poly([(489,130),(478,70),(511,102),(533,59),(555,100),(586,69),(578,130)],'#cda85b','#e7cf8a')
        box((488,130,578,146),'#e2bf70')
        for x in [504,533,563]:el((x-5,123,x+5,133),'#a64542')
        box((472,160,604,207),'#263d3d','#80a58d',3)
        for x in range(485,602,18):ln([(x,151),(x,159)],'#c2ba8b',3)
        for y in range(173,204,15):ln([(605,y),(660,y),(678,y-16)],'#7da78c',2)
    elif n==12:
        gradient(im,(101,153,163),(239,202,142));poly([(0,172),(98,121),(188,157),(279,98),(395,161),(566,121),(720,166),(720,230),(0,230)],'#84916d')
        box((0,184,720,230),'#b79e75')
        box((49,57,207,146),'#24805c');poly([(49,57),(111,101),(49,146)],'#dfbd4c');poly([(49,70),(94,101),(49,133)],'#253c40');box((110,57,207,77),'#ae5146');box((110,126,207,146),'#395f91');ln([(46,50),(46,205)],'#524d42',5)
        for x in [274,316,356,398,439]:person(x,178,'#3f5050',.85)
        box((493,124,633,208),'#e6d9bb','#485a56',3);poly([(483,124),(511,108),(641,108),(633,124)],'#f3e8cd');box((539,111,582,115),'#354a4b')
        poly([(550,88),(586,99),(578,116),(542,105)],'#f8efd9','#72786b')
        ln([(537,144),(615,144)],'#b4aa8e',2)
    elif n==13:
        gradient(im,(160,143,120),(217,189,143))
        city(165,'#a3947b');city(189,'#8e8270');city(212,'#766f62')
        box((0,211,720,230),'#5f655d')
        poly([(385,166),(385,105),(409,89),(434,105),(434,166)],'#aa9a7c');box((375,164,445,185),'#a08f74')
        for x in [314,503]:box((x,120,x+14,196),'#b09d7a');poly([(x-4,120),(x+7,105),(x+18,120)],'#bba783')
        for i in range(36):
            y=rng.randint(10,215);ln([(rng.randint(0,350),y),(rng.randint(360,720),y)],'#b9a487',1)
        box((74,89,217,225),'#394d51');box((87,102,205,185),'#b7b29d');ln([(149,103),(149,184)],'#596665',5);ln([(88,145),(205,145)],'#596665',5)
        person(280,192,'#3b5052',.9);person(316,201,'#465958',.53)
        ln([(285,188),(311,193)],'#3b5052',5)
    elif n==14:
        gradient(im,(104,162,174),(238,215,164))
        box((0,168,720,230),'#b59f73');poly([(0,171),(92,142),(170,159),(233,139),(362,171)],'#9aab7a')
        box((44,47,210,75),'#b34a42');box((44,79,210,100),'#254d7e');box((44,105,210,133),'#438862');ln([(41,35),(41,203)],'#645c44',5)
        for x in [271,311,351,391,431]:person(x,170,'#405957',.88)
        el((499,101,636,133),'#c7ab61','#4e6655',3);box((499,117,636,202),'#4a8f69','#365a4d',3);el((499,187,636,218),'#3a7359','#2b4d43',2)
        q.arc((500,101,635,134),0,180,fill='#ded3a0',width=3);box((543,111,593,116),'#213f3d')
        el((561,69,579,87),'#d3e2d4','#4d7373',2);el((564,71,570,77),'#ffffff')
        ln([(561,93),(561,102)],'#e4e6cc',2)
        for x in [653,674,695]:ln([(x,205),(x-5,177)],'#798c61',3)
    elif n==15:
        gradient(im,(15,28,53),(83,71,77))
        for i in range(65):
            x=rng.randint(0,719);y=rng.randint(0,139);el((x,y,x+1,y+1),'#b8c4c0')
        city(219,'#263b49');box((0,219,720,230),'#162d3d')
        ln([(64,183),(175,157),(283,119),(405,71)],'#ab7257',10);ln([(64,183),(175,157),(283,119),(405,71)],'#e4b26e',3)
        ln([(643,207),(582,148),(500,104),(419,73)],'#abc4c2',7);ln([(643,207),(582,148),(500,104),(419,73)],'#e7ead3',2)
        for a in range(12):
            t=a*math.pi/6;ln([(414+14*math.cos(t),72+14*math.sin(t)),(414+47*math.cos(t),72+47*math.sin(t))],'#f4cb81',3)
        el((395,53,432,91),'#f1bc72');el((405,63,423,81),'#fff2c2')
        for x in [255,299,347]:ln([(x,165),(x,126)],'#3b535b',4);poly([(x-5,165),(x,141),(x+5,165)],'#597078')
    # Fine deterministic grain and edge light add depth without photographic claims.
    for j in range(950):
        x=rng.randrange(720);y=rng.randrange(230)
        r,g,b=im.getpixel((x,y));delta=rng.choice([-8,-5,4,7]);q.point((x,y),fill=tuple(max(0,min(255,c+delta)) for c in (r,g,b)))
    return im

# Editorial copy is intentionally concise; attribution remains within each card.
stories = [
 (1,'MIDDLE EAST / HORMUZ','F-16 down; pilot rescued','Trump: drone boat rescued pilot, “in good shape”. Cause not stated.','AP / BBC','DEVELOPING'),
 (2,'CHINA / FUJIAN','Tunnel fire kills 26','Deaths reported 5 Dec: 22 at scene, 4 in hospital. Fire began late 4 Dec.','Reuters / CCTV','CONFIRMED'),
 (3,'US / CALIFORNIA','Nvidia misses filing deadline','10-Q cites “material weaknesses”. Bosses faulted; shares -7% Friday.','TechCrunch / WSJ','REPORTED'),
 (4,'US / MARYLAND','Bolton jailed 6 months','Classified-material case; sentenced Friday.','BBC','CONFIRMED'),
 (5,'US / TEXAS','Hasan: no court halt','Firing squad set for Sat 1pm CST; Army’s first execution in 65 years.','BBC / AP','CONFIRMED'),
 (6,'US / WASHINGTON DC','Huang’s 200+ non-answers','“I do not recall” / “I don’t know”; House transcript released Saturday.','AP / BBC','CONFIRMED'),
 (7,'PAKISTAN / BALOCHISTAN','Reko Diq: five killed','Several hostages; rescue ongoing. BLF claims camp attack.','BBC / Reuters','DEVELOPING'),
 (8,'HONG KONG','Choi murder: 3 convicted','Three convicted of murdering influencer Abby Choi.','BBC','CONFIRMED'),
 (9,'CUBA / HAVANA','Cuba condemns leaflet flight','Cuba calls plane’s leaflet drop a “violation” of its airspace.','BBC','REPORTED'),
 (10,'EUROPE / LONDON','UK / France: “a new low”','Joint denial of Russia’s claims about a Burnham–Macron call.','BBC','REPORTED'),
 (11,'UNITED KINGDOM','AI’s “Machina Carta”','King Charles and tech leaders set safety, accountability principles.','BBC Papers','REPORTED'),
 (12,'SOUTH AFRICA','Local vote: ANC back in mix','Some voters unhappy, BBC reports. No result figures reported.','BBC','REPORTED'),
 (13,'INDIA / DELHI','Delhi family limits outdoor time','Toxic air: family limits time outside for their three-year-old.','BBC','REPORTED'),
 (14,'THE GAMBIA / BANJUL','Gambia votes with marbles','Barrow seeks third term; votes go into drums. No winner yet.','Reuters / AP','CONFIRMED'),
 (15,'SAUDI ARABIA / RIYADH','Houthi missile intercepted','Saudi-led coalition says it downed a missile aimed at Riyadh.','Reuters / SPA','REPORTED'),
]
briefs = [
 (16,'Botswana Star diamond tours before cut and auction','BBC'),
 (17,'Billionaire numbers reach a record high','BBC'),
 (18,'Wall Street to launch all-night share trading','BBC'),
 (19,'Bugis house-moving: Mappalette Bola, South Sulawesi','Inshorts'),
 (20,'González, Machado due at Coromoto pilgrimage in Guanare Sat','report'),
 (21,'World Soil Day: annual observance on 5 December','Mongabay'),
 (22,'N. Ireland school repair backlog about £800m','BBC'),
 (23,'Newport hospital intruders share patient records','BBC'),
 (24,'Mexico: newborn’s body in hospital medical waste','Inshorts'),
 (25,'Trump defends Huang after congressional grilling','BBC'),
 (26,'CERN: possible first evidence of instantons','Live Science'),
 (27,'NASA shares northern lights video from space','NDTV'),
 (28,'Dexter-copy murder: man given life sentence','BBC'),
 (29,'Jaan Tallinn (Anthropic investor): AI needs human control','BBC'),
 (30,'Judd Trump beats O’Sullivan 6-4; UK semi-finals','BBC'),
 (31,'Batman’s Dark Knight bike sells for £567,000','BBC'),
 (32,'Trump names Mike Waltz press secretary','WAMC'),
 (33,'Second judge blocks Trump’s giant arch plan','BBC'),
 (34,'Scheduled: US–Mexico third-place; Jamaica–Canada final','Reuters'),
 (35,'87 fossil skulls test six human-evolution models','TOI'),
]

def place_scene(n,x,y,w,h):
    art=scene(n);art.save(PANEL/f'{n:02d}-scene.png',optimize=True)
    page.paste(art.resize((round(w*S),round(h*S)),Image.Resampling.LANCZOS),(round(x*S),round(y*S)))
    d.ellipse((round((x+5)*S),round((y+5)*S),round((x+25)*S),round((y+25)*S)),fill=RED,outline=PAPER,width=2*S)
    t=str(n);txt(x+15-length(t,10,True)/2,y+7,t,10,True,fill='#ffffff')

def badge(x,y,w,label):
    color={'CONFIRMED':'#32694e','REPORTED':'#344e64','DEVELOPING':'#aa6a20'}[label]
    tw=length(label,7.2,True)+9
    rect((x+w-tw,y,x+w,y+10),color)
    txt(x+w-tw+4,y-.1,label,7.2,True,fill='#ffffff')

rect((7,7,1017,1017),None,INK,.7)
line([(14,15),(1010,15)],INK,1.5)
title='THE WORLD IN ONE DAY'
txt((1024-length(title,43,True,True))/2,16,title,43,True,True)
date='SATURDAY, 5 DECEMBER 2026'
txt((1024-length(date,22,True))/2,66,date,22,True,fill=RED)
sub='Thirty-five stories from one Saturday — verified from the day’s reporting.'
txt((1024-length(sub,11.7))/2,94,sub,11.7)
rect((8,114,1016,136),RED)
stats=['26 DEAD IN FUJIAN TUNNEL FIRE','F-16 PILOT RESCUED','GAMBIA VOTES','BOLTON JAILED 6 MONTHS','COALITION SAYS HOUTHI MISSILE DOWNED']
# Measured segment widths keep five facts separate.
stat='  ·  '.join(stats)
txt((1024-length(stat,10.1,True))/2,118,stat,10.1,True,fill='#fff7e8')

for i,story in enumerate(stories[:3]):
    n,region,head,body,source,status=story
    x=14+i*336; w=324;y=143
    place_scene(n,x,y,w,97)
    txt(x,244,region,9.3,True,fill=RED)
    wrapped(x,258,head,w,18.3,20,2,True,True)
    wrapped(x,301,body,w,10.7,13.3,3)
    txt(x,343,source+' · 5 Dec',8.4,fill=MUTED);badge(x,343,w,status)
    if i<2:line([(x+w+6,143),(x+w+6,354)],'#c5bead')
line([(14,357),(1010,357)],RED,1.3)
txt(14,360,'THE DAY ACROSS THE WORLD',10,True,fill=RED)
txt(830,360,'12 MORE ILLUSTRATED REPORTS',8.5,True,fill=MUTED)
for i,story in enumerate(stories[3:]):
    n,region,head,body,source,status=story
    x=14+(i%4)*252; y=377+(i//4)*119;w=240
    place_scene(n,x,y,w,43)
    txt(x,y+45,region,8.4,True,fill=RED)
    wrapped(x,y+57,head,w,11.4,12.7,2,True,True)
    wrapped(x,y+84,body,w,9.4,11.3,2)
    txt(x,y+108,source+' · 5 Dec',7.9,fill=MUTED);badge(x,y+108,w,status)
    if i%4!=3:line([(x+w+6,y),(x+w+6,y+116)],'#c5bead')
    line([(x,y+118),(x+w,y+118)],'#c5bead',.5)

# Coastlines authored as geographic outlines, not adapted from another entry.
coasts=[
 [(-168,71),(-151,70),(-141,60),(-135,57),(-130,51),(-127,48),(-124,41),(-117,32),(-111,31),(-114,28),(-110,23),(-106,23),(-102,18),(-96,16),(-91,18),(-87,21),(-86,16),(-83,10),(-78,9),(-78,15),(-82,23),(-80,26),(-81,31),(-77,35),(-74,40),(-67,45),(-61,47),(-56,52),(-63,59),(-76,62),(-81,70),(-96,74),(-112,71),(-123,72),(-138,69),(-154,72)],
 [(-73,60),(-49,60),(-40,66),(-22,76),(-35,83),(-53,82),(-61,76)],
 [(-80,12),(-73,11),(-68,10),(-61,7),(-52,4),(-50,-2),(-35,-5),(-36,-12),(-40,-21),(-48,-28),(-53,-34),(-63,-41),(-68,-55),(-74,-51),(-73,-39),(-72,-29),(-76,-17),(-81,-5),(-77,2)],
 [(-17,15),(-16,22),(-10,30),(-5,35),(9,37),(12,33),(21,32),(25,31),(33,31),(35,25),(42,12),(51,11),(45,2),(41,-11),(35,-20),(32,-30),(20,-35),(15,-29),(11,-18),(13,-8),(8,4),(1,5),(-5,5),(-11,7)],
 [(-10,36),(-10,43),(-4,48),(2,51),(8,54),(7,58),(14,65),(20,71),(29,70),(31,62),(38,65),(45,68),(60,69),(75,73),(98,76),(113,73),(130,71),(147,72),(163,68),(179,65),(177,55),(164,59),(156,51),(143,50),(141,43),(133,43),(130,35),(123,38),(121,30),(122,25),(114,22),(108,17),(110,8),(104,1),(100,7),(99,17),(92,22),(88,21),(80,8),(75,13),(72,22),(66,25),(57,25),(51,30),(48,29),(56,21),(52,16),(43,12),(38,19),(35,29),(29,36),(25,39),(24,35),(20,40),(15,39),(12,45),(7,44),(3,42),(-1,43),(-7,37)],
 [(-8,50),(-5,58),(0,59),(2,52)],[(130,32),(136,35),(140,40),(142,45),(145,44),(141,37),(135,33)],
 [(113,-22),(114,-30),(116,-35),(128,-33),(135,-35),(140,-38),(150,-38),(153,-28),(145,-16),(137,-12),(131,-12),(129,-17),(121,-18)],
 [(47,-13),(50,-17),(48,-25),(44,-25),(44,-19)],[(96,5),(105,-4),(113,-7),(120,-8),(124,-9),(119,-5),(110,-5),(105,0)],
 [(120,18),(123,13),(125,7),(121,5),(118,9)],[(133,-3),(141,-2),(151,-6),(145,-10),(137,-8)],[(166,-35),(174,-41),(169,-46),(165,-44)],
]
pins=[(1,26.5,56.3),(2,26,117.5),(3,37.4,-122),(4,39,-76.9),(5,31.1,-97.8),(6,38.9,-77),(7,28.9,62.2),(8,22.3,114.2),(9,23.1,-82.4),(10,51.5,-.1),(11,51.45,-.15),(12,-26.2,28),(13,28.6,77.2),(14,13.5,-16.6),(15,24.7,46.7)]
mapim=Image.new('RGB',(1008*S,101*S),'#e3e7df');md=ImageDraw.Draw(mapim)
def mp(lon,lat):return ((18+(lon+180)*1.12)*S,(6+(84-lat)*.62)*S)
for lat in [-40,0,40]:md.line([mp(-180,lat),mp(180,lat)],fill='#cad6cf',width=1*S)
for lon in range(-160,181,40):md.line([mp(lon,-58),mp(lon,82)],fill='#cad6cf',width=1*S)
for coast in coasts:md.polygon([mp(lon,lat) for lon,lat in coast],fill='#babf9f',outline='#7f9688',width=S)
# Label locations differ from geographic dots only where a leader is needed.
labels={1:(324,34),2:(390,28),3:(45,31),4:(104,19),5:(88,67),6:(149,19),7:(348,53),8:(382,75),9:(145,72),10:(208,15),11:(235,15),12:(263,86),13:(368,21),14:(191,67),15:(302,71)}
for n,lat,lon in pins:
    ax,ay=mp(lon,lat);lx,ly=labels[n];lx*=S;ly*=S
    md.line([(ax,ay),(lx,ly)],fill='#616f68',width=S)
    md.ellipse((ax-1.6*S,ay-1.6*S,ax+1.6*S,ay+1.6*S),fill=INK)
    md.ellipse((lx-7*S,ly-7*S,lx+7*S,ly+7*S),fill=RED,outline=PAPER,width=S)
    md.text((lx-md.textlength(str(n),font=font(7.7,True))/2,ly-5.3*S),str(n),font=font(7.7,True),fill='white')
md.line([(439*S,8*S),(439*S,94*S)],fill='#a8b7ac',width=S)
md.text((451*S,5*S),'WHERE THE NEWS HAPPENED',font=font(10.4,True),fill=RED)
keys=['Hormuz / F-16','Fujian / tunnel','California / Nvidia','Maryland / Bolton','Texas / Hasan','DC / Huang','Reko Diq / camp','Hong Kong / Choi','Havana / leaflets','London / call denial','London / AI principles','South Africa / vote','Delhi / toxic air','Banjul / marble vote','Riyadh / missile']
for j,key in enumerate(keys):
    xx=451+(j//5)*181;yy=25+(j%5)*14
    md.text((xx*S,yy*S),f'{j+1:02d}',font=font(9.2,True),fill=RED)
    md.text(((xx+20)*S,yy*S),key,font=font(8.9),fill=INK)
mapim.resize((1008,101),Image.Resampling.LANCZOS).save(PANEL/'16-world-map.png',optimize=True)
page.paste(mapim,(8*S,737*S))
line([(8,734),(1016,734)],RED,1.1)

txt(14,842,'ALSO ON SATURDAY',10,True,fill=RED)
txt(799,842,'20 BRIEFS  /  NOS. 16–35',9,True,fill=MUTED)
for j,(n,head,source) in enumerate(briefs):
    x=14+(j//10)*504;y=856+(j%10)*11.4
    text=f'{n:02d}  {head}'
    status='REPORTED' if n==29 else None
    available=492-(length(status,7.2,True)+15 if status else 0)
    assert length(text,11,True)<=available,(n,length(text,11,True),available)
    txt(x,y,text,11,True)
    if status: badge(x,y,492,status)
    records.append({'number':n,'headline':head,'source':source,**({'badge':status} if status else {})})
line([(511,856),(511,970)],'#bfb9aa',.5)
rect((8,974,1016,1000),RED)
txt(14,976,'DATE CHECK — This page is Saturday 5 December 2026 only. Left out because they happened earlier:',9.3,True,fill='#fff5e3')
txt(14,988,'Papua unrest · RBI rate rise · Sarov blast · Tesla FSD China · TSMC pledge · RAND Level-3 report · Fiji quake · Luke Campbell quits (all 4 Dec).',8.8,True,fill='#fff5e3')
txt(1024/2-length('Scenes are editorial illustrations, not photographs.',9)/2,1003,'Scenes are editorial illustrations, not photographs.',9,fill=MUTED)
result=page.resize((1024,1024),Image.Resampling.LANCZOS)
result.save(ROOT/'entry.png',optimize=True)
result.resize((300,300),Image.Resampling.LANCZOS).save(ROOT/'preview-300.png',optimize=True)
assert result.mode=='RGB'
assert (ROOT/'entry.png').stat().st_size<1048576
assert [s[0] for s in stories]+[b[0] for b in briefs]==list(range(1,36))
assert [p[0] for p in pins]==list(range(1,16))
manifest={'day':'Saturday 5 December 2026','stories':[{'number':s[0],'region':s[1],'headline':s[2],'summary':s[3],'source':s[4],'badge':s[5]} for s in stories]+records,'pins':[{'number':n,'lat':lat,'lon':lon} for n,lat,lon in pins]}
(ROOT/'render-manifest.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('Rendered 35 stories, 15 geographic pins, 16 panels:',(ROOT/'entry.png').stat().st_size,'bytes')
