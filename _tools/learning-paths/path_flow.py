import sys; sys.path.insert(0,"/tmp/lp")
from common import *
TITLE="RTL to GDSII: How a Chip Is Made"
N=9
P=[]

# ---------- cover art ----------
art = '<svg viewBox="0 0 500 560" xmlns="http://www.w3.org/2000/svg">'+defs()
art += box(10,40,210,150,"rgba(255,255,255,.12)","rgba(255,255,255,.5)",14)
for i,(w,c) in enumerate([(150,"#99f6e4"),(110,"#fff"),(170,"#fff"),(90,"#fde68a"),(140,"#fff"),(120,"#99f6e4")]):
    art += box(30,62+i*20,w,8,c,"none",4,extra='opacity=".85"')
art += t(115,215,"RTL code","15","#fff",600,"middle")
art += path("M222 115 C 320 115, 360 180, 360 228","w",3)
# chip
cx,cy,s=240,250,240
art += box(cx,cy,s,s,"#0b3f3b","#99f6e4",18,3)
for k in range(8):
    p=cx+22+k*28
    art += f'<rect x="{p}" y="{cy-16}" width="10" height="16" fill="#99f6e4"/><rect x="{p}" y="{cy+s}" width="10" height="16" fill="#99f6e4"/>'
    art += f'<rect x="{cx-16}" y="{p-cx+cy}" width="16" height="10" fill="#99f6e4"/><rect x="{cx+s}" y="{p-cx+cy}" width="16" height="10" fill="#99f6e4"/>'
art += box(cx+24,cy+24,80,70,"#4f46e5","none",6)+box(cx+120,cy+24,96,40,"#d97706","none",6)
for r in range(6):
    y=cy+110+r*18
    x=cx+24
    for wv in [30,18,44,24,36,20,26][r%3:r%3+5]:
        art+=box(x,y,wv,12,"#14b8a6","none",2,extra='opacity=".9"'); x+=wv+4
art += t(cx+s/2,cy+s+50,"GDSII layout","15","#fff",600,"middle")
art += '</svg>'
P.append(cover("Learning path &middot; VLSI","RTL to GDSII:<br>How a Chip Is Made",
 "A visual walk through every step that turns Verilog code into a chip layout ready for the fab, drawn as pictures rather than paragraphs.",
 "9 pages &middot; Beginner friendly &middot; learnsilicon.com",art))

# ---------- page 2: big picture ----------
stages=[("1","Specification","What the chip must do","spec.pdf",TEAL,SOFT),
("2","Architecture","Blocks, buses, memory","block diagram",TEAL,SOFT),
("3","RTL design","Describe logic in Verilog","*.v / *.sv",TEAL,SOFT),
("4","Verification","Prove the RTL works","tests, coverage",TEAL,SOFT),
("5","Synthesis","RTL to logic gates","netlist.v",TEAL,SOFT),
("6","DFT insertion","Add test hardware","scan netlist",IND,INDS),
("7","Floorplan","Size, macros, power","floorplan.def",IND,INDS),
("8","Placement","Put every cell in place","placed.def",IND,INDS),
("9","Clock tree","Deliver the clock evenly","CTS.def",IND,INDS),
("10","Routing","Connect with metal wires","routed.def",IND,INDS),
("11","Signoff","Timing, DRC, LVS, power","clean reports",AMB,AMBS),
("12","Tapeout","Send layout to the fab","chip.gds",AMB,AMBS)]
g=""
W,H=170,104; xs=[40,240,440,640,840]
pos=[(xs[i],60) for i in range(5)]+[(xs[4-i],235) for i in range(5)]+[(xs[0],410),(xs[1],410)]
for i,(n,ti,de,out,c,sf) in enumerate(stages):
    x,y=pos[i]
    g+=box(x,y,W,H,sf,c,12,2)
    g+=f'<circle cx="{x+22}" cy="{y+24}" r="14" fill="{c}"/>'+t(x+22,y+29,n,13,"#fff",700,"middle")
    g+=t(x+44,y+30,ti,16,INK,700)
    g+=t(x+14,y+60,de,12.5,MUTED)
    g+=box(x+14,y+72,W-28,22,"#fff",c,6,1)+t(x+W/2,y+88,out,11.5,c,600,"middle",True)
