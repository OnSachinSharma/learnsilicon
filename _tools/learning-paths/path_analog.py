import sys, math; sys.path.insert(0,"/tmp/lp")
from common import *
TITLE="The Analog Design Flow"
N=8
P=[]

# cover art: bode + sine
art='<svg viewBox="0 0 500 560" xmlns="http://www.w3.org/2000/svg">'
art+='<rect x="20" y="40" width="460" height="230" rx="16" fill="rgba(255,255,255,.1)" stroke="rgba(255,255,255,.45)" stroke-width="2"/>'
art+='<path d="M40 90 L210 90 C 260 90, 280 120, 300 150 L460 250" fill="none" stroke="#99f6e4" stroke-width="5"/>'
art+='<path d="M40 120 L180 122 C 230 125, 250 170, 300 200 C 350 230, 380 236, 460 240" fill="none" stroke="#fde68a" stroke-width="4" stroke-dasharray="10 7"/>'
art+=t(40,72,"gain",15,"#99f6e4",700)+t(460,72,"phase",15,"#fde68a",700,"end")
art+='<rect x="20" y="300" width="460" height="230" rx="16" fill="rgba(255,255,255,.1)" stroke="rgba(255,255,255,.45)" stroke-width="2"/>'
d="M40 415"
for k in range(0,421,4):
    d+=f" L{40+k} {415-80*math.sin(k/420*4*math.pi)*math.exp(-k/600)}"
art+=f'<path d="{d}" fill="none" stroke="#fff" stroke-width="4"/>'
art+='</svg>'
P.append(cover("Learning path &middot; Analog","The Analog<br>Design Flow",
 "How analog circuits are designed: from a spec sheet to hand calculations, simulations, corners, layout and post-layout checks. Shown with a two-stage op-amp, in diagrams and plots.",
 "8 pages &middot; Beginner to intermediate &middot; learnsilicon.com",art))

# page 2: flow
g=""
r1=[("1","Specification",ROSE),("2","Topology",ROSE),("3","Hand calculations",ROSE),("4","Schematic and sizing",IND),("5","Pre-layout simulation",IND),("6","Corners and Monte Carlo",IND)]
r2=[("7","Layout",AMB),("8","DRC and LVS",AMB),("9","Extraction (PEX)",AMB),("10","Post-layout simulation",TEAL),("11","Tapeout",TEAL),("12","Silicon measurement",TEAL)]
W=150
for i,(n,a,c) in enumerate(r1):
    x=i*176; g+=box(x,60,W,80,c,"none",12)+f'<circle cx="{x+20}" cy="{80}" r="11" fill="#fff"/>'+t(x+20,84,n,11,c,800,"middle")+tl(x+W/2+8,110 if len(a)<15 else 102,wrap(a,15),13.5,"#fff",800,"middle",1.25)
    if i<5: g+=arr(x+W+2,100,x+174,100,"g",2)
for i,(n,a,c) in enumerate(r2):
    x=(5-i)*176; g+=box(x,300,W,80,c,"none",12)+f'<circle cx="{x+20}" cy="{320}" r="11" fill="#fff"/>'+t(x+20,324,n,11,c,800,"middle")+tl(x+W/2+8,350 if len(a)<15 else 342,wrap(a,15),13.5,"#fff",800,"middle",1.25)
    if i<5: g+=arr(x-2,340,x-24,340,"g",2)
g+=path(f"M{5*176+W/2} 142 L{5*176+W/2} 296","g",2)
g+=path("M790 60 C 790 10, 440 10, 440 56","r",2,"6 4")+t(615,20,"specs not met: resize or change topology",12,ROSE,700,"middle")
g+=path("M500 382 C 500 450, 880 450, 880 384","r",2,"6 4")+t(690,462,"performance lost to parasitics: fix layout",12,ROSE,700,"middle")
g+=t(0,40,"DESIGN",12,ROSE,700)+t(530,40,"VERIFY",12,IND,700)+t(0,282,"",1)
g+=box(0,175,1030,88,SOFT,"none",14)+tl(20,207,["Unlike digital design, there is no synthesis tool: the designer chooses every transistor size by hand, guided by equations","and simulation. Expect many loops through steps 3 to 6 before the circuit meets every spec at every corner."],13,INK,400,"start",1.6)
P.append(page(TITLE,2,N,'<span class="step">THE BIG PICTURE</span><h2>Twelve steps, with lots of loops</h2><p class="sub">Analog design is iterative. Red arrows show the loops that happen on almost every project.</p><div class="grow">'+svg(1030,480,g)+'</div>'))

