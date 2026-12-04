from PIL import Image, ImageDraw, ImageFont
import os, textwrap
W=H=1024
CREAM=(243,234,211); INK=(18,20,24); DARK=(16,20,26); CARD=(27,33,42); CARD2=(33,41,52)
YEL=(250,197,49); RED=(224,72,58); TEAL=(64,190,178); BLUE=(92,150,230); MUT=(178,188,200); WHITE=(246,248,250)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def F(s,b=True): return ImageFont.truetype(FB if b else FR,s)
img=Image.new("RGB",(W,H),DARK); d=ImageDraw.Draw(img)
def rr(box,r,fill,outline=None,width=1): d.rounded_rectangle(box,radius=r,fill=fill,outline=outline,width=width)
def wrap(text,font,width,maxlines=3):
    words=text.split(); lines=[]; cur=""
    for w in words:
        t=(cur+" "+w).strip()
        if d.textlength(t,font=font)<=width: cur=t
        else:
            if cur: lines.append(cur)
            cur=w
    if cur: lines.append(cur)
    return lines[:maxlines]
def put(x,y,text,font,fill=WHITE,width=300,lh=None,maxlines=3):
    lh=lh or int(font.size*1.18)
    for i,ln in enumerate(wrap(text,font,width,maxlines)): d.text((x,y+i*lh),ln,font=font,fill=fill)
    return y+len(wrap(text,font,width,maxlines))*lh
def badge(x,y,n):
    d.ellipse([x,y,x+26,y+26],fill=YEL); s=str(n); f=F(13)
    d.text((x+13-d.textlength(s,font=f)/2,y+5),s,font=f,fill=INK)