for i in range(4): g+=arr(pos[i][0]+W+2,113,pos[i+1][0]-4,113,"t")
g+=path(f"M{xs[4]+W/2} {60+H+2} L{xs[4]+W/2} 231","t")
for i in range(5,9): g+=arr(pos[i][0]-2,287,pos[i+1][0]+W+4,287,"i")
g+=path(f"M{xs[0]+W/2} {235+H+2} L{xs[0]+W/2} 406","i")
g+=arr(xs[0]+W+2,462,xs[1]-4,462,"m")
# phase labels
g+=box(450,410,550,104,"#f8f9fa",LINE,12,1)
for k,(lab,c,d) in enumerate([("FRONT END",TEAL,"Steps 1 to 5: what the chip does (logic)"),("BACK END",IND,"Steps 6 to 10: where everything goes (physical)"),("SIGNOFF",AMB,"Steps 11 to 12: final checks, then the fab")]):
    yy=440+k*28
    g+=box(470,yy-14,92,20,c,"none",10)+t(516,yy+1,lab,11,"#fff",700,"middle")+t(575,yy+1,d,13,INK)
g+=t(10,30,"FRONT END",12,TEAL,700)+t(10,205,"BACK END",12,IND,700)+t(10,380,"SIGNOFF",12,AMB,700)
P.append(page(TITLE,2,N,'<span class="step">THE BIG PICTURE</span><h2>Twelve steps from idea to silicon</h2><p class="sub">Every digital chip, from a tiny sensor to a phone processor, goes through these stages. The box under each step is the main file it produces.</p><div class="grow">'+svg(1020,530,g)+'</div>'))

# ---------- page 3: RTL + verification ----------
code=["module counter (","  input  wire       clk,","  input  wire       rst,","  output reg  [3:0] count",");","  always @(posedge clk)","    if (rst) count <= 4'd0;","    else     count <= count + 1;","endmodule"]
g=box(0,20,330,250,"#0d1117","none",12)+t(18,48,"counter.v",12,"#8b949e",500,"start",True)
for i,l in enumerate(code):
    import re
    esc=l.replace("<","&lt;")
    esc=re.sub(r"\b(module|endmodule|input|output|wire|reg|always|posedge|if|else)\b",r'<tspan fill="#ff7b72">\1</tspan>',esc)
    esc=re.sub(r"(4'd0|\b1\b|\[3:0\])",r'<tspan fill="#79c0ff">\1</tspan>',esc)
    g+=t(18,78+i*21,esc,13,"#e6edf3",400,"start",True,'xml:space="preserve" style="white-space:pre;font-variant-ligatures:none"')
g+=t(0,300,"RTL = Register Transfer Level:",14,TEAL,700)+tl(0,322,["you describe registers and the logic","between them, not individual transistors."],13.5,MUTED)
# testbench diagram
X=400
g+=box(X,10,620,330,"#f8f9fa",LINE,16,1.5)+t(X+20,38,"TESTBENCH (simulation only, never becomes hardware)",12.5,MUTED,700)
g+=box(X+25,80,130,70,SKYS,SKY,10)+tl(X+90,108,["Stimulus","generator"],14,SKY,700,"middle")
g+=box(X+235,70,150,90,SOFT,TEAL,10,2.5)+t(X+310,110,"DUT",20,TEAL,800,"middle")+t(X+310,132,"your counter",12,MUTED,400,"middle")
g+=box(X+465,80,130,70,INDS,IND,10)+tl(X+530,108,["Monitor","(watch outputs)"],13,IND,700,"middle")
g+=box(X+235,235,150,70,AMBS,AMB,10)+tl(X+310,263,["Scoreboard","pass / fail"],14,AMB,700,"middle")
g+=box(X+465,235,130,70,ROSES,ROSE,10)+tl(X+530,263,["Reference","model"],14,ROSE,700,"middle")
g+=box(X+25,235,130,70,"#fff",LINE,10)+tl(X+90,263,["Coverage","what was tested?"],13,INK,700,"middle")
g+=arr(X+157,115,X+231,115,"s")+t(X+194,105,"inputs",11,MUTED,400,"middle")
g+=arr(X+387,115,X+461,115,"i")+t(X+424,105,"outputs",11,MUTED,400,"middle")
g+=path(f"M{X+530} 152 L{X+530} 190 L{X+340} 190 L{X+340} 231","i")
g+=arr(X+463,270,X+389,270,"r")+t(X+426,260,"expected",11,MUTED,400,"middle")
g+=path(f"M{X+90} 152 L{X+90} 231","g",2,"5 4")
# waveform
Y=370
g+=t(0,Y,"What simulation shows: a waveform",15,INK,700)
g+=t(0,Y+40,"clk",13,MUTED,600,"start",True)+t(0,Y+80,"rst",13,MUTED,600,"start",True)+t(0,Y+120,"count",13,MUTED,600,"start",True)
x0=80; cw=58
d=f"M{x0} {Y+25}"
for k in range(16):
    xa=x0+k*cw
    d+=f" L{xa} {Y+25} L{xa+cw/2} {Y+25} L{xa+cw/2} {Y+45} L{xa+cw} {Y+45}"
