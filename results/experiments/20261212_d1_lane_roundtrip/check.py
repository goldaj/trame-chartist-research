import json
from hashlib import sha256
from pathlib import Path
from collections import deque
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
from scipy.stats import rankdata
from research.token_grammar.wickchoir import read
from research.s3r_d1.compass_d1 import daily,cohort
H=3600
D=86400
END=1640995200

def letters(p):
    p=np.log(p)
    lo=p[:24].min();ran=np.ptp(p[:24])
    if ran==0:return np.zeros(24,dtype=int)
    u=(p[24:]-lo)/ran
    return (u>2/3).astype(int)-(u<1/3).astype(int)
def excursion(z):
    i=np.flatnonzero(z)
    i=i[np.r_[True,np.diff(z[i])!=0]] if len(i) else i
    a=z[i]
    n=lambda b:np.sum((a[:-2]==b)&(a[1:-1]==-b)&(a[2:]==b))
    return np.array([n(-1),n(1),(23-i[-1])/24 if len(i)>=2 else 0.])
def forms(z):
    bag=np.r_[[(z==j).mean() for j in (-1,0,1)],z[0],z[-1]]
    w=np.r_[z[0],np.roll(z[1:-1],7),z[-1]]
    assert np.array_equal(np.sort(w),np.sort(z))
    return [bag,np.r_[bag,excursion(z)],np.r_[bag,excursion(w)]]
def features(t0,z,prices):
    want=t0-H*np.arange(48,0,-1)
    j=np.searchsorted(z,want)
    if np.any(j>=len(z)) or not np.array_equal(z[j],want):return None
    return forms(letters(prices[j]))
def score(t,y,pri,Q):
    def score(p):
        hit=(p>pri)==y
        return float((hit[y].mean()+hit[~y].mean())/2),float(np.mean((p-y)**2))
    names=["TWIN","bag","real","scrambled"]
    res=dict(n=len(y),scores=dict(zip(names,[score(x) for x in Q])))
    base=(Q[0]>pri)==y;hit=(Q[2]>pri)==y
    res["changes"]=[int((hit&~base).sum()),int((base&~hit).sum())]
    _,g=np.unique((t-D).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],axis=1)
    stat=[]
    for h in Q:
        z=(h>pri)==y
        stat.append(np.stack([np.bincount(g,weights=z&~y),np.bincount(g,weights=z&y)],axis=1))
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1); ok=(count>0).all(1)
    b=(np.asarray(stat)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    res["CI"]=[np.quantile(b[2]-b[k],[.025,.975]).tolist() for k in [0,1,3]]
    return res
def pack(origins,z,p):
    x=[];i=[]
    for j,d0 in enumerate(origins):
        f=features(d0,z,p)
        if f is not None:i.append(j);x.append(f)
    return np.asarray(i),[np.stack(y) for y in zip(*x)]
def main():
    fx=np.r_[[-1,1,-1,1,-1],np.zeros(18),-1].astype(int)
    fw=np.r_[[-1,-1,-1,1,1],np.zeros(18),-1].astype(int)
    assert np.array_equal(forms(fx)[0],forms(fw)[0]) and not np.array_equal(forms(fx)[1],forms(fw)[1])
    pp=np.exp(np.r_[np.linspace(0,1,24),np.linspace(-.11,1.05,24)])
    assert np.array_equal(letters(pp),letters(pp*8)) and not letters(np.ones(48)).any()
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as r:t,y,pri,q=[r[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and list(np.bincount(y.astype(int)))==[843,983] and t.max()<END
    z,a=read("H1",Path("input"),H);cut=np.searchsorted(z,END);z,a=z[:cut],a[:cut]
    assert sha256(z.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    dt,px=daily(z-H,a[:,3]);ii=cohort(dt)
    tt=dt[ii+1]; yy=px[ii+1,-1]>px[ii,-1]
    flat=px[ii+1,-1]==px[ii,-1]
    j=np.searchsorted(tt,t)
    assert np.array_equal(tt[j],t) and np.array_equal(yy[j],y) and np.array_equal(dt[ii[j]],t-D)
    tr=(tt<t.min()-20*D)
    o=t-D;p=a[:,3];o0=o[200]
    A=features(o0,z,p);B=features(o0,z[z<o0],p[z<o0]);assert all(np.array_equal(a,b) for a,b in zip(A,B))
    assert features(o0,z[z!=o0-H],p[z!=o0-H]) is None
    j,X=pack(dt[ii][tr],z,p);k,V=pack(o,z,p)
    assert tuple(x.shape[1] for x in X)==tuple(v.shape[1] for v in V)==(5,8,8)
    Y=yy[tr][j]
    assert np.max(tt[tr][j])<np.min(o)
    stamp=lambda x:sha256(x.tobytes()).hexdigest()
    assert len(set(map(stamp,X)))==3 and len(set(map(stamp,V)))==3
    variants=[]
    for x,v in zip(X,V):
        sc=StandardScaler().fit(x)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x),Y)
        variants.append(lr.decision_function(sc.transform(v))-lr.intercept_[0])
    Q=[q]
    for v in variants:
        p0=q.copy()
        p0[k]=expit(logit(q[k])+np.clip(v,-1,1)*.25)
        Q.append(p0)
    stamp=lambda x:sha256(x.tobytes()).hexdigest()
    print(json.dumps(dict(width=[x.shape[1] for x in X],train=len(j),matched=len(k),matrix_sha=[list(map(stamp,X)),list(map(stamp,V))],source_sha=sha256(Path(__file__).read_bytes()).hexdigest(),metrics=score(t,y,pri,Q))))
if __name__=="__main__":main()


