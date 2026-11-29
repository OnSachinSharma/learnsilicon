import sys; sys.path.insert(0,"/tmp/lp")
from common import *
TITLE="VLSI Tools: Which Tool for Which Job"
N=8
P=[]

# cover art: toolbox grid of tool tiles
art='<svg viewBox="0 0 500 560" xmlns="http://www.w3.org/2000/svg">'
tiles=[("SIM","#99f6e4"),("LINT","#fff"),("CDC","#fde68a"),("SYN","#fff"),("LEC","#c7d2fe"),("DFT","#fff"),("P&amp;R","#99f6e4"),("STA","#fde68a"),("IR","#fff"),("DRC","#c7d2fe"),("LVS","#fff"),("PEX","#99f6e4"),("SPICE","#fff"),("SCH","#fde68a"),("LAY","#fff")]
for i,(n,c) in enumerate(tiles):
    x=20+(i%3)*160; y=40+(i//3)*100
    art+=f'<rect x="{x}" y="{y}" width="140" height="80" rx="16" fill="rgba(255,255,255,.12)" stroke="rgba(255,255,255,.45)" stroke-width="2"/>'
    art+=f'<circle cx="{x+30}" cy="{y+40}" r="12" fill="{c}"/>'+t(x+52,y+47,n,20,"#fff",800)
art+='</svg>'
P.append(cover("Learning path &middot; VLSI","VLSI Tools:<br>Which Tool<br>for Which Job",
 "Every EDA tool a chip team uses, grouped by the question it answers, with the industry name and a free tool you can practise on today.",
 "8 pages &middot; Beginner friendly &middot; learnsilicon.com",art))

# page 2: tool map on flow
g=""
steps=[("Spec &amp; RTL","Editor, Lint",TEAL),("Verification","Simulator, Formal",TEAL),("Synthesis","Synthesis, LEC",TEAL),("DFT","Scan, ATPG",IND),("Physical design","Place &amp; route",IND),("Extraction","RC extraction",AMB),("Timing","STA",AMB),("Power","IR / EM",AMB),("Physical checks","DRC, LVS",AMB)]
W=104
for i,(a,b,c) in enumerate(steps):
    x=i*(W+9)
    g+=box(x,40,W,64,c,"none",10)+t(x+W/2,77,a,11.5 if len(a)>12 else 13,"#fff",800,"middle")
    if i<len(steps)-1: g+=arr(x+W+1,72,x+W+8,72,"g",1.5)
    g+=box(x,116,W,40,"#f8f9fa",LINE,8,1)+t(x+W/2,141,b,11,INK,600,"middle")
g+=t(0,25,"Digital flow",14,INK,700)
rows=[("Commercial",["VCS / Xcelium / Questa","Design Compiler / Genus","Tessent / TestMAX / Modus","Innovus / Fusion Compiler","StarRC / Quantus","PrimeTime / Tempus","RedHawk-SC / Voltus","Calibre / Pegasus / ICV"],"#475569","#f1f5f9"),
("Free / open",["Icarus, Verilator","Yosys","Fault","OpenROAD","OpenRCX","OpenSTA","OpenROAD PSM","Magic, KLayout, Netgen"],TEAL,SOFT)]
heads=["Simulation","Synthesis","DFT","Place &amp; route","Extraction","Timing (STA)","Power integrity","DRC / LVS"]
y0=200
g+=t(0,y0-12,"Who makes what",14,INK,700)
cw=110
for k,h in enumerate(heads): g+=t(140+k*cw+cw/2-4,y0+14,h,11.5,MUTED,700,"middle")
for r,(lab,items,c,s) in enumerate(rows):
    y=y0+28+r*78
    g+=box(0,y,130,66,c,"none",10)+t(65,y+38,lab,14,"#fff",800,"middle")
    for k,it in enumerate(items):
        x=140+k*cw
        g+=box(x,y,cw-8,66,s,"none",8)
        parts=it.split(" / ") if "/" in it else it.split(", ")
        g+=tl(x+(cw-8)/2,y+37-7*(len(parts)-1),parts,10.5,c,700,"middle",1.3)
y=y0+200
g+=box(0,y,1030,95,AMBS,"none",14)+t(20,y+30,"Remember",14,AMB,700)
g+=tl(20,y+55,["Tools change every few years; the questions they answer do not. Learn what each tool checks and why,","then any tool becomes a matter of learning its commands. Most of them are driven by Tcl scripts."],13,INK,400,"start",1.5)
P.append(page(TITLE,2,N,'<span class="step">THE TOOL MAP</span><h2>One tool family for every step</h2><p class="sub">A chip goes through a chain of specialised EDA (Electronic Design Automation) tools. The top row is the flow; below it, the commercial tools used in industry and the free tools you can learn on.</p><div class="grow">'+svg(1030,500,g)+'</div>'))

# helper for card pages
def cards(items,cols):
    h=f'<div class="tg" style="grid-template-columns:repeat({cols},1fr);flex:1;grid-auto-rows:1fr;margin-bottom:6mm">'
    for name,col,q,does,ind,free in items:
        h+=f'<div class="tc" style="border-top:4px solid {col}"><h4 style="color:{col}">{name}</h4><p class="q">&ldquo;{q}&rdquo;</p><div>{does}</div><div class="lbl">Industry</div><div class="chips">'+''.join(f'<span class="chip">{x}</span>' for x in ind)+'</div><div class="lbl">Free to practise</div><div class="chips">'+''.join(f'<span class="chip free">{x}</span>' for x in free)+'</div></div>'
    return h+'</div>'

fe=[("Simulator",TEAL,"Does my design behave correctly?","Runs your RTL and testbench and shows waveforms of every signal over time.",["VCS","Xcelium","Questa"],["Icarus Verilog","Verilator","GTKWave"]),
("Waveform / debug",TEAL,"Why did this signal go wrong?","Lets you trace a bad value back through the logic and the source code.",["Verdi","SimVision"],["GTKWave","Surfer"]),
("Lint",IND,"Is my RTL written safely?","Reads code without simulating and flags risky style: latches, width mismatches, multiple drivers.",["SpyGlass Lint","Questa Lint"],["Verilator --lint-only","Verible"]),
("CDC checker",IND,"Are signals crossing clocks safely?","Finds every place data moves between clock domains and checks that it is synchronised.",["SpyGlass CDC","Questa CDC"],["(learn by hand first)"]),
("Formal verification",AMB,"Is this property true for every input?","Proves assertions mathematically instead of trying random tests.",["JasperGold","VC Formal","Questa Formal"],["SymbiYosys"]),
("Verification frameworks",AMB,"How do I build a reusable testbench?","Libraries for structured tests: stimulus, checking, coverage.",["UVM (SystemVerilog)"],["cocotb (Python)","UVM on Verilator"])]
P.append(page(TITLE,3,N,'<span class="step">FRONT-END TOOLS</span><h2>Tools that check your logic</h2><p class="sub">Front-end engineers spend their day in these tools. Each card starts with the question the tool answers.</p>'+cards(fe,3)))

impl=[("Logic synthesis",TEAL,"What gates implement my RTL?","Converts RTL into a netlist of library cells that meets timing, area and power targets.",["Design Compiler","Fusion Compiler","Genus"],["Yosys"]),
("Equivalence check (LEC)",TEAL,"Is the netlist still the same logic?","Formally compares RTL with the synthesised netlist, and netlist with netlist after every change.",["Formality","Conformal LEC"],["Yosys eqy"]),
("DFT and ATPG",IND,"Can every chip be tested after manufacture?","Inserts scan chains and generates test patterns that detect manufacturing faults.",["Tessent","TestMAX","Modus"],["Fault"]),
("Place and route",IND,"Where does every cell and wire go?","Floorplan, placement, clock tree and routing in one tool, with timing optimisation throughout.",["Innovus","Fusion Compiler","IC Compiler II"],["OpenROAD","OpenLane flow"]),
("Floorplan / power planning",SKY,"Is the power grid strong enough?","Builds rings and stripes; early IR-drop estimates guide how dense they must be.",["Innovus","Fusion Compiler"],["OpenROAD (pdngen)"]),
("Flow scripting",SKY,"How do I run all this repeatably?","Every tool above is driven by Tcl scripts and Makefiles, usually wrapped in Python.",["Tcl","Python","Make"],["Same: all free"])]
P.append(page(TITLE,4,N,'<span class="step">IMPLEMENTATION TOOLS</span><h2>Tools that build the chip</h2><p class="sub">These tools turn verified RTL into a placed and routed layout. Physical design and DFT engineers use them every day.</p>'+cards(impl,3)))

so=[("Parasitic extraction",TEAL,"How much R and C do the real wires add?","Reads the layout and writes a SPEF file of wire resistance and capacitance for timing and power tools.",["StarRC","Quantus","Calibre xRC"],["OpenRCX","Magic ext"]),
("Static timing analysis",TEAL,"Does every path meet setup and hold?","Checks every timing path at every corner without simulation; the final word on timing.",["PrimeTime","Tempus"],["OpenSTA"]),
("Power and IR / EM",IND,"Does every cell get enough voltage?","Computes power, voltage drop across the grid and current density in each wire.",["RedHawk-SC","Voltus","PrimePower"],["OpenROAD PSM"]),
("DRC",AMB,"Does the layout obey foundry rules?","Checks widths, spacings, enclosures and densities against the foundry rule deck.",["Calibre","Pegasus","IC Validator"],["Magic","KLayout"]),
("LVS",AMB,"Does the layout match the netlist?","Extracts devices and nets from the layout and compares them with the schematic or netlist.",["Calibre","Pegasus","IC Validator"],["Netgen","KLayout LVS"]),
("Gate-level simulation",ROSE,"Does the final netlist still work with real delays?","Simulates the netlist with SDF delays to catch reset and timing issues STA cannot.",["VCS","Xcelium","Questa"],["Icarus Verilog"])]
P.append(page(TITLE,5,N,'<span class="step">SIGNOFF TOOLS</span><h2>Tools that say &ldquo;yes, it can be made&rdquo;</h2><p class="sub">Signoff tools are the most trusted in the flow: foundries and managers rely on their reports before tapeout.</p>'+cards(so,3)))

an=[("Schematic capture",ROSE,"How are my transistors connected?","Draw the circuit with transistor sizes, then netlist it for simulation.",["Virtuoso Schematic","Custom Compiler"],["Xschem"]),
("SPICE simulator",ROSE,"What are the voltages, gain and noise?","Solves the circuit equations: DC, AC, transient, noise and stability.",["Spectre","HSPICE","PrimeSim","Eldo / AFS"],["ngspice","Xyce"]),
("Waveform viewer",IND,"What does the response look like?","Plots Bode curves, transients and measures specs such as phase margin.",["ViVA","WaveView"],["ngspice plots","Xschem graphs"]),
("Custom layout editor",IND,"How do I draw the transistors?","Draw every layer by hand with matching, guard rings and symmetry.",["Virtuoso Layout","Custom Compiler"],["Magic","KLayout"]),
("Analog checks",AMB,"Is the layout right, and how did it change performance?","DRC, LVS and extraction, then post-layout simulation with parasitics.",["Calibre","Pegasus","Quantus"],["Magic","Netgen","KLayout"]),
("Process design kit (PDK)",AMB,"What devices and rules does this process have?","Foundry files: device models, rule decks, layers, standard cells.",["Foundry PDKs (under NDA)"],["SKY130","GF180MCU","IHP SG13G2"])]
P.append(page(TITLE,6,N,'<span class="step">ANALOG AND CUSTOM TOOLS</span><h2>Tools for transistor-level design</h2><p class="sub">Analog designers work at the transistor level, so their tools are different from the digital flow. Open PDKs now let anyone design real analog circuits for free.</p>'+cards(an,3)))

# page 7: vendors + open-source ecosystem (svg)
g=""
vend=[("Synopsys",IND,["VCS, Verdi","Design Compiler, Fusion Compiler","PrimeTime, StarRC","IC Validator, HSPICE"]),
("Cadence",TEAL,["Xcelium, JasperGold","Genus, Innovus","Tempus, Voltus, Quantus","Virtuoso, Spectre, Pegasus"]),
("Siemens EDA",AMB,["Questa","Tessent (DFT)","Calibre (DRC/LVS)","Solido, AFS"])]
for i,(n,c,ls) in enumerate(vend):
    x=i*340
    g+=box(x,20,320,210,"#fff",c,14,2)+box(x,20,320,48,c,"none",14)+box(x,50,320,18,c,"none",0)+t(x+20,52,n,18,"#fff",800)
    for k,l in enumerate(ls): g+=f'<circle cx="{x+26}" cy="{98+k*34}" r="4" fill="{c}"/>'+t(x+40,103+k*34,l,13.5,INK)
g+=t(0,272,"The open-source chip stack",15,INK,700)
stack=[("Open PDKs","SKY130, GF180MCU, IHP SG13G2: real processes, free to use",AMB),("Tools","Yosys, OpenROAD, OpenSTA, Magic, KLayout, Netgen, ngspice, Xschem",IND),("Flows","OpenLane and similar flows run RTL to GDSII with one command",TEAL),("You","Design, simulate, lay out and even tape out on shuttle programmes",ROSE)]
for i,(a,b,c) in enumerate(stack):
    y=290+(3-i)*55; w=1030-i*60; x=i*30
    g+=box(x,y,w,48,c,"none",10,extra='opacity=".92"')+t(x+18,y+30,a,15,"#fff",800)+t(x+150,y+30,b,13,"#fff",500)
P.append(page(TITLE,7,N,'<span class="step">THE ECOSYSTEM</span><h2>Three big vendors, one open stack</h2><p class="sub">Most industry flows mix tools from three large EDA companies. Alongside them, an open-source stack now covers the whole flow for learning and small designs.</p><div class="grow">'+svg(1030,520,g)+'</div>'))

# page 8: what to learn first + script
tr=[("RTL Design",TEAL,["Icarus Verilog + GTKWave","Verilator (lint and fast sim)","Yosys (see your logic as gates)"]),
("Verification",IND,["Icarus or Verilator","cocotb, then UVM concepts","SymbiYosys for assertions"]),
("Physical Design",SKY,["OpenLane end to end","OpenROAD step by step","OpenSTA timing reports"]),
("Analog",ROSE,["Xschem + ngspice","Magic or KLayout layout","Netgen LVS on SKY130"])]
body='<span class="step">WHERE TO START</span><h2>Which tools to learn first</h2><p class="sub">All free, all run on Linux (or WSL on Windows). Learn them in this order for your track.</p><div class="tg" style="grid-template-columns:repeat(4,1fr)">'
for n,c,ls in tr:
    body+=f'<div class="tc" style="border-top:4px solid {c}"><h4 style="color:{c}">{n}</h4>'+''.join(f'<div style="display:flex;gap:2mm;margin:1.6mm 0"><span style="flex:none;width:5mm;height:5mm;border-radius:50%;background:{c};color:#fff;font-size:7.5pt;font-weight:800;display:flex;align-items:center;justify-content:center">{k+1}</span>{l}</div>' for k,l in enumerate(ls))+'</div>'
body+='</div><div style="display:grid;grid-template-columns:1.1fr 1fr;gap:6mm;margin-top:6mm"><div style="background:#0d1117;border-radius:10px;padding:4mm 5mm;color:#e6edf3;font-family:JetBrains Mono,monospace;font-size:9.4pt;line-height:1.6;white-space:pre"><span style="color:#8b949e"># sta.tcl : a first timing check with OpenSTA</span>\n<span style="color:#ff7b72">read_liberty</span> cells.lib\n<span style="color:#ff7b72">read_verilog</span> netlist.v\n<span style="color:#ff7b72">link_design</span>  top\n<span style="color:#ff7b72">read_sdc</span>     top.sdc\n<span style="color:#ff7b72">report_checks</span> -path_delay max   <span style="color:#8b949e"># setup</span>\n<span style="color:#ff7b72">report_checks</span> -path_delay min   <span style="color:#8b949e"># hold</span></div>'
body+='<div class="note" style="background:#e6f4f2;border-radius:10px;padding:4mm 5mm"><b>Why Tcl matters:</b> PrimeTime, Innovus, Genus, Calibre and OpenROAD are all driven by Tcl commands like the ones on the left. The command names differ between tools, but the pattern is the same: read the library, read the design, read the constraints, then report. Learn it once on free tools and it carries over.</div></div>'
lx=[("grep","find text in huge logs"),("sed / awk","edit and pull columns from reports"),("find","locate files in a project tree"),("vim or emacs","edit on remote servers"),("make","run a flow step by step"),("git","track scripts and RTL"),("ssh","work on the compute farm"),("tmux / screen","keep long runs alive")]
body+='<div style="margin-top:6mm;font-weight:800;font-size:12pt">Linux commands you will use every day, in every track</div><div class="tg" style="grid-template-columns:repeat(4,1fr);margin-top:3mm;gap:3mm">'+''.join(f'<div style="background:#f8f9fa;border-radius:8px;padding:2.6mm 3.5mm;font-size:9.6pt"><span class="mono" style="color:#0f766e;font-weight:700">{a}</span><br><span style="color:#5f6670">{b}</span></div>' for a,b in lx)+'</div>'
P.append(page(TITLE,8,N,body))

render(doc(P),"vlsi-tools","/home/user/learnsilicon/assets/learning-paths")