g+=path(d,"t",2,end=False)
g+=path(f"M{x0} {Y+65} L{x0+cw*1.6} {Y+65} L{x0+cw*1.6} {Y+85} L{x0+cw*16} {Y+85}","s",2,end=False)
vals=["x","0","1","2","3","4","5","6","7","8","9","10","11","12","13","14"]
for k,v in enumerate(vals):
    xa=x0+k*cw
    fill="#fde8ec" if v=="x" else SOFT
    g+=f'<polygon points="{xa+4},{Y+115} {xa+8},{Y+103} {xa+cw-4},{Y+103} {xa+cw},{Y+115} {xa+cw-4},{Y+127} {xa+8},{Y+127}" fill="{fill}" stroke="{TEAL}" stroke-width="1"/>'
    g+=t(xa+cw/2+2,Y+120,v,12,INK,600,"middle",True)
P.append(page(TITLE,3,N,'<span class="step">STEPS 3 &amp; 4 &middot; RTL DESIGN AND VERIFICATION</span><h2>Write the logic, then try hard to break it</h2><p class="sub">Designers describe behaviour in Verilog. Verification engineers build a testbench around the design (the DUT, Design Under Test) and check every result against what is expected.</p><div class="grow">'+svg(1030,510,g)+'</div>'))

# ---------- page 4: synthesis ----------
def AND(x,y,s=1,c=INK):
    return f'<path d="M{x} {y} L{x+30*s} {y} A{25*s} {25*s} 0 0 1 {x+30*s} {y+50*s} L{x} {y+50*s} Z" fill="#fff" stroke="{c}" stroke-width="2.5"/>'
def OR(x,y,s=1,c=INK):
    return f'<path d="M{x} {y} Q{x+45*s} {y} {x+70*s} {y+25*s} Q{x+45*s} {y+50*s} {x} {y+50*s} Q{x+18*s} {y+25*s} {x} {y} Z" fill="#fff" stroke="{c}" stroke-width="2.5"/>'
g=""
ins=[("RTL code","design.v",TEAL,SOFT),("Constraints","design.sdc  (clock = 1 GHz)",IND,INDS),("Cell library","cells.lib  (gate delay, area, power)",AMB,AMBS)]
for i,(a,b,c,s) in enumerate(ins):
    y=20+i*88
    g+=box(0,y,270,70,s,c,10,1.8)+t(16,y+30,a,16,c,700)+t(16,y+53,b,11,MUTED,500,"start",True)
    g+=path(f"M272 {y+35} C 310 {y+35}, 310 150, 338 150",["t","i","m"][i])
g+=box(342,70,230,160,TEAL,"none",16)+t(457,110,"SYNTHESIS",20,"#fff",800,"middle")
for k,s in enumerate(["1  Translate RTL to logic","2  Optimise the logic","3  Map to library cells"]):
    g+=t(362,145+k*26,s,13.5,"#e6f4f2",500)
outs=[("Gate-level netlist","netlist.v"),("Reports","timing, area, power")]
for i,(a,b) in enumerate(outs):
    y=60+i*100
    g+=arr(574,150,640,y+35,"t")+box(645,y,200,70,"#fff",TEAL,10,1.8)+t(661,y+30,a,15,TEAL,700)+t(661,y+53,b,12,MUTED,500,"start",True)
