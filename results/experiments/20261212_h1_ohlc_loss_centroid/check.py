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


def certificate(x):
    o,h,l,c=np.moveaxis(np.log(x[...,:4]),-1,0)
    gross=(2*(h-l)-abs(c-o)).sum(1)+abs(o[:,1:]-c[:,:-1]).sum(1)
    whole=2*(h.max(1)-l.min(1))-abs(c[:,-1]-o[:,0])
    close=abs(c[:,0]-o[:,0])+abs(np.diff(c,axis=1)).sum(1)-abs(c[:,-1]-o[:,0])
    d=gross-whole
    assert (d>=-1e-12).all() and (close>=-1e-12).all()
    return np.stack([np.maximum(close,0),gross,np.maximum(d,0)],axis=1)*100

P=[2,0,4,5,1,3]
def centers(loss):
    s=loss.sum(1)
    w=np.linspace(-1.,1.,6)
    def wmean(y):
        return np.divide(y@w,s,out=np.zeros_like(s),where=s>0)
    return np.c_[s,np.divide(loss.max(1),s,out=np.zeros_like(s),where=s>0),wmean(loss),wmean(loss[:,P])]

def gather(o,t,a):
    time=o[:,None]-np.arange(13,0,-1)*H
    idx=np.searchsorted(t,time)
    valid=np.all((idx<len(t))&(t[np.minimum(idx,len(t)-1)]==time),axis=1)
    j=idx[valid]
    r=10000*np.diff(np.log(a[j,3]),axis=1)
    v=a[j[:,1:],4]
    s=v.sum(1);m1=v[:,:6].sum(1);m2=v[:,6:].sum(1)
    z=np.log((m2+.01*s+1e-99)/(m1+.01*s+1e-99))
    base=np.c_[r.sum(1)/100,abs(r).mean(1)/100,(r>0).mean(1),z]
    q=a[j[:,1:]]
    loss=np.stack([certificate(q[:,j:j+2])[:,2] for j in range(0,12,2)],axis=1)
    W=centers(loss)
    F=np.c_[base,W[:,:2]]
    return np.flatnonzero(valid),[base,F,np.c_[F,W[:,2]],np.c_[F,W[:,3]]]

def summarize(t,y,pri,Q):
    def score(p):
        hit=(p>pri)==y
        return float((hit[y].mean()+hit[~y].mean())/2),float(np.mean((p-y)**2))
    names=["CUT","shape","bag","real","scrambled"]
    res=dict(n=len(y),scores=dict(zip(names,[score(x) for x in Q])))
    base=(Q[0]>pri)==y;hit=(Q[3]>pri)==y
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
    res["CI"]=[np.quantile(b[3]-b[k],[.025,.975]).tolist() for k in [0,1,2,4]]
    return res


def main():
    q=np.tile([10.,11.,9.,10.,1.],(1,6,1))
    v=q.copy();v[0,2,1]=12.
    g,h=certificate(q),certificate(v)
    assert g[0,0]==h[0,0] and g[0,1]!=h[0,1]
    q2=q.copy();q2[0,2,1]=10.
    assert certificate(q2)[0,2]<g[0,2]
    np.testing.assert_allclose(certificate(q*17),g,atol=1e-12)
    pp=centers(np.array([[0.,2,1,0,0,4],[4.,0,0,0,1,2],[0.,0,0,0,0,0]]))
    assert np.array_equal(pp[0,:2],pp[1,:2]) and pp[0,2]!=pp[1,2] and pp[0,2]!=pp[0,3]
    assert (pp[2]==0).all()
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
    sizes=(4,6,7,7);assert tuple(x.shape[1] for x in X)==tuple(v.shape[1] for v in V)==sizes
    s0=[sig(x) for x in X];s1=[sig(v) for v in V];assert len(set(s0))==len(set(s1))==4
    Q=[q]
    for x,v in zip(X,V):
        sc=StandardScaler().fit(x)
        lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(x),yy[tr][j])
        h=lr.decision_function(sc.transform(v))-lr.intercept_[0]
        p=q.copy();p[k]=expit(logit(q[k])+np.clip(h,-1,1)*.25)
        Q.append(p)
    assert len(k)==43800 and abs(summarize(t,y,pri,Q)["scores"]["shape"][0]-.5554276418395763)<1e-12
    print(json.dumps(dict(widths=sizes,matrix_sha_train=s0,matrix_sha_score=s1,source=sha256(Path(__file__).read_bytes()).hexdigest(),train=len(j),overall=summarize(t,y,pri,Q))))
if __name__=="__main__":main()
