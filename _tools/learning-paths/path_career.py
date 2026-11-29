import sys; sys.path.insert(0,"/tmp/lp")
from common import *
TITLE="The VLSI Career Roadmap"
N=8
P=[]

# cover art: a winding road with milestones
art='<svg viewBox="0 0 500 560" xmlns="http://www.w3.org/2000/svg">'
art+='<path d="M40 540 C 40 420, 420 460, 400 340 C 380 230, 80 280, 110 170 C 135 80, 330 110, 420 40" fill="none" stroke="rgba(255,255,255,.25)" stroke-width="44" stroke-linecap="round"/>'
art+='<path d="M40 540 C 40 420, 420 460, 400 340 C 380 230, 80 280, 110 170 C 135 80, 330 110, 420 40" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="14 12"/>'
for (x,y,lab,c) in [(52,478,"Basics","#99f6e4"),(330,420,"Verilog","#fde68a"),(320,282,"Pick a track","#c7d2fe"),(118,190,"Projects","#99f6e4"),(420,40,"First job","#fde68a")]:
    art+=f'<circle cx="{x}" cy="{y}" r="17" fill="{c}" stroke="#0b3f3b" stroke-width="4"/>'
    art+=f'<rect x="{x+24}" y="{y-16}" width="{len(lab)*10+26}" height="30" rx="15" fill="rgba(11,63,59,.75)"/>'
    art+=t(x+37,y+5,lab,15,"#fff",600) if x<400 else ''
art+=f'<rect x="300" y="24" width="98" height="30" rx="15" fill="rgba(11,63,59,.75)"/>'+t(349,45,"First job",15,"#fff",600,"middle")
art+='</svg>'
art=art.replace('<rect x="444" y="24"','<rect x="9999" y="24"')
P.append(cover("Learning path &middot; Careers","The VLSI<br>Career Roadmap",
 "Where chip jobs are, which track suits you, what to learn first and how to build proof of your skills. A picture-first guide for students and career switchers.",
 "8 pages &middot; For students and freshers &middot; learnsilicon.com",art))

# ---- page 2: industry map ----
g=""
cols=[("Chip product companies","Decide what to build",["Phones, cars, servers","Define the chip"],TEAL,SOFT),
("Design teams","Turn the idea into a layout",["In-house or design services","RTL, verification, PD, DFT"],IND,INDS),
("Foundries","Manufacture the wafers",["Fabs: wafers, masks","Process engineers"],AMB,AMBS),
("OSAT","Assemble, package and test",["Outsourced assembly","and test"],ROSE,ROSES)]
for i,(a,b,ls,c,s) in enumerate(cols):
    x=i*258
    g+=box(x,30,230,190,s,c,16,2)+f'<circle cx="{x+34}" cy="{64}" r="18" fill="{c}"/>'+t(x+34,70,str(i+1),15,"#fff",800,"middle")
    g+=t(x+62,62,a.split(" ")[0] if i in(1,2) else "",1)
    g+=tl(x+62,60,[a] if len(a)<17 else [" ".join(a.split()[:2])," ".join(a.split()[2:])],15,c,800)
    g+=t(x+20,118,b,13,INK,600)
    g+=tl(x+20,148,ls,12.5,MUTED)
    if i<3: g+=arr(x+232,125,x+256,125,c[0] and "a",2.5)
g+=box(0,250,1010,120,"#f8f9fa",LINE,14)+t(24,282,"Supporting the whole chain",15,INK,700)
sup=[("EDA tool companies","software every designer uses",IND),("IP vendors","ready-made blocks: USB, PCIe, memory",TEAL),("Equipment and materials","the machines and chemicals in the fab",AMB)]
for i,(a,b,c) in enumerate(sup):
    x=24+i*330
    g+=box(x,300,14,50,c,"none",4)+t(x+26,320,a,14,c,700)+t(x+26,342,b,12.5,MUTED)
g+=box(0,395,1010,120,SOFT,"none",14)+t(24,428,"Where most chip design jobs in India sit",15,TEAL,700)
g+=tl(24,456,["Steps 2 (design teams) and the support companies: global chip companies' India design centres, design-services firms and EDA companies.","India is also building its first commercial fabs and OSAT plants, which is opening steps 3 and 4 as well."],13,INK,400,"start",1.6)
P.append(page(TITLE,2,N,'<span class="step">THE INDUSTRY MAP</span><h2>Who does what in the chip industry</h2><p class="sub">A chip passes through several kinds of company before it reaches a product. Knowing the map helps you see where your skills fit.</p><div class="grow">'+svg(1020,520,g)+'</div>'))