g+=t(880,60,"Tools",13,INK,700)+tl(880,84,["Design Compiler","(Synopsys)","Genus (Cadence)","Yosys (free)"],12.5,MUTED)
# example
Y=300
g+=box(0,Y,1020,215,"#f8f9fa",LINE,16,1.2)
g+=t(24,Y+34,"Example",14,TEAL,700)
g+=box(24,Y+55,250,44,"#0d1117","none",8)+t(40,Y+83,"assign y = (a &amp; b) | c;",14,"#e6edf3",500,"start",True)
g+=arr(285,Y+77,345,Y+77,"t",2.5)
gx=390;gy=Y+30
g+=AND(gx+40,gy,1.1)+OR(gx+150,gy+20,1.1)
g+=path(f"M{gx} {gy+15} L{gx+40} {gy+15}","a",2,end=False)+path(f"M{gx} {gy+40} L{gx+40} {gy+40}","a",2,end=False)
g+=path(f"M{gx+101} {gy+27} L{gx+120} {gy+27} L{gx+120} {gy+35} L{gx+159} {gy+35}","a",2,end=False)
g+=path(f"M{gx} {gy+95} L{gx+130} {gy+95} L{gx+130} {gy+62} L{gx+159} {gy+62}","a",2,end=False)
g+=path(f"M{gx+227} {gy+47} L{gx+260} {gy+47}","a",2,end=False)
for (lx,ly,s) in [(gx-18,gy+20,"a"),(gx-18,gy+45,"b"),(gx-18,gy+100,"c"),(gx+266,gy+52,"y")]: g+=t(lx,ly,s,14,INK,700,"start",True)
g+=t(gx+130,gy+128,"AND2 + OR2  (two cells)",13,MUTED,600,"middle")
g+=t(700,Y+105,"or",15,MUTED,700,"middle")
g+=box(760,Y+50,130,95,SOFT,TEAL,10,2.5)+t(825,Y+95,"AO21",20,TEAL,800,"middle")+t(825,Y+120,"one cell",12,MUTED,500,"middle")
g+=path(f"M735 {Y+70} L760 {Y+70}","a",2,end=False)+path(f"M735 {Y+97} L760 {Y+97}","a",2,end=False)+path(f"M735 {Y+124} L760 {Y+124}","a",2,end=False)+path(f"M890 {Y+97} L915 {Y+97}","a",2,end=False)
g+=tl(24,Y+182,["The tool picks whichever cells meet the clock target with the least area and power.","Same logic, different hardware: that choice is what synthesis optimises."],13,INK)
P.append(page(TITLE,4,N,'<span class="step">STEP 5 &middot; LOGIC SYNTHESIS</span><h2>Turning code into real logic gates</h2><p class="sub">Synthesis reads your RTL, your timing goals and the foundry&#39;s cell library, and produces a netlist: a list of standard cells and the wires between them.</p><div class="grow">'+svg(1030,520,g)+'</div>'))

# ---------- page 5: floorplan ----------
g=""
DX,DY,DW,DH=20,10,500,500
g+=box(DX,DY,DW,DH,"#f1f3f5","#6b7280",6,2)
for k in range(12):
    p=DX+30+k*38
    g+=box(p,DY+6,24,24,"#cbd5e1","#94a3b8",3,1)+box(p,DY+DH-30,24,24,"#cbd5e1","#94a3b8",3,1)
    g+=box(DX+6,DY+30+k*38,24,24,"#cbd5e1","#94a3b8",3,1)+box(DX+DW-30,DY+30+k*38,24,24,"#cbd5e1","#94a3b8",3,1)
CX,CY,CW,CH=DX+60,DY+60,DW-120,DH-120
g+=box(CX-14,CY-14,CW+28,CH+28,"none",ROSE,4,5)+box(CX-24,CY-24,CW+48,CH+48,"none",SKY,4,5)
g+=box(CX,CY,CW,CH,"#fff","#9aa2ab",2,1)
for r in range(19): g+=f'<line x1="{CX}" y1="{CY+r*20}" x2="{CX+CW}" y2="{CY+r*20}" stroke="#e5e7eb" stroke-width="1"/>'
for k in range(5):
    x=CX+40+k*75
    g+=f'<rect x="{x}" y="{CY}" width="5" height="{CH}" fill="{ROSE}" opacity=".7"/><rect x="{x+10}" y="{CY}" width="5" height="{CH}" fill="{SKY}" opacity=".7"/>'
g+=box(CX+8,CY+8,130,100,IND,"none",4)+t(CX+73,CY+63,"SRAM",15,"#fff",700,"middle")
g+=box(CX+8,CY+CH-108,130,100,IND,"none",4)+t(CX+73,CY+CH-53,"SRAM",15,"#fff",700,"middle")
g+=box(CX+CW-118,CY+8,110,80,AMB,"none",4)+t(CX+CW-63,CY+53,"PLL",15,"#fff",700,"middle")
# legend
L=[("#cbd5e1","I/O pads: connect the chip to the outside world"),(SKY,"VDD power ring and stripes"),(ROSE,"VSS (ground) ring and stripes"),(IND,"Macros: big pre-made blocks like memories"),("#e5e7eb","Standard cell rows: where the logic gates go")]
for i,(c,s) in enumerate(L):
    g+=box(570,40+i*42,26,26,c,"none",5)+t(610,58+i*42,s,14,INK)