# page 3: specs
specs=[("DC gain","&ge; 70 dB","How much the op-amp amplifies at low frequency",TEAL),("Unity-gain bandwidth","10 MHz","Frequency where gain falls to 1 (0 dB)",TEAL),("Phase margin","&ge; 60&deg;","Stability: too low and the output rings",IND),("Slew rate","&ge; 5 V/&micro;s","How fast the output can swing for big steps",IND),("Power","&le; 200 &micro;W","Supply current &times; supply voltage",AMB),("Input noise","&le; 30 nV/&radic;Hz","Smallest signal the circuit can resolve",AMB),("Output swing","0.2 to 1.6 V","Range the output can reach on a 1.8 V supply",ROSE),("CMRR, PSRR","&ge; 60 dB","Rejection of common-mode and supply noise",ROSE)]
body='<span class="step">STEP 1 &middot; SPECIFICATION</span><h2>Start with numbers, not circuits</h2><p class="sub">Every analog block begins as a table of targets. Here is a typical spec for a two-stage op-amp on a 1.8 V process (example values).</p><div class="tg" style="grid-template-columns:repeat(4,1fr);flex:1;grid-auto-rows:1fr;margin-bottom:8mm">'
for a,v,d,c in specs:
    body+=f'<div class="tc" style="border-left:5px solid {c};display:flex;flex-direction:column;justify-content:center"><div style="font-size:10pt;color:#5f6670;font-weight:700">{a}</div><div style="font-size:21pt;font-weight:800;color:{c};margin:1mm 0">{v}</div><div style="font-size:9.6pt">{d}</div></div>'
body+='</div><div class="note" style="background:#fef3e2;border-radius:10px;padding:3.5mm 5mm;margin-bottom:6mm"><b style="color:#d97706">Trade-offs everywhere:</b> more gain usually costs bandwidth, more bandwidth costs power, less noise costs area. A spec sheet tells you which ones matter most.</div>'
P.append(page(TITLE,3,N,body))

# page 4: topology + hand calcs
g=""
# block diagram
g+=box(0,30,520,250,"#f8f9fa","none",14)+t(18,58,"Two-stage op-amp",15,INK,700)
g+=box(30,90,170,120,ROSE,"none",12)+tl(115,130,["Stage 1","diff pair +","mirror load"],13,"#fff",700,"middle",1.3)
g+=box(290,90,150,120,IND,"none",12)+tl(365,135,["Stage 2","common source"],13,"#fff",700,"middle",1.3)
g+=arr(202,150,286,150,"a",2.5)+arr(442,150,505,150,"a",2.5)+t(495,140,"Vout",12,INK,700,"end")
g+=f'<path d="M5 125 L28 125 M5 175 L28 175" stroke="{INK}" stroke-width="2.5"/>'+t(2,118,"Vin+",11,INK,700)+t(2,195,"Vin&minus;",11,INK,700)
# Cc
g+=f'<path d="M245 150 L245 245 L345 245 M355 245 L470 245 L470 150" stroke="{AMB}" stroke-width="2.5" fill="none"/>'+f'<line x1="345" y1="230" x2="345" y2="260" stroke="{AMB}" stroke-width="3"/><line x1="355" y1="230" x2="355" y2="260" stroke="{AMB}" stroke-width="3"/>'+t(350,275,"Cc (Miller capacitor)",12,AMB,700,"middle")
g+=box(0,300,520,190,SOFT,"none",14)+t(18,328,"Why this topology?",14,TEAL,700)
g+=tl(18,354,wrap("Stage 1 gives high gain and a differential input. Stage 2 adds more gain and a wide output swing. The Miller capacitor Cc splits the two poles so the loop stays stable.",68),12.5,INK,400,"start",1.5)
g+=tl(18,440,["Other choices: telescopic, folded cascode,","current-mirror OTA. Each trades gain, swing and power."],12,MUTED)
# equations
eq=[("Transconductance","g_m = 2 I_D / V_ov","How strongly the current responds to gate voltage"),("Output resistance","r_o &asymp; 1 / (&lambda; I_D)","Longer channels give larger ro"),("Stage gain","A_v = g_m (r_o1 &#8741; r_o2)","Gain of one stage = gm times the load"),("Bandwidth","GBW &asymp; g_m1 / (2&pi; C_c)","Set by the input pair and Cc"),("Slew rate","SR = I_tail / C_c","Max output slope for big steps"),("Stability","p2 &asymp; g_m6 / C_L","Keep p2 well above GBW for 60&deg; margin")]
for i,(a,e,d) in enumerate(eq):
    y=30+i*78
    e2=e.replace("g_m1","g<tspan font-size='10' dy='4'>m1</tspan><tspan dy='-4'></tspan>").replace("g_m6","g<tspan font-size='10' dy='4'>m6</tspan><tspan dy='-4'></tspan>").replace("g_m","g<tspan font-size='10' dy='4'>m</tspan><tspan dy='-4'></tspan>").replace("I_D","I<tspan font-size='10' dy='4'>D</tspan><tspan dy='-4'></tspan>").replace("V_ov","V<tspan font-size='10' dy='4'>ov</tspan><tspan dy='-4'></tspan>").replace("r_o1","r<tspan font-size='10' dy='4'>o1</tspan><tspan dy='-4'></tspan>").replace("r_o2","r<tspan font-size='10' dy='4'>o2</tspan><tspan dy='-4'></tspan>").replace("r_o","r<tspan font-size='10' dy='4'>o</tspan><tspan dy='-4'></tspan>").replace("A_v","A<tspan font-size='10' dy='4'>v</tspan><tspan dy='-4'></tspan>").replace("C_c","C<tspan font-size='10' dy='4'>c</tspan><tspan dy='-4'></tspan>").replace("C_L","C<tspan font-size='10' dy='4'>L</tspan><tspan dy='-4'></tspan>").replace("I_tail","I<tspan font-size='10' dy='4'>tail</tspan><tspan dy='-4'></tspan>")
    g+=box(560,y,470,68,"#fff",LINE,10,1.2)+t(578,y+24,a,12,MUTED,700)+t(578,y+52,e2,17,INK,700,extra='font-style="italic"')+tl(820,y+24,wrap(d,30),11.5,MUTED)
