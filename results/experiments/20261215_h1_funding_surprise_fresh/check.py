from pathlib import Path
import hashlib,json,sys
import numpy as np
from research.token_grammar.triscope import fit
f=Path(sys.argv[1]);pin="b3b154e6e14ee9520e5d959d2028a0a2c4b1b72636d6946fca2f16daafccf023"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
src=f.read_text();i=src.index('ref=Path("daily39/private_predictions.npz")')
V={};exec(compile(src[:i],str(f),"exec"),V)
F=V["F"];s=V["s"];ready=V["ready"];MS=V["MS"];stamp=V["stamp"];G=np.rint(F*1e8).astype(int)
r=Path("exotic54/private_predictions.npz");rf="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
assert hashlib.sha256(r.read_bytes()).hexdigest()==rf
t,y,p,q=[np.load(r)[j] for j in ("t","y","prior","cut")];o=(t-3600)*1000
assert len(t)==43800 and max(t)*1000<stamp("2022")
def make(o,lag):
    A=[];active=[];strong=[]
    for O in o-lag*MS:
        j=np.searchsorted(ready,O,side="right")-1
        if j<21 or O-ready[j]>=2*MS or not np.all(np.diff(s[j-21:j+1])==8*MS):
            A.append(np.zeros(7));active.append(False);strong.append(False);continue
        assert ready[j]<=O
        d=G[j]-G[j-21:j];rank=np.sign(d).mean(0);eq=np.mean(d==0,axis=0)
        robust=(rank[0]-eq[0]>0 and rank[1]+eq[1]<0) or (rank[1]-eq[1]>0 and rank[0]+eq[0]<0)
        ph=((s[j]//MS)%24)/24*2*np.pi
        A.append(np.r_[np.sin(ph),np.cos(ph),(O-ready[j])/MS,F[j],rank[0]-rank[1],int(rank[0]*rank[1]<0)])
        active.append(True);strong.append(robust)
    return np.array(A),np.array(active),np.array(strong)
A,on,sure=make(o,0);L,lo,_=make(o,3)
tr=(t*1000<stamp("2021")-24*MS);test=o>=stamp("2021");assert sum(on&tr)>1800 and sum(lo&tr)>1800
P={"CUT":q};counts={}
for k,M,a in [("time",A[:,:3],on),("levels",A[:,:5],on),("ranks",A,on),("delayed3",L,lo)]:
    w=q.copy();ev=a&test;w[ev]=fit(M,q,y,tr&a,ev);assert np.array_equal(w[~ev],q[~ev])
    P[k]=w
P["certified_only"]=np.where(sure,P["ranks"],q)
S={}
for name,low,hi in [("S1","2021","2021-07-01"),("S2","2021-07-01","2022")]:
    m=(o>=stamp(low))&(o<stamp(hi))
    Y=y[m];B=(q[m]>p[m])==Y
    _,g=np.unique(o[m]//(7*24*MS),return_inverse=True)
    D0=np.c_[np.bincount(g,weights=Y),np.bincount(g,weights=~Y)]
    rng=np.random.default_rng(20261215);ix=rng.integers(len(D0),size=(2000,len(D0)));z=D0[ix].sum(1)
    Q={}
    for k,W in P.items():
        w=W[m];h=(w>p[m])==Y;v=h.astype(int)-B.astype(int)
        N=np.c_[np.bincount(g,weights=v*Y),np.bincount(g,weights=v*~Y)]
        d=100*(N[ix].sum(1)/z).mean(1)
        Q[k]=dict(ba=float((h[Y].mean()+h[~Y].mean())/2),brier=float(np.square(w-Y).mean()),
                  repairs=int(sum(h&~B)),harms=int(sum(~h&B)),ci_pp=np.quantile(d,[.025,.975]).tolist())
    S[name]=dict(n=int(sum(m)),fresh=int(sum(m&on)),delayed=int(sum(m&lo)),certified=int(sum(m&sure)),scores=Q)
print(json.dumps(dict(pin=pin,ref=rf,train=int(sum(on&tr)),delay_train=int(sum(lo&tr)),results=S),indent=2))