# ---- page 3: foundations ----
g=""
layers=[("Maths and circuit basics","KCL/KVL, RC circuits, Boolean algebra, number systems",TEAL2),
("Digital electronics","gates, flip-flops, counters, FSMs, timing basics",TEAL),
("CMOS and devices","MOSFET, inverter, power and delay",IND),
("Verilog / SystemVerilog","write and simulate real designs",AMB),
("Computer architecture","pipelines, caches, buses, a simple CPU",ROSE)]
base=470
for i,(a,b,c) in enumerate(layers):
    w=620-i*80; x=(620-w)/2; y=base-i*86
    g+=box(x,y-72,w,72,c,"none",12)+t(310,y-42,a,17,"#fff",800,"middle")+t(310,y-20,b,12.5,"#fff",500,"middle",extra='opacity=".92"')
g+=t(310,base+28,"Build from the bottom up. Each layer leans on the one below.",13,MUTED,600,"middle")
g+=box(680,30,330,260,"#f8f9fa",LINE,14)+t(700,62,"Everyday tools (every track)",15,INK,700)
tools=[("Linux command line","files, grep, editing"),("Scripting","Python and Tcl, sometimes Perl"),("Git","version control"),("A simulator","Icarus Verilog + GTKWave (free)")]
for i,(a,b) in enumerate(tools):
    y=95+i*48
    g+=box(700,y,30,30,TEAL,"none",8)+t(715,y+21,"&gt;_" if i==0 else ["","Py","git","~"][i],11,"#fff",700,"middle",True)+t(742,y+13,a,13.5,INK,700)+t(742,y+30,b,12,MUTED)
g+=box(680,310,330,205,AMBS,"none",14)+t(700,342,"Time needed",15,AMB,700)
g+=tl(700,370,["About 2 to 3 months of steady study","for a student who already knows","basic electronics."],13,INK)
g+=tl(700,440,["Don't wait until you know everything:","start writing Verilog in month 1."],13,TEAL,600)
P.append(page(TITLE,3,N,'<span class="step">STEP 1 &middot; FOUNDATIONS</span><h2>What everyone learns first</h2><p class="sub">Whichever track you choose later, these foundations are the same. Interviewers for every VLSI role test them.</p><div class="grow">'+svg(1020,530,g)+'</div>'))

# ---- page 4: tracks ----
g=""
tracks=[("RTL Design","Write the logic","Verilog/SV, FSMs, pipelines, CDC, low power","Icarus, Verilator, Yosys",TEAL,SOFT),
("Design Verification","Prove it works","SystemVerilog, UVM, assertions, coverage","Verilator, cocotb",IND,INDS),
("Physical Design","Turn it into layout","floorplan, placement, CTS, routing, STA","OpenROAD, OpenLane",SKY,SKYS),
("DFT","Make it testable","scan, ATPG, BIST, fault models","Fault (open-source DFT)",AMB,AMBS),
("Analog / Mixed-signal","Design the circuits","MOSFETs, amplifiers, ADC, PLL, layout","ngspice, Xschem, Magic",ROSE,ROSES)]
g+=box(395,0,230,56,INK,"none",28)+t(510,35,"Foundations",18,"#fff",800,"middle")
cw=192
for i,(a,b,sk,tl_,c,s) in enumerate(tracks):
    x=i*(cw+12); cx=x+cw/2
    g+=path(f"M510 58 C 510 100, {cx} 90, {cx} 128",["t","i","s","m","r"][i],2.5)
    g+=box(x,132,cw,385,s,c,16,2)
    g+=box(x,132,cw,58,c,"none",16)+box(x,170,cw,20,c,"none",0)
    g+=tl(cx,158 if len(a)<14 else 152,[a] if len(a)<14 else a.split(" / ") if "/" in a else [" ".join(a.split()[:1])," ".join(a.split()[1:])],16 if len(a)<14 else 14.5,"#fff",800,"middle",1.15)
    g+=t(x+16,222,"You will",11,MUTED,700)+t(x+16,242,b,14,INK,700)
    g+=t(x+16,280,"Key skills",11,MUTED,700)
    words=sk.split(", ")
    for k,wd in enumerate(words): g+=f'<circle cx="{x+20}" cy="{298+k*22}" r="3.5" fill="{c}"/>'+t(x+30,303+k*22,wd,12.5,INK)
    g+=t(x+16,420,"Practise free with",11,MUTED,700)
    g+=tl(x+16,440,tl_.split(", "),12.5,c,700)
