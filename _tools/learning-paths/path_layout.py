import sys; sys.path.insert(0,"/tmp/lp")
from common import *
TITLE="Layout: From Transistors to Polygons"
N=8
P=[]
NW="#dcfce7"; NWS="#16a34a"; DIFF="#86efac"; PDIFF="#fcd34d"; POLY="#ef4444"; CON="#111827"; M1="#3b82f6"; M2="#a855f7"

# ---- cover art: stylised inverter layout ----
art='<svg viewBox="0 0 500 560" xmlns="http://www.w3.org/2000/svg">'
art+='<rect x="90" y="30" width="320" height="500" rx="12" fill="rgba(255,255,255,.08)" stroke="rgba(255,255,255,.5)" stroke-width="2" stroke-dasharray="8 6"/>'
art+='<rect x="90" y="30" width="320" height="230" fill="rgba(134,239,172,.18)"/>'
art+='<rect x="90" y="30" width="320" height="40" fill="#60a5fa" opacity=".85"/><rect x="90" y="490" width="320" height="40" fill="#60a5fa" opacity=".85"/>'
art+='<rect x="140" y="110" width="220" height="110" rx="4" fill="#fcd34d" opacity=".9"/><rect x="140" y="320" width="220" height="110" rx="4" fill="#86efac" opacity=".95"/>'
art+='<rect x="238" y="80" width="24" height="380" fill="#ef4444" opacity=".9"/>'
art+='<rect x="160" y="70" width="44" height="150" fill="#60a5fa" opacity=".75"/><rect x="160" y="320" width="44" height="170" fill="#60a5fa" opacity=".75"/>'
art+='<rect x="296" y="120" width="44" height="300" fill="#60a5fa" opacity=".75"/>'
for (x,y) in [(170,140),(170,180),(306,140),(306,180),(170,350),(170,390),(306,350),(306,390),(238,262)]:
    art+=f'<rect x="{x}" y="{y}" width="24" height="24" fill="#0b3f3b"/>'
art+=t(250,550,"",1)+'</svg>'
P.append(cover("Learning path &middot; VLSI","Layout:<br>From Transistors<br>to Polygons",
 "How a circuit becomes the coloured shapes a fab prints: layers, a CMOS inverter drawn step by step, standard cells, design rules, analog matching and layout checks.",
 "8 pages &middot; Beginner friendly &middot; learnsilicon.com",art))

# ---- page 2: inverter schematic -> layout ----
g=""
# schematic
sx=60
g+=t(sx,20,"Schematic",15,INK,700)
g+=f'<line x1="{sx+20}" y1="50" x2="{sx+220}" y2="50" stroke="{INK}" stroke-width="3"/>'+t(sx+120,42,"VDD",13,INK,700,"middle")
g+=f'<line x1="{sx+20}" y1="430" x2="{sx+220}" y2="430" stroke="{INK}" stroke-width="3"/>'+t(sx+120,455,"VSS",13,INK,700,"middle")
def mos(x,y,p):
    s=f'<line x1="{x}" y1="{y-40}" x2="{x}" y2="{y+40}" stroke="{INK}" stroke-width="3"/>'
    s+=f'<line x1="{x-14}" y1="{y-30}" x2="{x-14}" y2="{y+30}" stroke="{INK}" stroke-width="3"/>'
    s+=f'<path d="M{x} {y-30} L{x+40} {y-30} M{x} {y+30} L{x+40} {y+30}" stroke="{INK}" stroke-width="3" fill="none"/>'
    if p: s+=f'<circle cx="{x-22}" cy="{y}" r="7" fill="#fff" stroke="{INK}" stroke-width="2.5"/>'+f'<line x1="{x-60}" y1="{y}" x2="{x-29}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    else: s+=f'<line x1="{x-60}" y1="{y}" x2="{x-14}" y2="{y}" stroke="{INK}" stroke-width="3"/>'
    return s