# masthead: cream signal bar
d.rectangle([0,0,W,104],fill=CREAM)
for i,h in enumerate([18,30,44,62]): d.rectangle([18+i*16,78-h,28+i*16,78],fill=INK if i<3 else RED)
d.text((92,10),"THURSDAY 3 DECEMBER 2026",font=F(43),fill=INK)
d.text((94,62),"THE WORLD IN ONE DAY  ·  45 STORIES  ·  13 SCENES  ·  6 CONTINENTS",font=F(17),fill=(70,66,58))
rr([812,16,1008,88],8,INK); d.text((830,24),"SIGNAL",font=F(24),fill=YEL); d.text((830,54),"DARK EDITION",font=F(15),fill=WHITE)
d.rectangle([0,104,W,110],fill=YEL)
# ---------- scenes ----------
def scene(box,kind):
    x0,y0,x1,y1=box; w=x1-x0; h=y1-y0
    sky={"mall":(52,64,86),"tanker":(24,74,96),"gaza":(86,96,104)}.get(kind,(38,52,70))
    d.rectangle(box,fill=sky)
    if kind=="mall":
        d.rectangle([x0+18,y0+22,x1-18,y1-8],fill=(96,104,118)); d.rectangle([x0+30,y0+32,x1-30,y0+48],fill=YEL)
        for i in range(5): d.rectangle([x0+28+i*38,y0+54,x0+52+i*38,y1-16],fill=(30,36,48))
        d.ellipse([x0+w*.58,y0+2,x0+w*.80,y0+30],fill=(70,76,88))
        d.polygon([(x0+w*.66,y0+18),(x0+w*.74,y0+44),(x0+w*.58,y0+44)],fill=(240,140,50))
    elif kind=="tanker":
        d.rectangle([x0,y1-24,x1,y1],fill=(18,96,120))
        for i in range(6): d.arc([x0+i*38,y1-30,x0+44+i*38,y1-8],0,180,fill=TEAL,width=3)
        d.polygon([(x0+24,y1-34),(x1-24,y1-34),(x1-48,y1-16),(x0+48,y1-16)],fill=(210,80,52))
        d.rectangle([x1-70,y0+26,x1-44,y1-34],fill=CREAM); d.rectangle([x0+42,y0+38,x0+120,y1-34],fill=(70,80,94))
        d.ellipse([x0+w*.44,y0+16,x0+w*.58,y0+40],fill=(245,150,45)); d.polygon([(x0+w*.51,y0+6),(x0+w*.58,y0+32),(x0+w*.44,y0+32)],fill=RED)
    elif kind=="gaza":
        d.rectangle([x0,y1-30,x1,y1],fill=(96,118,128))
        for r in range(3):
            for i in range(5):
                tx=x0+14+i*44+(r%2)*16; ty=y0+16+r*22
                d.polygon([(tx,ty+18),(tx+18,ty),(tx+36,ty+18)],fill=CREAM if (i+r)%2 else (190,205,215))
        for i in range(7): d.line([x0+16+i*32,y0+4,x0+8+i*32,y0+24],fill=BLUE,width=3)
    elif kind=="mountain":
        d.polygon([(x0+4,y1-6),(x0+w*.42,y0+8),(x0+w*.72,y1-6)],fill=(150,170,190)); d.polygon([(x0+w*.34,y1-6),(x0+w*.68,y0+14),(x1-4,y1-6)],fill=(110,135,160))
        d.polygon([(x0+w*.42,y0+8),(x0+w*.34,y0+24),(x0+w*.50,y0+24)],fill=WHITE); d.rectangle([x0,y1-14,x1,y1],fill=TEAL)
    elif kind=="chip":
        rr([x0+w*.28,y0+h*.22,x0+w*.72,y0+h*.82],5,YEL)
        for i in range(4):
            px=x0+w*(.34+i*.11); d.line([px,y0+4,px,y0+h*.22],fill=MUT,width=3); d.line([px,y0+h*.82,px,y1-4],fill=MUT,width=3)
        d.text((x0+w*.38,y0+h*.36),"AI",font=F(16),fill=INK)
    elif kind=="chart":
        pts=[(x0+6,y0+12),(x0+w*.3,y0+18),(x0+w*.5,y0+10),(x0+w*.72,y1-18),(x1-6,y1-8)]
        d.line(pts,fill=RED,width=5); d.ellipse([x0+w*.34,y0+16,x0+w*.34+24,y0+40],fill=YEL); d.text((x0+w*.34+6,y0+19),"B",font=F(15),fill=INK)
    elif kind=="wave":
        d.ellipse([x1-34,y0+6,x1-8,y0+32],fill=YEL)
        for r in range(3):
            for i in range(4): d.arc([x0+i*26,y0+18+r*10,x0+34+i*26,y0+36+r*10],0,180,fill=TEAL if r<2 else BLUE,width=4)
    elif kind=="thermo":
        d.rounded_rectangle([x0+w*.44,y0+6,x0+w*.58,y1-16],radius=8,fill=CREAM); d.ellipse([x0+w*.36,y1-34,x0+w*.66,y1-4],fill=RED)
        d.rectangle([x0+w*.48,y0+22,x0+w*.54,y1-18],fill=RED); d.text((x0+2,y0+14),"+2C",font=F(13),fill=YEL)
    elif kind=="columns":
        d.polygon([(x0+6,y0+20),(x0+w/2,y0+4),(x1-6,y0+20)],fill=CREAM)
        for i in range(5): d.rectangle([x0+12+i*(w-24)/5,y0+24,x0+20+i*(w-24)/5,y1-12],fill=MUT)
        d.rectangle([x0+4,y1-10,x1-4,y1-4],fill=YEL)
    elif kind=="shield":
        d.polygon([(x0+w/2,y0+4),(x1-12,y0+14),(x1-16,y1-14),(x0+w/2,y1-4),(x0+16,y1-14),(x0+12,y0+14)],fill=TEAL)
        d.line([x0+w*.34,y0+h*.52,x0+w*.47,y0+h*.68,x0+w*.68,y0+h*.32],fill=INK,width=6)
    elif kind=="seats":
        for r in range(3):
            for i in range(6): d.ellipse([x0+8+i*(w-16)/6,y0+6+r*12,x0+18+i*(w-16)/6,y0+16+r*12],fill=YEL if (i+r)%3==0 else MUT)
    elif kind=="train":
        d.rectangle([x0+8,y0+16,x1-8,y1-16],fill=RED); d.rectangle([x0+16,y0+24,x1-16,y0+40],fill=CREAM)
        d.ellipse([x0+18,y1-18,x0+32,y1-4],fill=INK); d.ellipse([x1-32,y1-18,x1-18,y1-4],fill=INK); d.line([x0,y1-2,x1,y1-2],fill=MUT,width=3)
    elif kind=="bank":
        d.polygon([(x0+6,y0+22),(x0+w/2,y0+6),(x1-6,y0+22)],fill=YEL)
        for i in range(4): d.rectangle([x0+14+i*(w-28)/4,y0+26,x0+22+i*(w-28)/4,y1-12],fill=CREAM)
        d.line([x0+10,y1-8,x1-14,y0+30],fill=RED,width=4)
    else:
        d.ellipse([x0+w*.3,y0+h*.2,x0+w*.7,y0+h*.8],fill=YEL)
