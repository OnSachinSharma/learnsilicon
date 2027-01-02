"""Accuracy of a small digit reader with noisy weights and coarse ADCs (in-memory computing article). Needs scikit-learn."""
import numpy as np, warnings; warnings.filterwarnings("ignore")
from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier
X,y=load_digits(return_X_y=True); X=X/16
a,b,c,d=train_test_split(X,y,test_size=.4,random_state=0,stratify=y)
m=MLPClassifier((32,),max_iter=800,random_state=0,alpha=1e-3).fit(a,c)
W=m.coefs_;B=m.intercepts_;rng=np.random.default_rng(0)
print("ideal",m.score(b,d),"test",len(d),"weights",[w.shape for w in W])
def q(x,bits,fs): 
    if bits is None: return x
    n=2**(bits-1)-1; return np.round(np.clip(x/fs,-1,1)*n)/n*fs
fs=[np.abs(a@W[0]).max(), np.abs(np.maximum(a@W[0]+B[0],0)@W[1]).max()]
def run(s,bits):
    R=[]
    for _ in range(40):
        N=[w+rng.normal(0,s*np.abs(w).max(),w.shape) for w in W]
        h=np.maximum(q(b@N[0],bits,fs[0])+B[0],0); o=q(h@N[1],bits,fs[1])+B[1]
        R.append((o.argmax(1)==d).mean())
    return np.mean(R)*100,np.min(R)*100
for s in(0,.02,.05,.1,.15,.2,.3): print("noise",s,"%.1f min %.1f"%run(s,None))
for bt in(8,6,5,4,3,2): print("adc",bt,"%.1f min %.1f"%run(0,bt), "with 5%% noise %.1f"%run(.05,bt)[0])