P.append(page(TITLE,4,N,'<span class="step">STEPS 2 &amp; 3 &middot; TOPOLOGY AND HAND CALCULATIONS</span><h2>Pick a circuit, then size it on paper</h2><p class="sub">Simple square-law equations give a first set of transistor sizes and currents. They are not exact, but they tell you which knob moves which spec. Many designers also use the g<sub>m</sub>/I<sub>D</sub> method with simulated lookup tables.</p><div class="grow">'+svg(1030,500,g)+'</div>'))

# page 5: simulations
g=""
def frame(x,y,w,h,title,c):
    return box(x,y,w,h,"#fff",LINE,12,1.2)+t(x+16,y+26,title,14,c,800)
# DC op
x,y=0,0
g+=frame(x,y,500,230,"DC operating point",TEAL)
rows=[("M1, M2","input pair","saturation"),("M3, M4","mirror load","saturation"),("M5","tail source","saturation"),("M6","2nd stage","saturation"),("M7","current source","saturation")]
for k,(a,b,c_) in enumerate(rows):
    yy=y+56+k*32
    g+=t(x+20,yy+4,a,12.5,INK,700,"start",True)+t(x+120,yy+4,b,12.5,MUTED)+box(x+330,yy-12,120,22,SOFT,"none",11)+t(x+390,yy+3,c_,11.5,TEAL,700,"middle")