# ---------- data: Thu 3 Dec 2026, happened or first reported ----------
HEROES=[
(1,"EUROPE · WAR","Kyiv mall hit again","Obolon centre strike kills 5, wounds 29+; third straight day.","CONFIRMED · Reuters","mall"),
(2,"MIDEAST · ENERGY","Hormuz ship burns","Iran says a sea mine hit the ship leaving the strait; unverified.","CLAIM · IRGC via Reuters","tanker"),
(3,"MIDEAST · AID","Gaza tents flooded","Winter storm floods 20,000+ tents; a boy aged 5 drowns.","CONFIRMED · Al Jazeera / UN","gaza")]
CARDS=[
(4,"ASIA · DISASTER","Nepal: 3,915 dead","Declared dead: August flood missing incl. 623 foreigners.","AP/Reuters","mountain"),
(5,"AMERICAS · TECH","Huang faces Senate","Nvidia CEO: AI computers smuggled to China.","Reuters/AP","chip"),
(6,"MARKETS · CRYPTO","Bitcoin plunges 12%","Near $52,800 on quantum-encryption alarm.","Reuters","chart"),
(7,"CLIMATE · WMO","Record El Niño","Strongest since 1950; 49m at food risk.","WMO","wave"),
(8,"CLIMATE · DATA","November +2.05°C","First month over 2°C vs pre-industrial.","Copernicus","thermo"),
(9,"MIDEAST · POLITICS","Bennett bloc breaks","6 MKs leave to negotiate with Eisenkot.","Reuters","columns"),
(10,"CARIBBEAN · SECURITY","Haiti hub seized","Salvadoran troops take Carrefour sites, Bukele says.","CLAIM","shield"),
(11,"ASIA · POLITICS","India redraws map","177-65: seats +50%, 33% women, by 2029.","PTI","seats"),
(12,"ASIA · DIPLOMACY","Kim leaves China","State visit ends; ties to 'new stage', KCNA says.","KCNA","train"),
(13,"AMERICAS · ECONOMY","Trump presses Fed","Urges lower rates; says Chair Warsh called.","Reuters","bank"),
(14,"AMERICAS · TRADE","$31bn tariff-refund suit","Importers sue after court ruled global tariff illegal.","Reuters",""),
(15,"EUROPE · DIPLOMACY","Russia summons envoys","UK + French envoys over alleged call both call fake.","Reuters",""),
(16,"EUROPE · WAR","Belgorod attack kills 2","Ukrainian strike wounds 3 in border region, TASS says.","CLAIM/TASS",""),
(17,"AFRICA · SECURITY","Nigeria convoy ambush","Suspected Boko Haram IED + shooting kills 9 in Borno.","Police/Reuters",""),
(18,"MIDEAST · SECURITY","Syrian officers die in Saudi","Several killed in accident at naval-base exercise.","Syria/Reuters",""),
(19,"MIDEAST · SECURITY","Riyadh debris wounds 4","Intercepted Houthi missile fragments hit tower.","AP/Reuters",""),
(20,"EUROPE · MIGRATION","Crete migrant surge","3,400+ on Crete/Gavdos; UNHCR seeks EU funding.","UNHCR",""),
(21,"AFRICA · MIGRATION","Senegal toll disputed","176 reached Mauritania; 224 missing, IOM verifying.","IOM/AFP","")]
ALSO=[
"22 Lebanon: Hezbollah referral sparks Beirut protests — Reuters",
"23 Britain bans smart glasses in Parliament — Reuters",
"24 Mexico detains 13 officials incl. 4 mayors — Reuters",
"25 Mexico: 80+ recruited for Ukraine war — Reuters",
"26 Libya east bans Bangladeshi entry — Reuters",
"27 S. Africa: Ramaphosa, coalition is DA's call — Reuters",
"28 Brazil signs $540m airline aid — Reuters",
"29 Brazil industry -0.2%; Q3 GDP -0.4% — Reuters",
"30 Canada services PMI 47.7, 3-month low — Reuters",
"31 China moves US scholar Min Zin to detention — US",
"32 Germany: Steinmeier, Europe united on Ukraine",
"33 Türkiye-US CAATSA + F-35 talks continue",
"34 Bangladesh: Hasina postpones return — Anadolu",
"35 Council of Europe urges France police restraint",
"36 Norway: Nobel chair Frydnes not reappointed — AP",
"37 Denmark-France nuclear declaration; none based — AFP",
"38 Sudan: UN condemns Nyala aid-site drone hit",
"39 Trump clears US military aid door for Syria",
"40 Japan scrambled jets at Chinese bomber — MoD",
"41 China shows Norinco humanoid prototype — reports",
"42 Netherlands aims to reverse ICC sanctions — FM",
"43 Cricket: Sooryavanshi, 15, signs PUMA — PTI",
"44 Film: Ramayana crosses $200m worldwide",
"45 Football: Man Utd 105-year low vs Newcastle"]
# heroes
for i,(n,tag,head,deck,src,kind) in enumerate(HEROES):
    x=304+i*238; rr([x,116,x+232,300],10,CARD,outline=(58,68,84))
    scene((x+6,122,x+226,198),kind); badge(x+10,204,n)
    d.text((x+42,208),tag,font=F(11),fill=YEL)
    put(x+10,232,head,F(18),WHITE,212,21,1)
    put(x+10,256,deck,F(11,False),MUT,212,14,2)
    d.text((x+10,284),src,font=F(10),fill=TEAL)
