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

ALPH=(-1,0,1)
def parse(seq,mode):
    j=0; buf=[]; num=0; abc=set(); out=[]; T,M=(4,3)
    for i,x in enumerate(seq,1):
        assert x in ALPH
        buf.append(x)
        if x:num+=1;abc.add(x)
        hit_t=i-j>=T
        hit_m=mode=="dual" and num>=M
        if not (hit_t or hit_m):continue
        reason="both" if hit_t and hit_m else "time" if hit_t else "motion"
        out.append((j,i,tuple(buf),reason,T,M))
        T,M=(6,2) if len(abc)==1 and mode!="fixed" else (4,3)
        j=i;buf=[];num=0;abc=set()
    return tuple(out),(j,tuple(buf),T-len(buf),M-num)


def encode(r):
    s=tuple(int(x) for x in np.where(abs(r)>5,np.sign(r),0))
    q,fr=parse(s,"dual")
    z=q[-3:]; base=[0,0,0]*(3-len(z))
    for a,b,*_ in z:base.extend([(b-a)/6,r[a:b].sum()/50,1])
    i,n=fr[0],len(fr[1])
    assert i==24-n
    base.append(n/6)
    def pair(z):return [z.sum()/50,np.abs(z).sum()/50]
    x=np.array(base)
    return [x,np.r_[x,pair(r[i:])],np.r_[x,pair(r[i-n:i])],np.r_[x,pair(r[-4:])]]
def features(t0,z,prices):
    want=t0-H*np.arange(25,0,-1)
    j=np.searchsorted(z,want)
    if np.any(j>=len(z)) or not np.array_equal(z[j],want):return None
    return encode(10000*np.diff(np.log(prices[j])))
def score(t,y,pri,Q):
    def score(p):
        hit=(p>pri)==y
        return float((hit[y].mean()+hit[~y].mean())/2),float(np.mean((p-y)**2))
    names=["TWIN","closed","fragment","same_length_earlier","fixed_fragment"]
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
    a=encode(np.array([0]*20+[6,6,-6,2]))
    assert a[1][-2] != a[2][-2]
    assert np.array_equal(a[1][:-2],a[2][:-2])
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
    # Fail before any fit if the four matrices cannot come from the specified encoder.
    widths=(10,12,12,12)
    assert tuple(x.shape[1] for x in X)==tuple(x.shape[1] for x in V)==widths
    digest=lambda x:sha256(x.astype('<f8').tobytes()).hexdigest()
    xdig=[digest(x) for x in X]; vdig=[digest(v) for v in V]
    assert len(set(xdig))==len(set(vdig))==4
    assert len(k)==1826 and len(j)>1000
    Q=[q]
    for x,v in zip(X,V):
        sc=StandardScaler().fit(x)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x),yy[tr][j])
        pp=q.copy()
        pp[k]=expit(logit(q[k])+np.clip(lr.decision_function(sc.transform(v))-lr.intercept_[0],-1,1)*.25)
        Q.append(pp)
    open_count=int(np.sum(V[0][:,-1]>0))
    assert open_count>0
    from sklearn.metrics import balanced_accuracy_score
    verified=[float(balanced_accuracy_score(y,v>pri)) for v in Q]
    check=score(t,y,pri,Q)
    assert np.allclose(verified,[v[0] for v in check["scores"].values()],rtol=0,atol=1e-14)
    print(json.dumps(dict(train=len(j),covered=len(k),open_count=open_count,matrices=[xdig,vdig],widths=widths,source_sha=sha256(Path(__file__).read_bytes()).hexdigest(),verified=verified,overall=check)))
if __name__=="__main__":main()