g+=box(570,270,450,230,SOFT,"none",14)+t(590,302,"Decisions made here",15,TEAL,700)
for i,s in enumerate(["Die size and shape (cost depends on area)","Where macros sit, usually at the edges","Utilisation: how full the core is (often 60 to 75%)","Power grid strong enough for every cell","Pin order to match the board or package"]):
    g+=f'<circle cx="598" cy="{332+i*30}" r="4" fill="{TEAL}"/>'+t(612,337+i*30,s,13.5,INK)
P.append(page(TITLE,5,N,'<span class="step">STEPS 6 &amp; 7 &middot; DFT AND FLOORPLAN</span><h2>Floorplan: the map of the chip</h2><p class="sub">Before any gate is placed, the team decides how big the chip is, where the large blocks go and how power reaches every corner. (DFT, done just before, adds scan chains so every chip can be tested after manufacture.)</p><div class="grow">'+svg(1030,520,g)+'</div>'))

# ---------- page 6: placement + CTS ----------
g=""
import random; random.seed(4)
def rows(x,y,legal):
    s=box(x,y,420,230,"#fff",LINE,8,1.2)
    for r in range(8): s+=f'<line x1="{x}" y1="{y+10+r*27}" x2="{x+420}" y2="{y+10+r*27}" stroke="#e5e7eb"/>'
    cols=[TEAL,TEAL2,IND,AMB,SKY]
    for r in range(8):
        xx=x+8
        while xx<x+400:
            w=random.choice([14,20,26,34])
            if xx+w>x+412: break
            if legal: s+=box(xx,y+12+r*27,w,23,random.choice(cols),"none",2,extra='opacity=".85"'); xx+=w+random.choice([0,0,2,6])
            else:
                s+=box(xx+random.randint(-4,4),y+8+r*27+random.randint(-5,5),w,23,random.choice(cols),"none",2,extra='opacity=".55"'); xx+=w+random.choice([-6,0,4])
    return s
g+=t(0,18,"Global placement (rough, overlapping)",14,MUTED,700)+rows(0,30,False)
g+=arr(430,145,470,145,"t",3)
g+=t(480,18,"Legal placement (on rows, no overlap)",14,TEAL,700)+rows(480,30,True)
g+=t(0,288,"Placement tries to keep connected cells close, so wires are short and fast.",14,INK)
# H tree
Y=320; ox=150; g+=t(0,Y+4,"Clock tree synthesis: an H-tree",15,INK,700)
def H(x,y,w,h,d,o):
    if d==0:
        return f'<rect x="{x-5}" y="{y-5}" width="10" height="10" fill="{AMB}"/>'
    s=f'<path d="M{x-w/2} {y-h/2} L{x-w/2} {y+h/2} M{x+w/2} {y-h/2} L{x+w/2} {y+h/2} M{x-w/2} {y} L{x+w/2} {y}" stroke="{TEAL}" stroke-width="{1+d}" fill="none"/>'
    s+=f'<polygon points="{x-6},{y-6} {x+6},{y} {x-6},{y+6}" fill="{IND}"/>'
    for sx in(-1,1):
        for sy in(-1,1): s+=H(x+sx*w/2,y+sy*h/2,w/2,h/2,d-1,o)
    return s
g+=H(ox+80,Y+112,230,100,3,0)
g+=t(ox+80,Y+215,"",1)
g+=box(600,Y+20,420,165,"#f8f9fa",LINE,12)
L=[(TEAL,"line","Clock wires, equal length on every branch"),(IND,"tri","Clock buffers that keep the edge sharp"),(AMB,"sq","Flip-flops that receive the clock")]
for i,(c,k,s) in enumerate(L):
    yy=Y+52+i*30
    if k=="line": g+=f'<line x1="620" y1="{yy}" x2="644" y2="{yy}" stroke="{c}" stroke-width="4"/>'
    elif k=="tri": g+=f'<polygon points="624,{yy-8} 640,{yy} 624,{yy+8}" fill="{c}"/>'
    else: g+=box(626,yy-7,14,14,c,"none",1)
    g+=t(656,yy+5,s,13.5,INK)
