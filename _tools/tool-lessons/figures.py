import html
import os
OUT=os.path.join(os.path.dirname(__file__),'../../assets/tools/')  # run: python3 figures.py
INK='#1c1f23';MUT='#5f6670';TEAL='#0f766e';TS='#e6f4f2';OR='#d97706';OS='#fff8eb';GR='#e7e8ea';RED='#b42318';RS='#fdecea'
class S:
    def __init__(s,w,h,alt):s.w,s.h=w,h;s.o=[f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" font-family="Inter,Segoe UI,Roboto,Arial,sans-serif"><title>{html.escape(alt)}</title><defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{MUT}"/></marker></defs><rect width="{w}" height="{h}" rx="14" fill="#fff" stroke="{GR}"/>']
    def t(s,x,y,t,z=15,c=INK,a='middle',b=400,m=False):
        f=' font-family="Menlo,Consolas,monospace"' if m else ''
        s.o.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{c}" text-anchor="{a}" font-weight="{b}"{f} xml:space="preserve">{html.escape(t)}</text>')
    def b(s,x,y,w,h,l,sub=None,k='t',m=False,z=15):
        f,st={'t':(TS,TEAL),'o':(OS,OR),'g':('#f5f6f7','#c3c8ce'),'r':(RS,RED)}[k]
        s.o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{f}" stroke="{st}" stroke-width="1.5"/>')
        L=[l] if isinstance(l,str) else l;su=[] if sub is None else [sub] if isinstance(sub,str) else sub
        n=len(L)*19+len(su)*17;y0=y+(h-n)/2+14
        for q in L:s.t(x+w/2,y0,q,z,b=600,m=m);y0+=19
        for q in su:s.t(x+w/2,y0,q,12.5,MUT);y0+=17
    def l(s,*p,d=False,ar=True,c=MUT):
        s.o.append(f'<polyline points="{" ".join(f"{x},{y}" for x,y in p)}" fill="none" stroke="{c}" stroke-width="1.7"{" stroke-dasharray=\"5 4\"" if d else ""}{" marker-end=\"url(#a)\"" if ar else ""}/>')
    def c(s,x,y,r=11,k='t'):
        f,st={'t':(TS,TEAL),'o':(OS,OR),'r':(RS,RED)}[k];s.o.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" stroke="{st}" stroke-width="2.200"/>')
    def save(s,n):open(OUT+n+'.svg','w').write('\n'.join(s.o)+'\n</svg>\n')

# overview
f=S(760,400,'Which tool to use at each stage of chip work')
f.t(380,34,'Follow your work from left to right',17,b=600)
cols=[('Run the tools',['Linux','Tcl'],'start jobs, read logs'),('Keep it safe',['Git'],'record every version'),('Automate circuits',['SKILL','OCEAN'],'edit and simulate'),('Work out results',['Python','MATLAB'],'reports and curves'),('Show results',['Origin','Inkscape','draw.io'],'graphs and drawings')]
for i,(h,bs,su) in enumerate(cols):
    x=16+i*148;f.t(x+68,78,h,14,b=600);f.t(x+68,97,su,11.5,MUT)
    for j,q in enumerate(bs):f.b(x+8,116+j*62,120,48,q,k='o' if i==2 else 't')
    if i<4:f.l((x+131,140),(x+153,140))
f.b(24,322,712,54,'One practice pack runs through all ten lessons',['a small multiply-accumulate block and a CMOS inverter'],k='g')
f.save('overview')

f=S(760,250,'A pipeline turns 1008 log lines into three real messages')
xs=[('synth log','1008 lines','g'),('grep','234 warnings','t'),('sort','same lines grouped','t'),('uniq -c','26 different lines','t'),('you','3 kinds to read','o')]
for i,(a,b,k) in enumerate(xs):
    x=18+i*148;f.b(x,86,124,72,a,b,k,m=k=='t')
    if i<4:f.l((x+125,122),(x+147,122));f.t(x+136,112,'|',18,OR,b=700,m=True)
f.t(380,42,'Each command reads what the one before it printed',16,b=600)
f.t(380,206,"The | sign is the pipe. It joins one command's output to the next command's input.",13.5,MUT)
f.save('linux-pipeline')

f=S(760,300,'Git history of the mac8 block')
f.t(28,38,'Every circle is a saved version (a commit)',16,a='start',b=600)
f.l((90,190),(640,190),ar=False,c=TEAL);f.l((120,190),(190,112),(290,112),(360,190),ar=False,c=OR)
for x,y,k,a,b,dy in [(110,190,'t','first version','6 paths fail',34),(240,112,'o','add a register','on branch "pipeline"',-32),(360,190,'t','merge','timing met, tagged',34),(490,190,'r','"tidy" edit','breaks the block',34),(620,190,'t','revert','works again',34)]:
    f.c(x,y,12,k);f.t(x,y+dy,a,14,b=600);f.t(x,y+dy+(18 if dy>0 else -18) if dy>0 else y+dy+16,b,12.5,MUT)
f.t(690,195,'main',14,TEAL,b=600);f.t(380,276,'Nothing is lost: the broken version stays in the history, and the fix sits on top of it.',13.5,MUT)
f.save('git-history')

f=S(760,330,'How Tcl reads a line')
f.t(380,36,'Tcl reads every line the same way: first word is the command, the rest are its inputs',15,b=600)
f.b(40,62,680,50,'set half [expr {$period / 2}]',k='g',m=True,z=18)
for x,a,b,c in [(40,'$name','use the value','$period  becomes  3.3'),(275,'[ ... ]','run this first, use the answer','[expr ...]  becomes  1.65'),(510,'{ ... }','leave it alone','passed on exactly as typed')]:
    f.b(x,140,210,80,a,[b],m=True,k='t',z=18);f.t(x+105,246,c,12.5,MUT)
f.b(40,268,680,42,'Double quotes group words like braces do, but $ and [ ] still work inside them',k='o',z=13.5)
f.save('tcl-reading')

f=S(760,270,'What the comparison script does')
f.t(380,36,'Read, store, summarise, decide',16,b=600)
f.b(20,64,150,56,'run 1 report','1792 lines','g');f.b(20,146,150,56,'run 2 report','2319 lines','g')
f.b(222,96,160,74,'dictionary',['endpoint : slack','one per report']);f.b(434,96,140,74,'compare',['worst slack, total,','what changed'])
f.b(626,64,116,56,'exit 0','timing met');f.b(626,146,116,56,'exit 1','still failing','r')
f.l((171,92),(220,120));f.l((171,174),(220,146));f.l((383,133),(432,133));f.l((575,120),(624,94));f.l((575,146),(624,172))
f.t(380,244,'The exit number lets a flow stop by itself when timing breaks.',13.5,MUT)
f.save('python-flow')

f=S(760,330,'The design database seen from SKILL')
f.t(380,36,'A cellview is a box of lists. The ~> arrow opens the box.',16,b=600)
f.b(290,60,180,54,'cv','the open cellview',m=True)
for x,a,b in [(40,'cv~>instances','every placed cell'),(290,'cv~>shapes','every drawn shape'),(540,'cv~>terminals','every pin')]:
    f.b(x,152,180,54,a,b,m=True,z=14);f.l((380,115),(x+90,150))
for x,a,b in [(20,'inst~>cellName','"nmos"'),(200,'inst~>name','"M1"')]:
    f.b(x,246,165,54,a,b,'o',m=True,z=13.5);f.l((130,207),(x+82,244))
f.t(560,270,'~>?  lists every name you can ask for',14,INK,m=True);f.t(560,292,'~>?? lists the names with their values',14,INK,m=True)
f.save('skill-database')

f=S(760,400,'Flow chart of an OCEAN script')
B=[(40,'Set up','simulator, design, models'),(116,'Choose the analysis','DC sweep of the input'),(192,'Set one value','desVar WP'),(268,'run()','wait for the simulator')]
for y,a,b in B:f.b(60,y,250,54,a,b,m=a=='run()')
f.l((185,95),(185,114));f.l((185,171),(185,190));f.l((185,247),(185,266))
f.b(420,268,270,54,'Measure','cross() finds the threshold');f.l((311,295),(418,295))
f.b(420,192,270,54,'Write one line','fprintf to a CSV file');f.l((555,267),(555,248))
f.b(455,100,200,54,'More widths?',k='o');f.l((555,191),(555,156));f.l((454,127),(370,127),(370,219),(312,219));f.t(398,118,'yes',13,OR,b=600)
f.b(455,34,200,40,'Close the file',k='g');f.l((555,99),(555,76));f.t(574,92,'no',13,OR,b=600)
f.t(380,366,'The loop changes one number and repeats the same steps.',13.5,MUT)
f.save('ocean-loop')

f=S(760,300,'From a CSV file to a saved graph in Origin')
f.t(380,36,'Set it up once, then reuse it',16,b=600)
for i,(a,b) in enumerate([('Worksheet','CSV file in columns'),('Graph','lines, axes, legend'),('Page size','3.5 in wide'),('Export','PDF for the paper')]):
    x=24+i*184;f.b(x,68,158,66,a,b)
    if i<3:f.l((x+159,101),(x+182,101))
f.b(208,190,344,56,'Save as a template (.otpu)','fonts, line widths and axis style are kept','o')
f.l((287,136),(320,188));f.l((552,218),(655,218),(655,136),d=True);f.t(664,190,'next figure',12.5,MUT,a='start');f.t(380,280,'New data plus the same template gives a matching figure.',13.5,MUT)
f.save('origin-flow')