g+=t(x+20,y+218,"Check first: every transistor in the right region.",11.5,MUTED,600)
# AC
x,y=530,0
g+=frame(x,y,500,230,"AC: Bode plot",IND)
X0,Y0,WW,HH=x+50,y+45,420,150
g+=f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y0+HH}" stroke="#cbd5e1"/><line x1="{X0}" y1="{Y0+HH}" x2="{X0+WW}" y2="{Y0+HH}" stroke="#cbd5e1"/>'
zero=Y0+100
g+=f'<line x1="{X0}" y1="{zero}" x2="{X0+WW}" y2="{zero}" stroke="#e5e7eb" stroke-dasharray="4 4"/>'+t(X0-6,zero+4,"0 dB",10,MUTED,600,"end")
g+=f'<path d="M{X0} {Y0+8} L{X0+90} {Y0+8} C {X0+120} {Y0+8}, {X0+130} {Y0+20}, {X0+150} {Y0+30} L{X0+290} {zero} L{X0+360} {Y0+HH-4}" fill="none" stroke="{IND}" stroke-width="3"/>'
g+=f'<path d="M{X0} {Y0+40} L{X0+100} {Y0+42} C {X0+140} {Y0+48}, {X0+150} {Y0+78}, {X0+200} {Y0+84} L{X0+280} {Y0+92} C {X0+320} {Y0+98}, {X0+340} {Y0+125}, {X0+410} {Y0+140}" fill="none" stroke="{AMB}" stroke-width="2.5" stroke-dasharray="7 5"/>'
g+=f'<line x1="{X0+290}" y1="{zero}" x2="{X0+290}" y2="{Y0+HH}" stroke="{ROSE}" stroke-dasharray="3 3"/>'+t(X0+296,Y0+HH-6,"GBW",10.5,ROSE,700)
g+=t(X0+100,Y0+2,"gain",11,IND,700)+t(X0+150,Y0+75,"phase",11,AMB,700)
g+=t(x+20,y+218,"Read off gain, GBW and phase margin.",11.5,MUTED,600)
# Tran
x,y=0,250
g+=frame(x,y,500,230,"Transient: step response",AMB)
X0,Y0=x+40,y+60
g+=f'<path d="M{X0} {Y0+130} L{X0+60} {Y0+130} L{X0+60} {Y0+20} L{X0+420} {Y0+20}" fill="none" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="5 4"/>'
d=f"M{X0} {Y0+130} L{X0+60} {Y0+130}"
for k in range(0,361,3):
    tt=k/40; v=1-math.exp(-tt*0.9)*math.cos(1.6*tt)
    d+=f" L{X0+60+k} {Y0+130-110*v}"
g+=f'<path d="{d}" fill="none" stroke="{AMB}" stroke-width="3"/>'+t(X0+200,Y0-12,"small overshoot = good margin",11,AMB,700)
g+=t(x+20,y+218,"Check settling time, overshoot and slew rate.",11.5,MUTED,600)
# Noise
x,y=530,250
g+=frame(x,y,500,230,"Noise: input-referred",ROSE)
X0,Y0=x+50,y+50
g+=f'<line x1="{X0}" y1="{Y0}" x2="{X0}" y2="{Y0+140}" stroke="#cbd5e1"/><line x1="{X0}" y1="{Y0+140}" x2="{X0+420}" y2="{Y0+140}" stroke="#cbd5e1"/>'
g+=f'<path d="M{X0+5} {Y0+10} L{X0+200} {Y0+95} C {X0+230} {Y0+105}, {X0+250} {Y0+108}, {X0+280} {Y0+108} L{X0+415} {Y0+108}" fill="none" stroke="{ROSE}" stroke-width="3"/>'
g+=t(X0+70,Y0+30,"1/f (flicker) noise",11,ROSE,700)+t(X0+300,Y0+100,"white (thermal)",11,ROSE,700)
g+=f'<line x1="{X0+235}" y1="{Y0+20}" x2="{X0+235}" y2="{Y0+140}" stroke="{MUTED}" stroke-dasharray="3 3"/>'+t(X0+240,Y0+30,"corner",10.5,MUTED,700)
g+=t(x+20,y+218,"Bigger input devices reduce flicker noise.",11.5,MUTED,600)
P.append(page(TITLE,5,N,'<span class="step">STEP 5 &middot; SIMULATION</span><h2>Four simulations every designer runs</h2><p class="sub">A SPICE simulator solves the circuit with detailed transistor models from the foundry. These four views answer most first questions about an op-amp.</p><div class="grow">'+svg(1030,485,g)+'</div>'))

# page 6: corners + MC
g=""
g+=t(0,20,"PVT corners: Process, Voltage, Temperature",15,INK,700)
procs=["TT","FF","SS","FS","SF"]; temps=["&minus;40&deg;C","27&deg;C","125&deg;C"]; volts=["1.62 V","1.8 V","1.98 V"]
X0,Y0=110,70
for i,pr in enumerate(procs): g+=t(X0+i*72+30,Y0-10,pr,13,INK,800,"middle")
fails={(2,2,0),(2,1,0),(3,2,0)}
r=0
for vi,v in enumerate(volts):
    for ti,tm in enumerate(temps):
        y=Y0+r*38
        g+=t(0,y+22,f"{v}, {tm}",11.5,MUTED,600)
        for i in range(5):
            bad=(i,ti,vi) in fails
            g+=box(X0+i*72,y,62,30,ROSES if bad else SOFT,"none",6)+t(X0+i*72+31,y+20,"fail" if bad else "pass",11,ROSE if bad else TEAL,700,"middle")
        r+=1
