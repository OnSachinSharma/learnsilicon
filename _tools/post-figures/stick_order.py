"""python3 stick_order.py : tries every gate order of a CMOS gate and counts the breaks in its two diffusion strips.
A break is needed when two neighbouring transistors share no net. Parts in series may be swapped. Used in the stick diagram article."""
from itertools import permutations
def series(*b):
    return ('s',b)
def par(*b): return ('p',b)
def dual(n): return n if isinstance(n,str) else ('p' if n[0]=='s' else 's', tuple(dual(x) for x in n[1]))
def edges(net):
    E=[];c=[0]
    def go(n,a,b):
        if isinstance(n,str): E.append((n,a,b));return
        if n[0]=='p':
            for x in n[1]: go(x,a,b)
        else:
            p=a
            for i,x in enumerate(n[1]):
                q=b if i==len(n[1])-1 else (c.__setitem__(0,c[0]+1) or 'x%d'%c[0])
                go(x,p,q);p=q
    go(net,'R','Y');return {g:(a,b) for g,a,b in E}
def breaks(order,E):
    st={None:0}; prev=None
    # dp over right-hand node
    best={}
    for i,g in enumerate(order):
        a,b=E[g];new={}
        for l,r in((a,b),(b,a)):
            new[r]=min(new.get(r,9),0 if i==0 else min(v+(k!=l) for k,v in best.items()))
        best=new
    return min(best.values())
from itertools import product
def variants(n):
    "parts in series may be stacked in any order: same logic"
    if isinstance(n,str): return [n]
    subs=[list(x) for x in product(*[variants(x) for x in n[1]])]
    return [(n[0],tuple(q)) for s in subs for q in (permutations(s) if n[0]=='s' else [s])]
def least(o,n): return min(breaks(o,edges(v)) for v in variants(n))
T={"NAND2":series('A','B'),"AOI21 (AB+C)'":par(series('A','B'),'C'),"(AB+CD)'":par(series('A','B'),series('C','D')),"(A(B+C)+DE)'":par(series('A',par('B','C')),series('D','E')),"XOR-like (AB+CD+E)'":par(series('A','B'),series('C','D'),'E')}
for n,net in T.items():
    D=dual(net); g=sorted(edges(net)); h={}
    for o in permutations(g):
        b=least(o,net)+least(o,D); h.setdefault(b,[]).append(''.join(o))
    print(n,{k:len(v) for k,v in sorted(h.items())},'best',h[min(h)][:10],'| ABC.. ',least(g,net),least(g,D))
n=T["(A(B+C)+DE)'"]
for o in("CBADE","CBDEA","BCADE","ABCDE"): print(o,least(o,n),least(o,dual(n)))
n=T["(AB+CD)'"]
for o in("ABCD","ACBD","ABDC"): print(o,least(o,n),least(o,dual(n)))
