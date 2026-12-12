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

MIRROR=np.r_[[-1]*4,[1]*4,[-1]*4]
def signed_amp_token(r):
    a=r.reshape(4,6)/100.
    z=a.sum(1);m=np.abs(a).sum(1)
    return np.r_[z,m,z*m]
def features(t0,z,prices):
    want=t0-H*np.arange(25,0,-1)
    j=np.searchsorted(z,want)
    if np.any(j>=len(z)) or not np.array_equal(z[j],want):return None
    return signed_amp_token(10000*np.diff(np.log(prices[j])))
def score(t,y,pri,Q):
    def score(p):
        hit=(p>pri)==y
        return float((hit[y].mean()+hit[~y].mean())/2),float(np.mean((p-y)**2))
    names=["TWIN","unit","large","small"]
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
    return np.asarray(i),np.asarray(x)
def main():
    fx=np.arange(-12.,12.)
    np.testing.assert_array_equal(signed_amp_token(-fx),signed_amp_token(fx)*MIRROR)
    np.testing.assert_array_equal(signed_amp_token(fx)*MIRROR*MIRROR,signed_amp_token(fx))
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
    A=features(o0,z,p);B=features(o0,z[z<o0],p[z<o0]);assert np.array_equal(A,B)
    assert features(o0,z[z!=o0-H],p[z!=o0-H]) is None
    j,X=pack(dt[ii][tr],z,p);k,V=pack(o,z,p)
    assert X.shape[1]==V.shape[1]==12 and len(k)==1826
    Y=yy[tr][j]; origin_train=dt[ii][tr][j]
    idx=np.searchsorted(z,origin_train[:,None]+H*np.array([0,12,24]))
    assert np.array_equal(z[idx],origin_train[:,None]+H*np.array([0,12,24]))
    cl=p[idx]
    assert np.array_equal(cl[:,2]>cl[:,0],Y)
    assert np.max(z[idx])<np.min(o)
    amp=np.abs(np.log(cl[:,2]/cl[:,0]))
    zrank=(rankdata(amp)-.5)/len(amp)
    W=np.stack([.5+zrank,1.5-zrank])
    for mask in (Y,~Y):W[:,mask]/=W[:,mask].mean(1,keepdims=True)
    assert np.allclose(W[:,Y].sum(1),sum(Y)) and np.allclose(W[:,~Y].sum(1),sum(~Y))
    assert np.corrcoef(amp,W[0])[0,1]>0 and np.corrcoef(amp,W[1])[0,1]<0
    sc=StandardScaler().fit(X)
    U=sc.transform(X);VV=sc.transform(V)
    def fit(x,y,w=None):
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(x,y,sample_weight=w)
        return lr.decision_function(VV)-lr.intercept_[0]
    variants=[fit(U,Y),fit(U,Y,W[0]),fit(U,Y,W[1])]
    Q=[q]
    for v in variants:
        p0=q.copy()
        p0[k]=expit(logit(q[k])+np.clip(v,-1,1)*.25)
        Q.append(p0)
    stamp=lambda x:sha256(x.tobytes()).hexdigest()
    print(json.dumps(dict(width=X.shape[1],train=len(X),weight_ranges=[[float(x.min()),float(x.max())] for x in W],weight_sha=[stamp(x) for x in W],matrix_sha=[stamp(X),stamp(V)],fit_target_sha=stamp(Y),source_sha=sha256(Path(__file__).read_bytes()).hexdigest(),metrics=score(t,y,pri,Q))))
if __name__=="__main__":main()