# cards 4-21
for i,(n,tag,head,deck,src,kind) in enumerate(CARDS):
    col,row=i%3,i//3; x=304+col*238; y=308+row*84
    rr([x,y,x+232,y+80],8,CARD if row%2==0 else CARD2,outline=(52,62,78))
    d.rectangle([x,y,x+5,y+80],fill=YEL if i<10 else TEAL)
    badge(x+10,y+6,n); d.text((x+42,y+11),tag,font=F(10),fill=YEL)
    tw=164 if kind else 212
    hl=wrap(head,F(14),tw,2)
    for j,ln in enumerate(hl): d.text((x+10,y+34+j*15),ln,font=F(14),fill=WHITE)
    put(x+10,y+34+len(hl)*15,deck,F(10,False),MUT,tw,12,2)
    if kind:
        scene((x+182,y+6,x+226,y+46),kind)
        put(x+182,y+50,src,F(8),TEAL,44,10,2)
    else:
        d.text((x+232-10-d.textlength(src,font=F(9)),y+66),src,font=F(9),fill=TEAL)
# ---------- left rail: map first ----------
rr([12,116,292,356],10,(20,34,48),outline=YEL,width=2)
d.text((24,124),"WORLD MAP · 13 PINS",font=F(15),fill=YEL)
MX,MY,MW,MH=20,148,264,156
d.rectangle([MX,MY,MX+MW,MY+MH],fill=(24,58,84))
def poly(pts,fill=(86,128,96)):
    d.polygon([(MX+px*MW,MY+py*MH) for px,py in pts],fill=fill)