P.append(page(TITLE,4,N,'<span class="step">STEP 2 &middot; PICK A TRACK</span><h2>Five main tracks in chip design</h2><p class="sub">Most jobs fall into one of these. You don&#39;t need to choose on day one: try a small project in two tracks and see which one you enjoy.</p><div class="grow">'+svg(1020,525,g)+'</div>'))

# ---- page 5: tracks on the flow ----
g=""
steps=["Spec","Arch","RTL","Verify","Synth","DFT","Floor","Place","CTS","Route","Signoff","Tapeout"]
X0=170; CW=70
for k,s in enumerate(steps):
    c=TEAL if k<5 else (IND if k<10 else AMB)
    g+=box(X0+k*CW+2,10,CW-4,40,c,"none",8)+t(X0+k*CW+CW/2,35,s,12,"#fff",700,"middle")
rows=[("RTL Design",1,4,TEAL),("Verification",2,3,IND),("DFT",4,5,AMB),("Physical Design",6,10,SKY),("STA / Signoff",8,10,"#7c3aed"),("Analog design",0,11,ROSE)]
for r,(a,s0,s1,c) in enumerate(rows):
    y=80+r*58
    g+=t(0,y+26,a,14.5,c,700)
    g+=f'<line x1="{X0}" y1="{y+20}" x2="{X0+12*CW}" y2="{y+20}" stroke="#eef0f2" stroke-width="22" stroke-linecap="round"/>'
    if a=="Analog design":
        g+=box(X0+s0*CW+6,y+9,(s1-s0+1)*CW-12,22,c,"none",11,extra='opacity=".25"')+t(X0+6*CW,y+25,"own flow: schematic, simulation, custom layout, then joins signoff",12,c,700,"middle")
    else: g+=box(X0+s0*CW+6,y+9,(s1-s0+1)*CW-12,22,c,"none",11,extra='opacity=".9"')
g+=box(0,440,1010,80,SOFT,"none",14)+tl(24,472,["Front-end roles (RTL, verification, DFT) work mostly with code and simulations. Back-end roles (physical design, STA)","work with layouts, timing reports and place-and-route tools. Both are in demand: pick the daily work you enjoy."],13,INK,400,"start",1.6)
P.append(page(TITLE,5,N,'<span class="step">WHERE EACH TRACK FITS</span><h2>Each role owns part of the chip flow</h2><p class="sub">This is the same 12-step flow as our RTL to GDSII learning path. Bars show the steps each role works on most.</p><div class="grow">'+svg(1020,525,g)+'</div>'))

# ---- page 6: 6 month plan ----
g=""
months=["Month 1","Month 2","Month 3","Month 4","Month 5","Month 6"]
X0=250; CW=128
for k,m in enumerate(months): g+=box(X0+k*CW+2,0,CW-4,34,"#f1f3f5","none",8)+t(X0+k*CW+CW/2,22,m,13,INK,700,"middle")
tasks=[("Digital electronics refresh",0,1,TEAL2),("Verilog basics + simulator",0,2,TEAL),("CMOS and STA basics",1,3,IND),("Linux, Python, Tcl",1,4,SKY),("Choose a track, go deep",3,5,AMB),("Project 1: UART or FIFO",2,3,ROSE),("Project 2: track project",4,5,ROSE),("Resume, GitHub, interviews",4,5,"#7c3aed")]
for r,(a,s0,s1,c) in enumerate(tasks):
    y=52+r*46
    g+=t(0,y+22,a,14,INK,600)
    for k in range(6): g+=f'<line x1="{X0+k*CW}" y1="{y}" x2="{X0+k*CW}" y2="{y+36}" stroke="#eef0f2"/>'
    g+=box(X0+s0*CW+4,y+6,(s1-s0+1)*CW-8,26,c,"none",13,extra='opacity=".9"')
y=52+8*46+10
g+=box(0,y,1010,520-y,AMBS,"none",14)+t(24,y+30,"About 10 to 12 hours a week.",14,AMB,700)+t(250,y+30,"Working students can stretch this to 9 months. Consistency beats speed.",13,INK)
g+=t(24,y+58,"Rule of thumb:",13,INK,700)+t(140,y+58,"for every hour of reading, spend an hour writing code or running a simulation.",13,INK)
P.append(page(TITLE,6,N,'<span class="step">STEP 3 &middot; A SIX-MONTH PLAN</span><h2>From basics to job-ready in six months</h2><p class="sub">A realistic plan for a final-year student or a fresher. Bars overlap on purpose: you learn faster when theory and projects run side by side.</p><div class="grow">'+svg(1020,525,g)+'</div>'))