g+=t(620,Y+150,"Goal: low skew",14,TEAL,700)+t(735,Y+150,"(clock reaches every flop at almost",13,MUTED)+t(620,Y+170,"the same time)",13,MUTED)
P.append(page(TITLE,6,N,'<span class="step">STEPS 8 &amp; 9 &middot; PLACEMENT AND CLOCK TREE</span><h2>Put every gate in place, then wire up the clock</h2><p class="sub">A modern chip has millions to billions of cells. Placement finds a legal spot for each one; clock tree synthesis builds a balanced network so the clock edge arrives everywhere together.</p><div class="grow">'+svg(1030,520,g)+'</div>'))

# ---------- page 7: routing ----------
g=""
g+=t(0,18,"Side view: the metal stack",15,INK,700)
layers=[("M7","#b45309",34),("M6","#d97706",28),("M5","#4f46e5",18),("M4","#6366f1",18),("M3","#0284c7",14),("M2","#0f766e",14),("M1","#14b8a6",12)]
y=40
for i,(n,c,h) in enumerate(layers):
    g+=t(0,y+h/2+5,n,13,c,700,"start",True)
    for k in range(4 if i<2 else 7):
        w=(440/(4 if i<2 else 7))-14
        g+=box(50+k*(w+14),y,w,h,c,"none",2,extra='opacity=".9"')
    if i<len(layers)-1:
        for k in range(3): g+=box(80+k*150+i*6,y+h,10,14,"#475569","none",1)
    y+=h+14
g+=box(50,y,440,22,"#a8a29e","none",2)+t(0,y+16,"poly",12,"#57534e",700,"start",True)
for k in range(9): g+=box(62+k*48,y+4,22,14,"#e11d48","none",2,extra='opacity=".8"')
g+=box(50,y+26,440,50,"#d6d3d1","none",2)+t(270,y+57,"silicon: transistors live here",13,"#44403c",600,"middle")
g+=t(510,60,"Thick upper layers:",13.5,AMB,700)+tl(510,80,["power, clock and","long-distance signals"],12.5,MUTED)
g+=t(510,y-30,"Thin lower layers:",13.5,TEAL,700)+tl(510,y-10,["short local connections","between nearby cells"],12.5,MUTED)
g+=t(510,y+40,"Grey posts = vias,",12.5,MUTED)+t(510,y+58,"which join one layer to the next",12.5,MUTED)
# top view
X=700
g+=t(X,18,"Top view: layers alternate direction",15,INK,700)
g+=box(X,35,320,300,"#fff",LINE,8)
for k in range(9): g+=box(X+10,50+k*31,300,10,TEAL2,"none",2,extra='opacity=".55"')
for k in range(9): g+=box(X+20+k*34,40,10,290,IND,"none",2,extra='opacity=".55"')
for (a,b) in [(1,2),(3,5),(6,1),(7,7),(2,6),(4,3)]: g+=box(X+18+a*34,46+b*31,14,14,"#111827","none",2)
g+=box(X,350,14,14,TEAL2,"none",2)+t(X+22,362,"M2 runs horizontal",12.5,INK)+box(X+170,350,14,14,IND,"none",2)+t(X+192,362,"M3 runs vertical",12.5,INK)
g+=box(X,374,14,14,"#111827","none",2)+t(X+22,386,"Via where they connect",12.5,INK)
g+=box(X,410,320,105,SOFT,"none",12)+t(X+16,436,"Two passes",14,TEAL,700)+tl(X+16,460,["1. Global routing: plan rough paths","2. Detailed routing: exact tracks,","    obeying every spacing rule"],12.5,INK)
P.append(page(TITLE,7,N,'<span class="step">STEP 10 &middot; ROUTING</span><h2>Connecting millions of cells with metal</h2><p class="sub">Above the transistors sit many layers of copper wiring. The router draws every connection in the netlist on these layers without breaking any manufacturing rule.</p><div class="grow">'+svg(1030,520,g)+'</div>'))