mx=sx+120
g+=mos(mx,150,True)+mos(mx,330,False)
g+=f'<path d="M{mx+40} 120 L{mx+40} 50 M{mx+40} 360 L{mx+40} 430 M{mx+40} 180 L{mx+40} 300" stroke="{INK}" stroke-width="3" fill="none"/>'
g+=f'<path d="M{mx-60} 150 L{mx-60} 330 M{mx-100} 240 L{mx-60} 240" stroke="{INK}" stroke-width="3" fill="none"/>'+t(mx-110,246,"A",16,INK,800,"end")
g+=f'<path d="M{mx+40} 240 L{mx+90} 240" stroke="{INK}" stroke-width="3"/>'+t(mx+98,246,"Y",16,INK,800)
g+=t(mx+50,150,"PMOS",12,PDIFF.replace("fcd34d","b45309"),700)+t(mx+50,336,"NMOS",12,"#15803d",700)
g+=arr(330,240,400,240,"t",3)
# layout
LX,LY,LW,LH=430,30,330,440
g+=t(LX,20,"Layout (top view)",15,INK,700)
g+=box(LX,LY,LW,LH,"#fff","#9aa2ab",4,1.5,'stroke-dasharray="6 4"')
g+=box(LX,LY,LW,200,NW,NWS,0,1.5,'stroke-dasharray="5 4"')+t(LX+LW-8,LY+195,"n-well",11,NWS,700,"end")
g+=box(LX,LY,LW,34,M1,"none",0,extra='opacity=".85"')+t(LX+LW/2,LY+22,"VDD rail (metal 1)",12,"#fff",700,"middle")
g+=box(LX,LY+LH-34,LW,34,M1,"none",0,extra='opacity=".85"')+t(LX+LW/2,LY+LH-12,"VSS rail (metal 1)",12,"#fff",700,"middle")
g+=box(LX+60,LY+80,210,90,PDIFF,"none",3)+box(LX+60,LY+270,210,90,DIFF,"none",3)
g+=box(LX+153,LY+56,24,328,POLY,"none",1,extra='opacity=".9"')
g+=box(LX+78,LY+34,40,136,M1,"none",0,extra='opacity=".7"')+box(LX+78,LY+270,40,136,M1,"none",0,extra='opacity=".7"')
g+=box(LX+212,LY+95,40,250,M1,"none",0,extra='opacity=".7"')
g+=box(LX+110,LY+205,80,30,POLY,"none",2)+box(LX+40,LY+206,96,28,M1,"none",0,extra='opacity=".7"')
for (x,y) in [(88,100),(88,135),(222,100),(222,135),(88,290),(88,325),(222,290),(222,325),(120,210)]:
    g+=box(LX+x,LY+y,20,20,CON,"none",1)
g+=t(LX+44,LY+226,"A",14,"#fff",800)+t(LX+225,LY+225,"Y",14,"#fff",800)
# legend
LG=[(NW,"n-well (where PMOS live)",NWS),(PDIFF,"p+ diffusion: PMOS",None),(DIFF,"n+ diffusion: NMOS",None),(POLY,"polysilicon: the gate",None),(CON,"contact: diffusion or poly to metal",None),(M1,"metal 1: wires",None)]
for i,(c,s,st) in enumerate(LG):
    y=60+i*44
    g+=box(800,y,28,28,c,st or "none",5,1.5)+tl(838,y+19,[s],12.5,INK)
g+=box(790,330,240,140,SOFT,"none",12)+tl(806,358,["A transistor is simply","where poly crosses","diffusion. The poly","width is the channel","length L."],12.5,TEAL,600)
P.append(page(TITLE,2,N,'<span class="step">THE CORE IDEA</span><h2>A CMOS inverter, drawn as layout</h2><p class="sub">Layout is the circuit drawn as overlapping coloured shapes, one colour per manufacturing layer. Match each shape on the right to the schematic on the left.</p><div class="grow">'+svg(1040,480,g)+'</div>'))

# ---- page 3: cross-section ----
g=""
g+=box(0,330,1030,140,"#e7e5e4","none",0)+t(20,450,"p-type substrate",14,"#57534e",700)
g+=f'<path d="M560 330 L560 410 Q560 430 580 430 L1010 430 Q1030 430 1030 410 L1030 330 Z" fill="{NW}" stroke="{NWS}" stroke-width="2"/>'+t(990,420,"n-well",13,NWS,700,"end")
def dev(x,dop,lab):
    c=DIFF if dop=="n" else PDIFF
    s=box(x,330,110,36,c,"none",4)+box(x+250,330,110,36,c,"none",4)
    s+=t(x+55,354,dop+"+",13,INK,700,"middle")+t(x+305,354,dop+"+",13,INK,700,"middle")
    s+=box(x+110,318,140,12,"#fde68a","#b45309",1,1)+box(x+115,270,130,48,POLY,"none",3)+t(x+180,300,"poly gate",12,"#fff",700,"middle")
    s+=box(x+40,200,30,130,"#4b5563","none",1)+box(x+290,200,30,130,"#4b5563","none",1)+box(x+165,200,30,70,"#4b5563","none",1)
    s+=t(x+180,470-12,lab,14,INK,800,"middle")
    return s
