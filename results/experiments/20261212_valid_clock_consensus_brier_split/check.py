import json
from hashlib import sha256
from pathlib import Path
from collections import deque
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
from research.token_grammar.wickchoir import read
from research.s3r_d1.compass_d1 import daily,cohort
H=3600
D=86400
END=1640995200

def encode_clock(r):
    assert len(r)==26
    a=np.stack([r[i:i+24].reshape(4,6).sum(1)/100 for i in range(3)])
    mid=a[1];m=np.median(a,axis=0)
    sc=np.sign(a)
    s=np.sign(mid)
    agree=(sc==s).all(0).astype(float)
    vote=sc.mean(0)
    freq=(s[:,None]==s[None,:]).mean(1)
    return [mid,np.r_[m,agree,vote],np.r_[m,freq,s*freq],a.ravel()]
def features(t0,z,prices):
    want=t0-H*np.arange(27,0,-1)
    j=np.searchsorted(z,want)
    if np.any(j>=len(z)) or not np.array_equal(z[j],want):return None
    return encode_clock(10000*np.diff(np.log(prices[j])))
def score(t,y,pri,Q):
    def score(p):
        hit=(p>pri)==y
        return float((hit[y].mean()+hit[~y].mean())/2),float(np.mean((p-y)**2))
    names=["TWIN","center","consensus","intra","raw_offsets"]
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
    res["CI"]=[np.quantile(b[2]-b[k],[.025,.975]).tolist() for k in [0,1,3,4]]
    return res
def unpack(o,z,a):
    ix=[];fs=[]
    for i,o0 in enumerate(o):
        f=features(o0,z,a)
        if f is not None:ix.append(i);fs.append(f)
    return np.asarray(ix),[np.array([f[k] for f in fs]) for k in range(4)]
def main():
    a0=encode_clock(np.r_[[-5,0,5],np.zeros(23)])
    a1=encode_clock(np.ones(26))
    assert a0[1][4]==0 and a1[1][4]==1 and not np.array_equal(a0[1],a0[2])
    z,a=read("H1",Path("input"),H);cut=np.searchsorted(z,END);z,a=z[:cut],a[:cut]
    assert sha256(z.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    dt,px=daily(z-H,a[:,3]);ii=cohort(dt)
    tt=dt[ii+1]; yy=px[ii+1,-1]>px[ii,-1]
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as r:t,y,pri,q=[r[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and list(np.bincount(y.astype(int)))==[843,983] and t.max()<END
    m=np.searchsorted(tt,t)
    assert np.array_equal(tt[m],t) and np.array_equal(yy[m],y) and np.array_equal(dt[ii[m]],t-D)
    tr=(tt<t.min()-20*D)
    o=t-D;p=a[:,3];o0=o[200]
    A=features(o0,z,p);B=features(o0,z[z<o0],p[z<o0]);assert all(np.array_equal(a,b) for a,b in zip(A,B))
    assert features(o0,z[z!=o0-H],p[z!=o0-H]) is None
    j,X=unpack(dt[ii][tr],z,p);k,V=unpack(o,z,p)
    widths=(4,12,12,12)
    assert tuple(x.shape[1] for x in X)==tuple(v.shape[1] for v in V)==widths
    pfit=[sha256(x.astype('<f8').tobytes()).hexdigest() for x in X]
    ptest=[sha256(x.astype('<f8').tobytes()).hexdigest() for x in V]
    assert len(set(pfit))==len(set(ptest))==4
    Q=[q]
    for x,v in zip(X,V):
        sc=StandardScaler().fit(x)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x),yy[tr][j])
        pp=q.copy()
        pp[k]=expit(logit(q[k])+np.clip(lr.decision_function(sc.transform(v))-lr.intercept_[0],-1,1)*.25)
        Q.append(pp)
    p0,p1=Q[0],Q[2]
    base=(p0>pri)==y; test=(p1>pri)==y
    b=(p0-y)**2-(p1-y)**2
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    sub=np.stack([base&test,~base&~test,~base&test,base&~test])
    assert np.all(sub.sum(0)==1) and len(y)==1826 and abs(np.mean(b)-.00008973540954985)<1e-10
    sign=test.astype(int)-base.astype(int)
    def split(c):
        return dict(n=int(c.sum()),balanced_mass=float(w@c),dBA=float(w@(sign*c)),dBrier=float(np.mean(b*c)))
    cells=[split(c) for c in sub]
    mm=np.digitize(abs(p0-pri),[.005,.02])
    _,days=np.unique((t-D).astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)
    total=np.bincount(days); effect=np.bincount(days,weights=b)
    ids=np.random.default_rng(20261212).integers(len(total),size=(2000,len(total)))
    di=effect[ids].sum(1)/total[ids].sum(1)
    assert abs(sum(c["dBrier"] for c in cells)-np.mean(b))<1e-12
    print(json.dumps(dict(n=len(t),dBA=float(w@sign),dBrier=float(np.mean(b)),ci=np.quantile(di,[.025,.975]).tolist(),cells=dict(zip(("same_good","same_bad","repair","harm"),cells)),margins=[split(mm==j) for j in range(3)])))
if __name__=="__main__":main()