poly([(0.02,0.30),(0.08,0.14),(0.22,0.08),(0.31,0.20),(0.27,0.38),(0.18,0.44),(0.12,0.36),(0.03,0.38)])  # N America
poly([(0.19,0.50),(0.27,0.52),(0.29,0.68),(0.24,0.94),(0.19,0.76),(0.17,0.60)])  # S America
poly([(0.42,0.22),(0.50,0.13),(0.56,0.20),(0.53,0.32),(0.45,0.34),(0.41,0.28)])  # Europe
poly([(0.43,0.42),(0.54,0.40),(0.58,0.54),(0.53,0.82),(0.46,0.68),(0.42,0.54)])  # Africa
poly([(0.57,0.20),(0.74,0.08),(0.94,0.16),(0.92,0.36),(0.78,0.42),(0.70,0.58),(0.64,0.42),(0.57,0.32)])  # Asia
poly([(0.81,0.68),(0.93,0.66),(0.95,0.80),(0.84,0.84)])  # Australia
PINS=[(1,0.56,0.22),(2,0.66,0.38),(3,0.545,0.44),(4,0.72,0.40),(5,0.19,0.32),(9,0.58,0.33),(10,0.24,0.47),(11,0.69,0.52),(12,0.80,0.28),(17,0.49,0.56),(19,0.605,0.52),(20,0.50,0.32),(21,0.415,0.53)]
for n,px,py in PINS:
    cx,cy=MX+px*MW,MY+py*MH; d.ellipse([cx-9,cy-9,cx+9,cy+9],fill=YEL,outline=INK)
    s=str(n); f=F(9); d.text((cx-d.textlength(s,font=f)/2,cy-5),s,font=f,fill=INK)
put(24,308,"1 Kyiv · 2 Hormuz · 3 Gaza · 4 Nepal · 5 USA · 9 Israel · 10 Haiti · 11 India · 12 China · 17 Nigeria · 19 Riyadh · 20 Crete · 21 Senegal",F(10,False),MUT,256,12,4)
# date check
rr([12,364,292,512],10,CREAM)
d.text((24,372),"DATE CHECK",font=F(19),fill=INK); d.rectangle([24,398,120,403],fill=RED)
put(24,410,"INCLUDED: events of Thursday 3 Dec 2026, or first reported that day in any time zone.",F(12),INK,256,16,3)
put(24,462,"EXCLUDED as 2 Dec: Kyiv opera strike · Papua fires · CAF awards · US gun-case arguments · Epstein Senate vote.",F(11,False),(70,66,58),256,14,3)
# signal index
rr([12,520,292,808],10,CARD,outline=(58,68,84))
d.text((24,530),"SIGNAL INDEX",font=F(17),fill=YEL)
KPI=[("5","killed in Kyiv mall strike (1)"),("20,000+","Gaza tents flooded (3)"),("3,915","Nepal missing declared dead (4)"),("-12%","Bitcoin in one day (6)"),("+2.05°C","November vs pre-industrial (8)"),("177-65","India Rajya Sabha vote (11)")]
y=560
for v,lab in KPI:
    d.text((24,y),v,font=F(22),fill=WHITE); put(24,y+26,lab,F(11,False),MUT,250,13,1); y+=42
    d.line([24,y-3,280,y-3],fill=(58,68,84))
# also list 22-45
rr([12,820,1012,984],10,(24,30,40),outline=YEL,width=2)
d.text((24,828),"ALSO ON 3 DECEMBER · STORIES 22-45",font=F(16),fill=YEL)
for i,s in enumerate(ALSO):
    col,row=i%3,i//3; x=24+col*332; y=854+row*16
    put(x,y,s,F(10,False),WHITE,322,13,1)
d.text((12,994),"Sources named per story · CLAIM = one side's account, unverified · CONFIRMED = named outlets/officials · All 45 dated Thu 3 Dec 2026",font=F(11,False),fill=MUT)
os.makedirs(os.path.dirname(os.path.abspath(__file__)),exist_ok=True)
img.save(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png"),optimize=True)
print("entry.png",img.size,os.path.getsize(os.path.join(os.path.dirname(os.path.abspath(__file__)),"entry.png")))