g+=tl(0,Y0+9*38+28,wrap("45 combinations in this example. Slow-slow silicon, low voltage and hot temperature is often the worst case for speed.",70),12,INK)
g+=tl(0,Y0+9*38+70,["FF / SS: both NMOS and PMOS fast / slow.","FS / SF: NMOS fast, PMOS slow, and the reverse."],11.5,MUTED)
# MC histogram
X,Yb=600,400
g+=t(X-20,20,"Monte Carlo: random mismatch",15,INK,700)
g+=box(X-20,40,450,420,"#f8f9fa","none",14)
for k in range(-12,13):
    xv=k/4; h=300*math.exp(-xv*xv/2)
    g+=box(X+190+k*15,Yb-h,13,h,IND,"none",2,extra='opacity=".85"')
g+=f'<line x1="{X+10}" y1="{Yb}" x2="{X+400}" y2="{Yb}" stroke="#94a3b8"/>'
for s_,lab in [(-3,"&minus;3&sigma;"),(0,"0"),(3,"+3&sigma;")]:
    xx=X+196+s_*60
    g+=f'<line x1="{xx}" y1="{Yb-290}" x2="{xx}" y2="{Yb}" stroke="{ROSE if s_ else MUTED}" stroke-dasharray="4 4" stroke-width="1.5"/>'+t(xx,Yb+20,lab,12,ROSE if s_ else MUTED,700,"middle")
g+=t(X+196,Yb+44,"input offset voltage across 1000 runs",12,INK,700,"middle")
g+=t(X,70,"Each run gives every transistor slightly",11.5,MUTED)+t(X,86,"different parameters, like real silicon.",11.5,MUTED)
P.append(page(TITLE,6,N,'<span class="step">STEP 6 &middot; CORNERS AND MONTE CARLO</span><h2>Will it work on every chip, every day?</h2><p class="sub">Real chips vary from wafer to wafer, supplies droop, and temperatures swing. The design must meet spec across all of it, not just at room temperature.</p><div class="grow">'+svg(1030,500,g)+'</div>'))

# page 7: layout + post-layout
g=""
g+=box(0,20,300,200,"#f8f9fa","none",14)+t(18,48,"1  Matched layout",14,TEAL,800)
for r_,row in enumerate(["ABBA","BAAB"]):
    for c_,ch in enumerate(row):
        g+=box(60+c_*46,80+r_*46,40,40,TEAL if ch=="A" else AMB,"none",6)+t(80+c_*46,106+r_*46,ch,14,"#fff",800,"middle")
g+=t(18,200,"Input pair in common centroid",12,MUTED,600)
g+=arr(305,120,345,120,"t",3)
g+=box(350,20,330,200,"#f8f9fa","none",14)+t(368,48,"2  Extraction adds R and C",14,AMB,800)
# wire with R and C
g+=f'<path d="M380 120 L420 120 l6 -10 l10 20 l10 -20 l10 20 l10 -20 l6 10 L520 120 l6 -10 l10 20 l10 -20 l10 20 l10 -20 l6 10 L650 120" fill="none" stroke="{INK}" stroke-width="2.5"/>'
for cx_ in [500,630]:
    g+=f'<path d="M{cx_} 120 L{cx_} 150 M{cx_-14} 150 L{cx_+14} 150 M{cx_-14} 158 L{cx_+14} 158 M{cx_} 158 L{cx_} 180 M{cx_-10} 180 L{cx_+10} 180" stroke="{AMB}" stroke-width="2.5" fill="none"/>'