# ---------- page 8: signoff + tapeout ----------
g=""
cards=[("STA","Static timing",TEAL,SOFT),("DRC","Design rules",IND,INDS),("LVS","Layout vs schematic",SKY,SKYS),("IR drop","Voltage drop",AMB,AMBS),("EM","Electromigration",ROSE,ROSES)]
cw=192
for i,(a,b,c,s) in enumerate(cards):
    x=i*(cw+15); y=0
    g+=box(x,y,cw,270,s,c,14,1.8)+t(x+16,y+32,a,20,c,800)+t(x+16,y+54,b,12.5,MUTED,600)
    cx=x+cw/2; cy=y+130
    if i==0:
        g+=box(x+14,cy-18,34,36,"#fff",c,4,2)+box(x+cw-48,cy-18,34,36,"#fff",c,4,2)+f'<path d="M{x+52} {cy} C {x+80} {cy-30}, {x+110} {cy+30}, {x+cw-52} {cy}" stroke="{c}" stroke-width="2.5" fill="none" stroke-dasharray="6 4"/>'
        g+=t(x+31,cy+4,"FF",11,c,700,"middle")+t(x+cw-31,cy+4,"FF",11,c,700,"middle")+t(cx,cy+45,"arrives before the next edge?",11,INK,500,"middle")
        g+=tl(x+16,y+210,["Every path meets setup","and hold, at every corner."],12,INK)
    if i==1:
        g+=box(x+30,cy-30,40,70,c,"none",3)+box(x+122,cy-30,40,70,c,"none",3)+arr(x+74,cy+5,x+118,cy+5,"a",1.5,"",True)+t(cx,cy-6,"min",11,INK,700,"middle")
        g+=tl(x+16,y+210,["Wires and shapes obey","every foundry rule."],12,INK)
    if i==2:
        g+=box(x+20,cy-30,60,60,"#fff",c,6,2)+box(x+112,cy-30,60,60,"#fff",c,6,2)+t(cx,cy+8,"=",26,c,800,"middle")
        g+=f'<path d="M{x+30} {cy+10} L{x+50} {cy-15} L{x+70} {cy+10}" stroke="{c}" stroke-width="3" fill="none"/>'
        for k in range(3): g+=box(x+120+k*16,cy-20+k*12,12,12,c,"none",2)
        g+=tl(x+16,y+210,["Layout matches the","netlist, net by net."],12,INK)
    if i==3:
        g+=f'<defs><linearGradient id="ir" x1="0" x2="1"><stop offset="0" stop-color="#22c55e"/><stop offset=".55" stop-color="#facc15"/><stop offset="1" stop-color="#ef4444"/></linearGradient></defs>'
        g+=box(x+20,cy-35,cw-40,70,"url(#ir)","none",6)+t(x+28,cy+55,"1.00 V",11,INK,600)+t(x+cw-28,cy+55,"0.95 V",11,ROSE,700,"end")
        g+=tl(x+16,y+210,["Every cell gets enough","voltage under load."],12,INK)
    if i==4:
        g+=box(x+20,cy-8,cw-40,16,c,"none",3,extra='opacity=".75"')
        for k in range(4): g+=arr(x+30+k*36,cy,x+56+k*36,cy,"w",2)
        g+=tl(x+16,y+210,["Wires are wide enough","to carry current for years."],12,INK)
