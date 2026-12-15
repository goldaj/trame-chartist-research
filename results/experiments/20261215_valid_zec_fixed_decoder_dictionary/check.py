from pathlib import Path
import contextlib,hashlib,io,json,sys
import numpy as np
from scipy.special import expit
f=Path(sys.argv.pop(1));pin="bd167f3e20d90152fa711956f2999de1a26e5a5026d981968959cbe64145bee9"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
s=f.read_text();i=s.index("V=R[:,-8:]")
a="    return expit(k@z.x)";assert s[:i].count(a)==1
K={}
exec(compile(s[:i].replace(a,"    return F[tr].mean(0),s,z.x"),str(f),"exec"),K)
A,R,T,Y,time,word,fit=[K[k] for k in ("A","R","T","Y","time","word","fit")]
V=R[:,-8:];test=T>=time("2021");assert sum(test)==365
trains={"short":T<time("2020"),"long":T<time("2021")}
R={}
for label,tr in trains.items():
    W=np.sign(V).astype(int)*(1+(np.abs(V)>np.median(np.abs(V[tr]))))
    F=np.array([word(v) for v in W.tolist()])
    R[label]=np.c_[A,F[:,0]]
Z=Y[test];masks=R["short"][test,-1]!=R["long"][test,-1];assert int(sum(masks))==16
def logit(X,state):
    mu,sd,w=state
    return np.c_[np.ones(len(X)),(X-mu)/sd]@w
w=np.where(Z,.5/Z.sum(),.5/(~Z).sum())
def metric(q,base):
    D=q>.5;B=base>.5;h=D==Z;k=B==Z
    return dict(ba=float(w@h),brier=float(np.square(q-Z).mean()),repair=int(sum(h&~k)),harm=int(sum(~h&k)),switch=int(sum(D!=B)),on_changed_word=int(sum((D!=B)&masks)))
O={}
for t,tr in trains.items():
    O[t]={};ref=logit(A[test],fit(A,tr));base=expit(ref)
    for k,F in R.items():
        state=fit(F,tr);same=expit(logit(F[test],state));O[t][k]={}
        for z,G in R.items():
            mu,sd,W=state
            l=logit(G[test],state);q=expit(l);x=(G[test,-1]-mu[-1])/sd[-1]*W[-1]
            assert np.array_equal(q[~masks],same[~masks])
            O[t][k][z]=dict(fixed=metric(q,base),versus_same_encoding=metric(q,same),
                neutralize=metric(expit(l-x),base),token_only=metric(expit(ref+x),base),
                token_contrib_std=float(np.std(x)))
assert abs(O["short"]["short"]["short"]["fixed"]["ba"]-.5202119905242057)<1e-12
assert abs(O["long"]["long"]["long"]["fixed"]["ba"]-.4835084735467412)<1e-12
print(json.dumps(dict(pin=pin,n=len(Z),word_change=int(sum(masks)),cells=O),indent=2))