g+=t(368,205,"Every wire becomes resistors and capacitors",12,MUTED,600)
g+=arr(685,120,725,120,"t",3)
g+=box(730,20,300,200,"#f8f9fa","none",14)+t(748,48,"3  Simulate again",14,ROSE,800)
X0,Y0=760,70
g+=f'<path d="M{X0} {Y0+10} L{X0+80} {Y0+10} C {X0+110} {Y0+10}, {X0+120} {Y0+25}, {X0+140} {Y0+35} L{X0+250} {Y0+120}" fill="none" stroke="{IND}" stroke-width="3"/>'
g+=f'<path d="M{X0} {Y0+10} L{X0+70} {Y0+10} C {X0+95} {Y0+10}, {X0+105} {Y0+28}, {X0+120} {Y0+40} L{X0+215} {Y0+120}" fill="none" stroke="{ROSE}" stroke-width="3" stroke-dasharray="7 5"/>'
g+=t(X0+150,Y0+22,"pre-layout",11,IND,700)+t(X0+50,Y0+100,"post-layout",11,ROSE,700)
g+=t(748,205,"Bandwidth and margin usually drop",12,MUTED,600)
g+=box(0,250,1030,240,SOFT,"none",14)+t(20,282,"What changes after layout, and what to do",15,TEAL,700)
tips=[("Lower bandwidth","Wire capacitance loads high-impedance nodes. Keep those wires short."),("Less phase margin","Extra capacitance moves the second pole. Re-check Cc and the output stage."),("Offset","Mismatch and IR drop. Use common centroid, dummies and wide supply lines."),("Noise coupling","Digital signals couple into analog nodes. Shield, separate and use guard rings.")]
for i,(a,b) in enumerate(tips):
    x=20+(i%2)*505; y=305+(i//2)*88
    g+=box(x,y,485,76,"#fff","none",10)+t(x+16,y+26,a,13.5,INK,700)+tl(x+16,y+48,wrap(b,64),12,MUTED)
P.append(page(TITLE,7,N,'<span class="step">STEPS 7 TO 10 &middot; LAYOUT AND POST-LAYOUT</span><h2>Layout changes the circuit</h2><p class="sub">Analog layout is drawn by hand. Once it passes DRC and LVS, extraction adds the real wire parasitics and the circuit is simulated again.</p><div class="grow">'+svg(1030,500,g)+'</div>'))

# page 8: cheat sheet
an=[("<code>.op</code>","DC operating point","Is every transistor biased correctly?"),("<code>.dc</code>","DC sweep","How does the output change with input or supply?"),("<code>.ac</code>","Small-signal AC","Gain, bandwidth, CMRR, PSRR"),("<code>.tran</code>","Transient","Step response, slew, settling, distortion"),("<code>.noise</code>","Noise","Input-referred noise spectrum"),("stb","Stability","Loop gain and phase margin (Spectre)"),("pss / pnoise","Periodic analyses","PLLs, mixers, oscillators (Spectre)")]
tb='<table><tr><th>Analysis</th><th>Name</th><th>Question it answers</th></tr>'+''.join(f'<tr><td style="white-space:nowrap"><b>{a}</b></td><td>{b}</td><td>{c}</td></tr>' for a,b,c in an)+'</table>'
code='''<div style="background:#0d1117;border-radius:10px;padding:4mm 5mm;color:#e6edf3;font-family:JetBrains Mono,monospace;font-size:9.4pt;line-height:1.6;white-space:pre"><span style="color:#8b949e">* rc.cir : your first ngspice run</span>
V1 in  0 DC 0 AC 1
R1 in  out 1k
C1 out 0   1n
<span style="color:#ff7b72">.ac</span> dec 20 10 100meg
<span style="color:#ff7b72">.control</span>
run
plot vdb(out)    <span style="color:#8b949e">* -3 dB near 159 kHz</span>
<span style="color:#ff7b72">.endc</span>
<span style="color:#ff7b72">.end</span></div>'''
body='<span class="step">CHEAT SHEET</span><h2>Simulations, tools and a first exercise</h2><p class="sub">Practise free with Xschem (schematic), ngspice (simulation) and Magic or KLayout (layout) on the open SKY130 or GF180MCU process.</p><div style="display:grid;grid-template-columns:1.25fr 1fr;gap:7mm"><div>'+tb+'</div><div>'+code+'<div class="note" style="margin-top:4mm;background:#e6f4f2;border-radius:10px;padding:3.5mm 4.5mm"><b>Check your result:</b> the corner frequency is 1/(2&pi;RC) = 1/(2&pi; &times; 1 k&Omega; &times; 1 nF) &asymp; 159 kHz. Next, replace R1 with a transistor amplifier and repeat.</div></div></div>'
chain=[("Xschem","draw schematic"),("ngspice","simulate"),("Magic / KLayout","draw layout"),("Netgen","LVS"),("Magic ext","extract"),("ngspice","post-layout sim")]
body+='<div style="margin-top:7mm;font-weight:800;font-size:12pt">A complete free analog flow</div><div style="display:flex;align-items:center;gap:2mm;margin-top:3mm">'+'<span style="color:#9aa2ab;font-weight:800">&#8594;</span>'.join(f'<div style="flex:1;background:#fde8ec;border-radius:10px;padding:3mm;text-align:center"><b style="color:#e11d48">{a}</b><br><span style="font-size:9.4pt;color:#5f6670">{b}</span></div>' for a,b in chain)+'</div>'
P.append(page(TITLE,8,N,body))

render(doc(P),"analog-design-flow","/home/user/learnsilicon/assets/learning-paths")
