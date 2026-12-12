import numpy as np
from datetime import time,timezone
from zoneinfo import ZoneInfo
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
D0=86400
Z=timezone.utc

from hashlib import sha256
from pathlib import Path
import json
from scipy.stats import rankdata
from research.token_grammar.wickchoir import read
H=3600
END=1640995200

def gather(o,t,a):
    time=o[:,None]-np.arange(13,0,-1)*H
    idx=np.searchsorted(t,time)
    valid=np.all((idx<len(t))&(t[np.minimum(idx,len(t)-1)]==time),axis=1)
    j=idx[valid]
    r=10000*np.diff(np.log(a[j,3]),axis=1)
    v=a[j[:,1:],4]
    return np.flatnonzero(valid),forms(r,v)
def forms(r,v):
    assert len(r)==len(v) and r.shape[1]==v.shape[1]==12
    R=rankdata(abs(r),axis=1)/12
    T=rankdata(v,axis=1)/12
    up=r>0; dr=np.sign(r)
    s=v.sum(1);m1=v[:,:6].sum(1);m2=v[:,6:].sum(1)
    z=np.log((m2+.01*s+1e-99)/(m1+.01*s+1e-99))
    base=np.c_[r.sum(1)/100,abs(r).mean(1)/100,up.mean(1),z]
    def merge(d):
        return np.c_[base,(d*up).sum(1)/np.maximum(1,up.sum(1)),(d*~up).sum(1)/np.maximum(1,(~up).sum(1)),
                    (dr[:,:6]*d[:,:6]).mean(1),(dr[:,6:]*d[:,6:]).mean(1)]
    U=np.roll(T,3,axis=1)
    assert np.array_equal(np.sort(T,axis=1),np.sort(U,axis=1))
    return [base,merge(T-R),merge(U-R),merge(T-6.5/12)]
def summarize(t,y,pri,Q):
    def score(p):
        hit=(p>pri)==y
        return float((hit[y].mean()+hit[~y].mean())/2),float(np.mean((p-y)**2))
    names=["CUT","linear_shape","linear_residual","tree_shape","tree_residual"]
    res=dict(n=len(y),scores=dict(zip(names,[score(x) for x in Q])))
    base=(Q[0]>pri)==y;hit=(Q[2]>pri)==y
    res["changes"]=[int((hit&~base).sum()),int((base&~hit).sum())]
    _,g=np.unique(((t-3600)//D0+3)//7,return_inverse=True)
    den=np.stack([np.bincount(g,weights=~y),np.bincount(g,weights=y)],axis=1)
    stat=[]
    for h in Q:
        z=(h>pri)==y
        stat.append(np.stack([np.bincount(g,weights=z&~y),np.bincount(g,weights=z&y)],axis=1))
    ix=np.random.default_rng(20261212).integers(len(den),size=(2000,len(den)))
    count=den[ix].sum(1); ok=(count>0).all(1)
    b=(np.asarray(stat)[:,ix[ok],:].sum(2)/count[ok][None,:,:]).mean(-1)
    res["CI"]=[np.quantile(b[2]-b[k],[.025,.975]).tolist() for k in [0,1,3,4]]
    a=b[4]-b[3]-b[2]+b[1]
    res["interaction_ci"]=np.quantile(a,[.025,.975]).tolist()
    r=[res["scores"][name][0] for name in names]
    res["interaction"]=r[4]-r[3]-r[2]+r[1]
    res["tree_vs"]= [np.quantile(b[4]-b[k],[.025,.975]).tolist() for k in [0,2,3]]
    return res


def main():
    r=np.arange(12)[None,:]-5.5;v=np.arange(1,13)[None,:]*1.
    F=forms(r,v);G=forms(r,v*8)
    assert all(np.allclose(x,y,rtol=0,atol=1e-12) for x,y in zip(F,G)) and not np.array_equal(F[1],F[2])
    z,a=read("H1",Path("input"),H)
    k=z<END;z,a=z[k],a[k]
    sig=lambda x:sha256(x.astype('<f8').tobytes()).hexdigest()
    assert sha256(z.astype("<i8").tobytes()+a.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    p=Path("exotic54/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(p,allow_pickle=False) as f:t,y,pri,q=[f[w] for w in ("t","y","prior","cut")]
    idx=np.searchsorted(z,t);assert np.array_equal(z[idx],t) and np.array_equal(z[idx-1]+H,t) and np.array_equal(a[idx,3]>a[idx-1,3],y)
    tr=(z[1:]<1483228800-24*H)&(z[1:]-z[:-1]==H); yy=a[1:,3]>a[:-1,3]
    o=t-H
    j,X=gather(z[:-1][tr],z,a);k,V=gather(o,z,a)
    sub=z<o[100];aa,bb=gather(o[100:101],z[sub],a[sub]);cc,dd=gather(o[100:101],z,a)
    assert np.array_equal(aa,cc) and all(np.array_equal(v,w) for v,w in zip(bb,dd))
    sizes=(4,8,8,8);assert tuple(x.shape[1] for x in X)==tuple(v.shape[1] for v in V)==sizes
    s0=[sig(x) for x in X];s1=[sig(v) for v in V];assert len(set(s0))==len(set(s1))==4
    from sklearn.ensemble import HistGradientBoostingClassifier
    Q=[q]
    for family in ("linear","tree"):
        for x,v in zip(X[:2],V[:2]):
            if family=="linear":
                sc=StandardScaler().fit(x)
                lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x),yy[tr][j])
                h=lr.decision_function(sc.transform(v))-lr.intercept_[0]
            else:
                g=HistGradientBoostingClassifier(max_iter=48,max_depth=2,max_leaf_nodes=4,min_samples_leaf=128,learning_rate=.07,l2_regularization=5,early_stopping=False,random_state=20261212).fit(x,yy[tr][j])
                h=g.decision_function(v)-np.mean(g.decision_function(x))
            p=q.copy();p[k]=expit(logit(q[k])+np.clip(h,-1,1)*.25)
            Q.append(p)
    assert len(k)==43800 and abs(summarize(t,y,pri,Q)["scores"]["linear_residual"][0]-.554310298315042)<1e-12
    print(json.dumps(dict(widths=sizes,matrix_sha_train=s0,matrix_sha_score=s1,source=sha256(Path(__file__).read_bytes()).hexdigest(),train=len(j),overall=summarize(t,y,pri,Q))))
if __name__=="__main__":main()