# ---- page 7: project ladder ----
g=""
lv=[("1","Counter, mux, shift register","Learn the simulator",TEAL2),("2","Traffic light FSM, debouncer","State machines",TEAL),("3","UART transmitter and receiver","A real protocol",IND),("4","Synchronous and async FIFO","Clock domain crossing",SKY),("5","Simple RISC-V CPU core","Pipelines and testing",AMB),("6","Take a design through OpenLane","RTL to GDSII yourself",ROSE)]
for i,(n,a,b,c) in enumerate(lv):
    x=i*165; h=80+i*62; y=480-h
    g+=box(x,y,158,h,c,"none",10)+t(x+18,y+24,"LEVEL",10,"#fff",700,extra='opacity=".85"')+t(x+18,y+58,n,30,"#fff",800)
    words=a.split(); lines=[];cur=""
    for wd in words:
        if len(cur+" "+wd)>18: lines.append(cur.strip()); cur=wd
        else: cur+=" "+wd
    lines.append(cur.strip())
    g+=tl(x+14,y-50-14*(len(lines)-1),lines,13.5,INK,700)
    g+=t(x+14,y-12,b,12,c,700)
g+=t(0,515,"For analog: inverter in ngspice, current mirror, two-stage op-amp, bandgap reference, then layout in Magic.",13,ROSE,600)
P.append(page(TITLE,7,N,'<span class="step">STEP 4 &middot; BUILD PROOF</span><h2>The project ladder</h2><p class="sub">Interviewers trust projects they can see. Put each one on GitHub with a README, a testbench and a waveform screenshot. Climb one level at a time.</p><div class="grow">'+svg(1000,525,g)+'</div>'))

# ---- page 8: interview checklist ----
qs=[("Every track",TEAL,["Setup and hold time, with a numeric example","Blocking vs non-blocking assignments","Draw an FSM for a sequence detector","Metastability and the two-flop synchronizer","CMOS inverter: VTC and power"]),
("RTL / Verification",IND,["FIFO depth calculation","Clock gating and low-power basics","UVM components and phases","Write an assertion for a handshake","Functional vs code coverage"]),
("Physical Design / STA",SKY,["Steps of the PnR flow, in order","Fix a setup violation, then a hold one","Clock skew and useful skew","OCV, corners and derating","Crosstalk and IR drop"]),
("Analog",ROSE,["MOSFET regions and square law","Current mirror and its errors","Gain and bandwidth of a common source stage","Op-amp compensation and phase margin","Bandgap and LDO basics"])]
body='<span class="step">STEP 5 &middot; INTERVIEWS</span><h2>Interview checklist</h2><p class="sub">Topics that come up again and again. Tick them off as you can explain each one on a whiteboard without notes.</p><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:5mm">'
for a,c,items in qs:
    body+=f'<div style="border:1.5px solid {c};border-radius:12px;overflow:hidden"><div style="background:{c};color:#fff;font-weight:800;padding:3mm 4mm;font-size:11.5pt">{a}</div><div style="padding:3mm 4mm">'
    for it in items: body+=f'<div style="display:flex;gap:2.5mm;align-items:flex-start;margin:2.2mm 0;font-size:10.2pt;line-height:1.35"><span style="flex:none;width:4mm;height:4mm;border:1.6px solid {c};border-radius:1mm;margin-top:.6mm"></span>{it}</div>'
    body+='</div></div>'
steps4=[("1","Draw it","Sketch the circuit or waveform first"),("2","Explain why","Not just what happens, but the reason"),("3","Put a number on it","e.g. slack = 0.2 ns, gain = 40 dB"),("4","Name a trade-off","Area vs speed, power vs noise")]
body+='</div><div style="margin-top:6mm;font-weight:800;font-size:12pt">How to answer any technical question</div><div style="display:grid;grid-template-columns:repeat(4,1fr);gap:5mm;margin-top:3mm">'
for n,a,b in steps4: body+=f'<div style="display:flex;gap:3mm;align-items:center;background:#f8f9fa;border-radius:10px;padding:3mm 4mm"><span style="flex:none;width:9mm;height:9mm;border-radius:50%;background:#0f766e;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center">{n}</span><span><b style="font-size:10.5pt">{a}</b><br><span style="font-size:9.5pt;color:#5f6670">{b}</span></span></div>'
body+='</div><div class="note" style="margin-top:6mm;background:#e6f4f2;border-radius:10px;padding:4mm 5mm"><b>Free on LearnSilicon:</b> articles on setup and hold, blocking vs non-blocking, clock domain crossing, the CMOS inverter, bandgap references and LDOs, plus the Verilog Fundamentals course.</div>'
P.append(page(TITLE,8,N,body))

render(doc(P),"vlsi-career-roadmap","/home/user/learnsilicon/assets/learning-paths")