# tapeout strip
Y=300
g+=box(0,Y,1020,215,"#f8f9fa",LINE,16,1.2)+t(24,Y+34,"After signoff: tapeout and manufacturing",15,INK,700)
items=["GDSII file","Photomasks","Wafer fab","Dies cut","Package &amp; test"]
for i,s in enumerate(items):
    x=40+i*200; y=Y+60
    if i==0: g+=box(x+20,y,80,100,"#fff",TEAL,6,2)+t(x+60,y+56,"GDS",16,TEAL,800,"middle",True)
    if i==1:
        for k in range(3): g+=box(x+10+k*12,y+k*10,80,80,"#fff",IND,4,1.8)
    if i==2:
        g+=f'<circle cx="{x+60}" cy="{y+50}" r="50" fill="#e0e7ff" stroke="{IND}" stroke-width="2"/>'
        for a in range(-4,5):
            for b in range(-4,5):
                if (a*11)**2+(b*11)**2<44**2: g+=box(x+60+a*11-4.5,y+50+b*11-4.5,9,9,TEAL,"none",1)
    if i==3:
        for k in range(4): g+=box(x+12+(k%2)*52,y+(k//2)*52,44,44,TEAL,"none",4)
    if i==4:
        g+=box(x+20,y+10,80,80,"#1f2937","none",8)
        for k in range(5): g+=box(x+28+k*14,y,6,10,"#9ca3af","none",1)+box(x+28+k*14,y+90,6,10,"#9ca3af","none",1)
    g+=t(x+60,Y+190,s,13.5,INK,600,"middle")
    if i<4: g+=arr(x+130,Y+110,x+175,Y+110,"t",2.5)
P.append(page(TITLE,8,N,'<span class="step">STEPS 11 &amp; 12 &middot; SIGNOFF AND TAPEOUT</span><h2>Five checks before the chip can be made</h2><p class="sub">A mistake found after manufacturing costs months and a new set of masks, so the final layout must pass every check below. Then the GDSII file goes to the foundry: this is called tapeout.</p><div class="grow">'+svg(1030,520,g)+'</div>'))

# ---------- page 9: cheat sheet ----------
rows9=[("<code>.v&nbsp;/&nbsp;.sv</code>","RTL or netlist","Your logic in Verilog / SystemVerilog"),
("<code>.sdc</code>","Constraints","Clock speed, input and output delays"),
("<code>.lib</code>","Timing library","Delay, power and area of each standard cell"),
("<code>.lef</code>","Physical abstract","Size and pin shapes of cells and macros"),
("<code>.def</code>","Design exchange","Where every cell and wire sits"),
("<code>.spef</code>","Parasitics","Resistance and capacitance of the real wires"),
("<code>.gds</code>","Final layout","Every polygon on every layer, sent to the fab")]
tb='<table><tr><th>File</th><th>What it is</th><th>Contains</th></tr>'+''.join(f'<tr><td style="white-space:nowrap">{a}</td><td>{b}</td><td>{d}</td></tr>' for a,b,d in rows9)+'</table>'
tools=[("Simulation","VCS, Xcelium, Questa","Icarus Verilog, Verilator"),("Synthesis","Design Compiler, Genus","Yosys"),("Place &amp; route","Fusion Compiler, Innovus","OpenROAD"),("Timing (STA)","PrimeTime, Tempus","OpenSTA"),("DRC / LVS","Calibre, Pegasus","Magic, KLayout, Netgen")]
tt='<table><tr><th>Task</th><th>Industry tools</th><th>Free, to practise</th></tr>'+''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td style="color:#0f766e;font-weight:600">{c}</td></tr>' for a,b,c in tools)+'</table>'
# span chart
g=""
steps=["3 RTL","4 Verify","5 Synth","6 DFT","7 Floor","8 Place","9 CTS","10 Route","11 Signoff","12 Tapeout"]
X0=90; CW=92
for k,sn in enumerate(steps):
    c=TEAL if k<3 else (IND if k<8 else AMB)
    g+=box(X0+k*CW+2,0,CW-4,24,c,"none",6)+t(X0+k*CW+CW/2,16,sn,11,"#fff",700,"middle")
spans=[(".v",0,8,TEAL),(".sdc",2,8,IND),(".lib",2,8,AMB),(".lef",4,7,SKY),(".def",4,8,IND),(".spef",8,8,ROSE),(".gds",9,9,TEAL)]
for r,(f,a,b,c) in enumerate(spans):
    y=36+r*22
    g+=t(0,y+13,f,12,c,700,"start",True)
    g+=f'<line x1="{X0}" y1="{y+8}" x2="{X0+10*CW}" y2="{y+8}" stroke="#eef0f2" stroke-width="12" stroke-linecap="round"/>'
    g+=box(X0+a*CW+6,y+2,(b-a+1)*CW-12,12,c,"none",6,extra='opacity=".85"')
chart='<div style="margin-top:4mm"><div style="font-weight:700;font-size:10.5pt;margin-bottom:1mm">Which step uses which file</div>'+svg(1010,190,g).replace('<svg ','<svg style="width:100%;height:60mm" ')+'</div>'
body='<span class="step">CHEAT SHEET</span><h2>Files and tools you will meet</h2><p class="sub">Keep this page handy. Open-source flows like OpenLane combine the free tools into a complete RTL-to-GDSII flow you can run on a laptop.</p>'
body+='<div style="display:grid;grid-template-columns:1.15fr 1fr;gap:7mm">'+'<div>'+tb+'</div><div>'+tt+'<div class="note" style="margin-top:3mm;background:#e6f4f2;border-radius:10px;padding:3mm 4mm"><b>Next on LearnSilicon:</b> the free Verilog Fundamentals course covers steps 3 and 4 hands-on.</div></div></div>'+chart
P.append(page(TITLE,9,N,body))

render(doc(P),"rtl-to-gdsii","/home/user/learnsilicon/assets/learning-paths")