g+=dev(60,"n","NMOS")+dev(610,"p","PMOS")
for xx in [60,610]:
    for cx_ in [55,180,305]: g+=box(xx+cx_-45,170,90,30,M1,"none",3,extra='opacity=".85"')

g+=f'<rect x="0" y="80" width="1030" height="90" fill="#f1f5f9"/>'+t(20,130,"insulating oxide: metal 1 wires (blue) sit in it, with more metal layers above",13,MUTED,600)
g+=t(240,260,"",1)
g+=arr(418,300,300,318,"a",1.5)+t(424,304,"thin gate oxide",12,INK,600)
g+=arr(418,240,388,240,"a",1.5)+tl(424,236,["contacts join","silicon to metal"],12,INK,600)
g+=box(0,0,1030,60,AMBS,"none",10)+tl(20,26,["The fab builds the chip bottom-up: wells and diffusion in the silicon, then the gate, then contacts and metal layers.","Each layer you draw becomes one or more photomasks."],13,INK,400,"start",1.5)
P.append(page(TITLE,3,N,'<span class="step">THE SIDE VIEW</span><h2>What those shapes become in silicon</h2><p class="sub">Cut the inverter open and you see the layers stacked vertically. The NMOS sits directly in the p-type substrate; the PMOS needs an n-well around it.</p><div class="grow">'+svg(1030,480,g)+'</div>'))

# ---- page 4: standard cells ----
g=""
X,Y,W,H=20,30,260,330
g+=box(X,Y,W,H,"#fff","#6b7280",3,2,'stroke-dasharray="6 4"')
for k in range(10): g+=f'<line x1="{X}" y1="{Y+k*H/9}" x2="{X+W}" y2="{Y+k*H/9}" stroke="#e5e7eb" stroke-dasharray="3 4"/>'
g+=box(X,Y-8,W,22,M1,"none",0,extra='opacity=".85"')+box(X,Y+H-14,W,22,M1,"none",0,extra='opacity=".85"')
g+=box(X+40,Y+50,180,80,PDIFF,"none",3)+box(X+40,Y+200,180,80,DIFF,"none",3)
g+=box(X+90,Y+30,18,270,POLY,"none",1)+box(X+150,Y+30,18,270,POLY,"none",1)
g+=box(X+70,Y+150,30,30,M1,"none",3,extra='opacity=".85"')+t(X+85,Y+171,"A",12,"#fff",800,"middle")+box(X+140,Y+150,30,30,M1,"none",3,extra='opacity=".85"')+t(X+155,Y+171,"B",12,"#fff",800,"middle")
g+=box(X+190,Y+120,30,90,M1,"none",3,extra='opacity=".85"')+t(X+205,Y+171,"Y",12,"#fff",800,"middle")
g+=f'<path d="M{X+W+18} {Y} L{X+W+18} {Y+H}" stroke="{INK}" stroke-width="1.5" marker-start="url(#ara)" marker-end="url(#ara)"/>'+t(X+W+28,Y+H/2-8,"cell height",12,INK,700)+t(X+W+28,Y+H/2+10,"= 9 tracks",12,MUTED)
g+=t(X+W/2,Y+H+42,"A 2-input NAND standard cell",13,INK,700,"middle")
L=[("Fixed height","Every cell in a library has the same height, measured in routing tracks (7.5, 9, 12 are common)."),("Rails at the edges","VDD on top, VSS at the bottom, so cells connect to power just by sitting side by side."),("Pins on metal 1","Inputs and outputs are small M1 shapes the router can reach."),("Varying width","A NAND2 is narrow; a big flip-flop is wide. Width is a multiple of the placement grid.")]
for i,(a,b) in enumerate(L):
    y=34+i*78
    g+=box(370,y,300,70,"#f8f9fa","none",10)+t(386,y+24,a,13.5,TEAL,700)+tl(386,y+42,wrap(b,50),11,INK,400,"start",1.3)
# rows
RX=700
g+=t(RX,22,"Rows of cells, every other row flipped",13,INK,700)
cols=[TEAL2,IND,AMB,SKY,TEAL,ROSE]
import random; random.seed(3)
for r in range(4):
    y=40+r*80
    rail_top = M1 if r%2==0 else "#f43f5e"
    g+=box(RX,y,320,80,"#fff","#e5e7eb",0,1)
    x=RX+4
    while x<RX+300:
        w=random.choice([28,36,44,60])
        if x+w>RX+316: break
        g+=box(x,y+10,w,60,random.choice(cols),"none",2,extra='opacity=".75"'); x+=w+2
    g+=box(RX,y-4,320,8,"#3b82f6" if r%2==0 else "#f43f5e","none",0)
