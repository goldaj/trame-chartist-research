from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_exotic.orbit import ridge
from research.token_grammar.wickchoir import read
H=3600
SEM="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="ee8ced7250cd48891cd25377193843feb7c7c84a72ef8f8243c20897fddd3b7d"

def standard(a,b):
    s=np.maximum(1,a.std(0));m=a.mean(0)
    return (a-m)/s,(b-m)/s

def matchedup(a,b,y,ids):
    x,z=standard(a,b)
    scale=np.sqrt(np.bincount(ids)[ids])
    X=np.c_[np.ones(len(x)),x[:,ids]/scale]
    Z=np.c_[np.ones(len(z)),z[:,ids]/scale]
    beta=np.linalg.solve(X.T@X/len(y)+np.diag([0]+[.1]*len(ids)),X.T@y/len(y))
    return np.clip(Z@beta,0,1)

def residual(a,b,c,d):
    x,z=standard(a,b)
    X=np.c_[np.ones(len(a)),x];Z=np.c_[np.ones(len(b)),z]
    w=np.linalg.lstsq(X,c,rcond=1e-10)[0]
    C=c-X@w;D=d-Z@w
    defect=float(np.max(np.abs(X.T@C))/max(1,np.linalg.norm(X)*np.linalg.norm(c)))
    assert defect<1e-9
    return C,D,defect

def ba(y,hit,idx):
    q=y[idx]; h=hit[idx]
    return float((np.mean(h[q])+np.mean(h[~q]))/2)

def main():
    q=np.arange(36,dtype=float).reshape((12,3))/300;q[:,1]=np.sin(np.arange(12));q[:,2]=np.cos(np.arange(12))*125
    ids=np.array([0,1,2,0,1,1,2,2,2])
    np.testing.assert_allclose(matchedup(q[:9],q[9:],np.arange(9)%2,ids),
        ridge(q[:9],q[9:],np.arange(9)%2),rtol=0,atol=1e-12)
    C,_,_=residual(q[:9],q[9:],q[:9,1:2],q[9:,1:2]);assert abs(C).max()<1e-10
    end,raw=read("H1",Path("input"),H);k=np.searchsorted(end,END)
    end,raw=end[:k],raw[:k]
    assert sha256(end.astype("<i8").tobytes()+raw.astype("<f8").tobytes()).hexdigest()==SEM
    t,p=daily(end-H,raw[:,3]);q,v=daily(end-H,raw[:,4]);np.testing.assert_array_equal(t,q)
    g=cohort(t);target=t[g+1];y=p[g+1,-1]>p[g,-1]
    F=encode(t,p,g,v)["additive"];assert F.shape[1]==14
    i,j=np.triu_indices(14)
    A=F[:,i]*F[:,j];ids=np.r_[np.arange(14),i]
    ref=Path("daily154/private_predictions.npz");assert sha256(ref.read_bytes()).hexdigest()==REF
    C=np.load(ref);P=[];Y=[];T=[];R=[];fold={};defect=[]
    for yr in range(2017,2022):
        s=int(np.datetime64(str(yr),"s").astype(int));e=int(np.datetime64(str(yr+1),"s").astype(int))
        tr=target<s-20*DAY;te=(target>=s)&(target<e)
        b,m=y[tr],y[te];a,v=F[tr],F[te];c,d=A[tr],A[te]
        r,t,o=residual(a,v,c,d);defect.append(o)
        q=np.array([ridge(a,v,b),ridge(a[:,ids],v[:,ids],b),matchedup(a,v,b,ids),
                    ridge(np.c_[a,c],np.c_[v,d],b),ridge(np.c_[a,r],np.c_[v,t],b)]).T
        prior=b.mean()
        P.extend(q);Y.extend(m);T.extend(target[te]);R.extend([prior]*int(te.sum()))
        h=(q>prior)==m[:,None];fold[yr]=[ba(m,z,np.arange(len(h))) for z in h.T]
    P,Y,T,R=map(np.asarray,(P,Y,T,R))
    for k,W in [("t",T),("y",Y),("prior",R)]:np.testing.assert_array_equal(C[k],W)
    for k,z in [("additive",0),("duplicate",1),("productbank",3)]:
        np.testing.assert_allclose(C[k],P[:,z],rtol=0,atol=1e-12)
        np.testing.assert_array_equal(C[k]>R,P[:,z]>R)
    np.testing.assert_allclose(P[:,2],P[:,0],rtol=0,atol=1e-12)
    np.testing.assert_array_equal(P[:,2]>R,P[:,0]>R)
    hit=(P>R[:,None])==Y[:,None];idx=np.arange(len(Y))
    mo=T.astype("datetime64[s]").astype("datetime64[M]");groups=[np.flatnonzero(mo==z) for z in np.unique(mo)]
    rng=np.random.default_rng(20261206)
    draws=[np.concatenate([groups[x] for x in r]) for r in rng.integers(len(groups),size=(2000,len(groups)))]
    metrics=[]
    for i,W in enumerate(hit.T):
        ci=np.quantile([ba(Y,W,d)-ba(Y,hit[:,0],d) for d in draws],[.025,.975])
        metrics.append(dict(ba=ba(Y,W,idx),brier=float(np.mean((P[:,i]-Y)**2)),
                  ci=ci.tolist(),repairs=int((W&~hit[:,0]).sum()),harms=int((~W&hit[:,0]).sum())))
    print(json.dumps(dict(n=len(Y),metrics=metrics,folds=fold,source_sha=SEM,reference_sha=REF,
          max_matched_difference=float(abs(P[:,2]-P[:,0]).max()),train_projection_defect=max(defect))))
if __name__=="__main__":main()
