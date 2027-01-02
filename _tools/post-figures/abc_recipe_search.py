"""Random and evolutionary search over ABC recipes (AI in VLSI design article). About a minute on 4 cores.
First save the module below as alu.v and run:
  yosys -q -p "read_verilog alu.v; synth -flatten -top alu; aigmap; write_blif alu.blif"

module alu(input [15:0]a,b,input [2:0]op,output reg [15:0]y,output z);
always @* case(op) 0:y=a+b;1:y=a-b;2:y=a&b;3:y=a|b;4:y=a^b;5:y=a<<b[3:0];6:y=a>>b[3:0];7:y=($signed(a)<$signed(b));endcase
assign z=~|y; endmodule
"""
import subprocess,random,re,sys,json
from concurrent.futures import ThreadPoolExecutor as E
C=["balance","rewrite","rewrite -z","refactor","refactor -z","resub -K 8","resub -K 12 -N 2"]
import os; A="yosys-abc"
def ev(r):
    t=subprocess.run([A,"-c","read_blif alu.blif; strash; "+"; ".join(r)+"; print_stats"],capture_output=True,text=True).stdout
    m=re.findall(r"and\s*=\s*(\d+)\s+lev\s*=\s*(\d+)",t)[-1]; return int(m[0]),int(m[1])
def evs(L):
    with E(4) as x: return list(x.map(ev,L))
K=12; cost=lambda s:s[0]*s[1]
R2=["balance","rewrite","refactor","balance","rewrite","rewrite -z","balance","refactor -z","rewrite -z","balance"]
if __name__=="__main__":
    print("raw",ev(["balance"]),"resyn2",ev(R2),"twice",ev(R2*2))
    res={}
    for seed in range(3):
        rng=random.Random(seed); N=240
        L=[[rng.choice(C) for _ in range(K)] for _ in range(N)]; S=evs(L); b=min(S,key=cost)
        # evolution: same budget
        pop=[[rng.choice(C) for _ in range(K)] for _ in range(40)]; sc=list(zip(evs(pop),pop)); best=[min(map(lambda z:cost(z[0]),sc))]
        for g in range(5):
            sc.sort(key=lambda z:cost(z[0])); par=[p for _,p in sc[:10]]; ch=[]
            for _ in range(40):
                p,q=rng.choice(par),rng.choice(par); k=rng.randrange(1,K); c=p[:k]+q[k:]
                for i in range(K):
                    if rng.random()<.12:c[i]=rng.choice(C)
                ch.append(c)
            sc=sorted(sc+list(zip(evs(ch),ch)),key=lambda z:cost(z[0]))[:40]; best.append(cost(sc[0][0]))
        print(seed,"random best",b,"median",sorted(map(cost,S))[N//2],"evo",sc[0][0],best,flush=True); res[seed]=[S,sc[0]]
    json.dump(res,open("res.json","w"))