g+=box(RX,y+76,320,8,"#3b82f6","none",0)
g+=box(RX,380,14,10,"#3b82f6","none",2)+t(RX+20,390,"VDD",11,INK,600)+box(RX+70,380,14,10,"#f43f5e","none",2)+t(RX+90,390,"VSS",11,INK,600)
g+=tl(RX,415,["Flipping alternate rows lets two rows","share one power rail, saving area."],12,MUTED)
P.append(page(TITLE,4,N,'<span class="step">STANDARD CELLS</span><h2>Digital layout is built from standard cells</h2><p class="sub">Nobody draws millions of gates by hand. Layout engineers design a library of small cells once, and the place-and-route tool tiles them into rows.</p><div class="grow">'+svg(1030,450,g)+'</div>'))

# ---- page 5: design rules ----
g=""
panels=[("Minimum width","A shape thinner than this may break or not print."),("Minimum spacing","Shapes closer than this may short together."),("Enclosure","Metal must surround a contact by a margin."),("Extension","Poly must extend past diffusion (endcap)."),("Antenna","Long metal on a gate can collect charge in the fab."),("Density","Each layer needs enough metal per area: add fill.")]
pw=320
for i,(a,b) in enumerate(panels):
    x=(i%3)*(pw+30); y=(i//3)*240
    g+=box(x,y,pw,220,"#f8f9fa","none",14)+t(x+18,y+30,a,15,TEAL,800)+t(x+18,y+205,b,11.5,MUTED)
    cx=x+pw/2; cy=y+110
    if i==0:
        g+=box(cx-90,cy-20,180,30,M1,"none",2,extra='opacity=".85"')+f'<path d="M{cx+110} {cy-20} L{cx+110} {cy+10}" stroke="{ROSE}" stroke-width="2" marker-start="url(#arr)" marker-end="url(#arr)"/>'+t(cx+118,cy,"W",13,ROSE,800)
    if i==1:
        g+=box(cx-110,cy-40,80,90,M1,"none",2,extra='opacity=".85"')+box(cx+30,cy-40,80,90,M1,"none",2,extra='opacity=".85"')+f'<path d="M{cx-28} {cy+5} L{cx+28} {cy+5}" stroke="{ROSE}" stroke-width="2" marker-start="url(#arr)" marker-end="url(#arr)"/>'+t(cx,cy-6,"S",13,ROSE,800,"middle")
    if i==2:
        g+=box(cx-50,cy-45,100,90,M1,"none",3,extra='opacity=".75"')+box(cx-20,cy-15,40,30,CON,"none",1)+f'<path d="M{cx+20} {cy} L{cx+50} {cy}" stroke="{ROSE}" stroke-width="2" marker-start="url(#arr)" marker-end="url(#arr)"/>'
    if i==3:
        g+=box(cx-90,cy-30,180,60,DIFF,"none",2)+box(cx-12,cy-62,24,124,POLY,"none",1)+f'<path d="M{cx+22} {cy+30} L{cx+22} {cy+62}" stroke="{ROSE}" stroke-width="2" marker-start="url(#arr)" marker-end="url(#arr)"/>'
    if i==4:
        g+=box(cx-120,cy-6,220,14,M1,"none",2,extra='opacity=".85"')+box(cx+92,cy-20,16,60,POLY,"none",1)+t(cx-110,cy-16,"+ + + + + + +",13,ROSE,800)+t(cx+100,cy+60,"gate",11,INK,600,"middle")
    if i==5:
        for a in range(6):
            for b in range(4):
                if (a+b)%3!=0: g+=box(cx-110+a*38,cy-55+b*28,26,18,M1 if (a*b)%4 else "#cbd5e1","none",2,extra='opacity=".75"')
P.append(page(TITLE,5,N,'<span class="step">DESIGN RULES</span><h2>The rules every shape must obey</h2><p class="sub">The foundry publishes hundreds of rules for its process. They all come from what the fab can reliably print. These six types cover most of them.</p><div class="grow">'+svg(1020,470,g)+'</div>'))

# ---- page 6: analog layout ----
g=""
def grid(x,y,pat,cell=46):
    s=""
    for r,row in enumerate(pat):
        for c,ch in enumerate(row):
            col={"A":TEAL,"B":AMB,"D":"#cbd5e1"}[ch]
            s+=box(x+c*(cell+6),y+r*(cell+6),cell,cell,col,"none",6)+t(x+c*(cell+6)+cell/2,y+r*(cell+6)+cell/2+6,ch,16,"#fff" if ch!="D" else MUTED,800,"middle")
    return s
pan=[("Interdigitation",["ABAB"],"Alternate the two devices so a gradient across the chip affects both equally."),
("Common centroid",["ABBA","BAAB"],"Arrange the parts so A and B share the same centre point: linear gradients cancel."),
("Dummy devices",["DABBAD"],"Extra unused devices at the ends make the real ones see identical surroundings."),
]
for i,(a,pat,b) in enumerate(pan):
    x=i*350
    g+=box(x,0,330,230,"#f8f9fa","none",14)+t(x+18,30,a,15,TEAL,800)
    cs=46 if len(pat[0])<6 else 40
    w=len(pat[0])*(cs+6)-6
    g+=grid(x+(330-w)/2,52,pat,cs)
    words=b.split(); lines=[];cur=""
    for wd in words:
        if len(cur+" "+wd)>46: lines.append(cur.strip()); cur=wd
        else: cur+=" "+wd
    lines.append(cur.strip())
    g+=tl(x+18,175,lines,11.5,INK)
# guard ring + symmetry
g+=box(0,250,500,230,"#f8f9fa","none",14)+t(18,280,"Guard rings",15,TEAL,800)
g+=box(150,300,200,140,"none",IND,6,10)+box(185,330,130,80,DIFF,"none",4)+t(250,376,"sensitive device",12,INK,700,"middle")
g+=tl(370,330,["A ring of","substrate or well","contacts soaks up","noise and stops","latch-up."],11.5,INK)
g+=box(520,250,510,230,"#f8f9fa","none",14)+t(538,280,"Symmetry",15,TEAL,800)
g+=f'<line x1="775" y1="295" x2="775" y2="428" stroke="{ROSE}" stroke-width="2" stroke-dasharray="6 5"/>'
g+=box(640,320,110,60,TEAL,"none",6)+box(800,320,110,60,TEAL,"none",6)+t(695,356,"M1",14,"#fff",800,"middle")+t(855,356,"M2",14,"#fff",800,"middle")
g+=box(640,400,270,18,M1,"none",3,extra='opacity=".7"')
g+=tl(540,452,wrap("A differential pair is mirrored about an axis so both sides see the same wires and parasitics.",70),11.5,INK)
P.append(page(TITLE,6,N,'<span class="step">ANALOG LAYOUT</span><h2>Analog layout: matching is everything</h2><p class="sub">In analog circuits two transistors often need to be nearly identical. Tiny differences in the silicon across the chip cause offset, so layout engineers use these techniques.</p><div class="grow">'+svg(1030,490,g)+'</div>'))

# ---- page 7: verification ----
g=""
fl=[("Draw layout",TEAL),("DRC",IND),("LVS",SKY),("Extract (PEX)",AMB),("Post-layout sim",ROSE),("Done: GDS",TEAL)]
for i,(a,c) in enumerate(fl):
    x=i*172
    g+=box(x,30,150,64,c,"none",12)+t(x+75,68,a,14,"#fff",800,"middle")
    if i<5: g+=arr(x+152,62,x+170,62,"g",2)
g+=path("M247 96 C 247 150, 75 150, 75 100","r",2,"6 4")+path("M419 96 C 419 170, 75 170, 75 100","r",2,"6 4")+path("M763 96 C 763 190, 75 190, 75 100","r",2,"6 4")
g+=t(420,200,"fix and repeat",12,ROSE,700,"middle")
errs=[("Short","Two different nets touch, often where wires cross on one layer.",ROSE),("Open","A net is broken: a missing via or a gap in a wire.",AMB),("Device mismatch","Layout transistor size differs from the schematic.",IND),("Floating well","A well with no tap contact: risk of latch-up.",SKY)]
for i,(a,b,c) in enumerate(errs):
    x=i*258; y=240
    g+=box(x,y,238,230,"#fff",c,14,1.8)+t(x+18,y+30,a,15,c,800)
    cx=x+119; cy=y+110
    if i==0: g+=box(cx-80,cy-12,160,20,M1,"none",2,extra='opacity=".8"')+box(cx-10,cy-50,20,100,M1,"none",2,extra='opacity=".8"')+f'<circle cx="{cx}" cy="{cy-2}" r="22" fill="none" stroke="{ROSE}" stroke-width="3"/>'
    if i==1: g+=box(cx-90,cy-10,80,20,M1,"none",2,extra='opacity=".8"')+box(cx+10,cy-10,80,20,M1,"none",2,extra='opacity=".8"')+f'<circle cx="{cx}" cy="{cy}" r="20" fill="none" stroke="{AMB}" stroke-width="3"/>'
    if i==2: g+=box(cx-80,cy-25,60,50,DIFF,"none",3)+box(cx+20,cy-25,90,50,DIFF,"none",3)+t(cx-50,cy+45,"W = 2",12,INK,700,"middle")+t(cx+65,cy+45,"W = 3 ?",12,IND,700,"middle")
    if i==3: g+=box(cx-80,cy-40,160,80,NW,NWS,6,2,'stroke-dasharray="5 4"')+t(cx,cy+5,"no tap",13,SKY,800,"middle")
    words=b.split(); lines=[];cur=""
    for wd in words:
        if len(cur+" "+wd)>30: lines.append(cur.strip()); cur=wd
        else: cur+=" "+wd
    lines.append(cur.strip())
    g+=tl(x+18,y+180,lines,11.5,INK)
P.append(page(TITLE,7,N,'<span class="step">LAYOUT CHECKS</span><h2>Checking the layout before tapeout</h2><p class="sub">Every layout goes through DRC, LVS and extraction, usually many times. These are the four errors beginners meet most often.</p><div class="grow">'+svg(1030,480,g)+'</div>'))

# ---- page 8: glossary + try it ----
gl=[("GDSII / OASIS","File formats that hold every polygon on every layer"),("PDK","Process design kit: layers, rules, device models"),("LEF","Abstract view of a cell: size, pins and blockages"),("Well tap","Contact that ties a well or substrate to power"),("Latch-up","Parasitic short between VDD and VSS; prevented by taps and guard rings"),("Fill","Dummy shapes added to meet density rules"),("Via","Connection between two metal layers"),("Pitch","Width plus spacing of a routing track")]
tb='<table><tr><th>Term</th><th>Meaning</th></tr>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td></tr>' for a,b in gl)+'</table>'
steps=["Install Magic and the open SKY130 PDK (or use a ready container image)","Open Magic with the SKY130 technology file","Draw n-diffusion and p-diffusion, cross them with poly","Add contacts and metal 1 for VDD, VSS, A and Y","Run DRC inside Magic and fix every error","Extract a SPICE netlist and simulate it in ngspice","Compare with your schematic in Netgen (LVS)"]
st='<div class="tc" style="border-top:4px solid #0f766e"><h4 style="color:#0f766e">Try it: your first inverter layout</h4>'+''.join(f'<div style="display:flex;gap:2.5mm;margin:1.8mm 0"><span style="flex:none;width:5.5mm;height:5.5mm;border-radius:50%;background:#0f766e;color:#fff;font-size:8pt;font-weight:800;display:flex;align-items:center;justify-content:center">{k+1}</span>{s}</div>' for k,s in enumerate(steps))+'</div>'
body='<span class="step">CHEAT SHEET</span><h2>Layout words, and your first exercise</h2><p class="sub">You can practise real layout for free with Magic or KLayout on the open SKY130 process.</p><div style="display:grid;grid-template-columns:1fr 1fr;gap:7mm">'+'<div>'+tb+'</div>'+st+'</div>'
cmp=[("Digital (standard-cell) layout","#4f46e5",["Design the cell library once","Tools place and route millions of cells","Focus: area, timing, routability","Roles: library / PD engineer"]),("Analog and custom layout","#e11d48",["Every transistor drawn by hand","Matching, symmetry, guard rings","Focus: parasitics, noise, reliability","Roles: analog layout engineer"])]
body+='<div style="display:grid;grid-template-columns:1fr 1fr;gap:7mm;margin-top:6mm">'+''.join(f'<div class="tc" style="border-top:4px solid {c}"><h4 style="color:{c}">{a}</h4>'+''.join(f'<div style="margin:1.4mm 0">&#8226; {x}</div>' for x in ls)+'</div>' for a,c,ls in cmp)+'</div>'
P.append(page(TITLE,8,N,body))

render(doc(P),"layout-basics","/home/user/learnsilicon/assets/learning-paths")
