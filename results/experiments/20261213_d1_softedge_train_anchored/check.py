from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.s3r_d1.compass_d1 import daily,cohort,DAY,END
from research.s3r_d1.twin import encode
from research.s3r_d1.softedge_d1_234 import label,check
from research.token_grammar.wickchoir import read
H=3600
SEM="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
REF="cb597b325265dc3974490a089dc9aa9fabe1532859f4e0db1490a7166a36daa7"
OLD=["additive","softedge","uniform","rotated"]

def raw(a,b,y):
    norm=np.maximum(1,a.std(0));m=a.mean(0)
    X=np.c_[np.ones(len(a)),(a-m)/norm];Z=np.c_[np.ones(len(b)),(b-m)/norm]
    w=np.linalg.solve(X.T@X/len(y)+np.diag([0]+[.1]*a.shape[1]),X.T@y/len(y))
    return Z@w

def ba(y,hit,idx):
    a=hit[idx];b=y[idx]
    return float((a[b].mean()+a[~b].mean())/2)

def main():
    check()
    z=np.arange(12.).reshape(-1,1);y=np.arange(8)%3==0
    np.testing.assert_allclose(raw(z[:8],z[8:],.12+.6*y),.12+.6*raw(z[:8],z[8:],y),rtol=0,atol=1e-12)
    end,h=read("H1",Path("input"),H);k=np.searchsorted(end,END);end,h=end[:k],h[:k]
    assert sha256(end.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==SEM
    t,p=daily(end-H,h[:,3]);q,v=daily(end-H,h[:,4]);np.testing.assert_array_equal(t,q)
    g=cohort(t);T=t[g+1];Y=p[g+1,-1]>p[g,-1]
    amp=np.abs(np.log(p[g+1,-1]/p[g,-1]))
    F=encode(t,p,g,v)["additive"];assert F.shape[1]==14
    r=Path("daily234/private_predictions.npz");assert sha256(r.read_bytes()).hexdigest()==REF
    C=np.load(r);pred=[];yy=[];tt=[];pr=[];fold=[]
    for yr in range(2017,2022):
        a,b=[int(np.datetime64(str(v),"s").astype(int)) for v in (yr,yr+1)]
        train=T<a-20*DAY;ev=(T>=a)&(T<b)
        x,z=F[train],F[ev];y=Y[train];s=amp[train];prior=y.mean()
        A,m=label(y,s,"softedge");U,_=label(y,s,"uniform");B,_=label(y,s,"rotated")
        w=float(np.minimum(1,s/m).mean() if m>0 else (s>0).mean());assert w>0
        q=raw(x,z,y);a,u,b=[raw(x,z,h) for h in (A,U,B)]
        norm=lambda p,l:prior+(p-l.mean())/w
        center=prior+a-A.mean();W=np.c_[q,a,u,b,norm(a,A),norm(u,U),norm(b,B),center]
        fold.append(dict(year=yr,soft_target_mean=float(A.mean()),binary_mean=float(prior),weight=w,
                        clipping=((W<0)|(W>1)).sum(0).tolist()))
        pred.extend(np.clip(W,0,1));yy.extend(Y[ev]);tt.extend(T[ev]);pr.extend([prior]*int(ev.sum()))
    P,Y,T,R=map(np.asarray,(pred,yy,tt,pr))
    for k,W in [("t",T),("y",Y),("prior",R)]:np.testing.assert_array_equal(C[k],W)
    for i,k in enumerate(OLD):
        np.testing.assert_allclose(C[k],P[:,i],rtol=0,atol=1e-12)
        np.testing.assert_array_equal(C[k]>R,P[:,i]>R)
    np.testing.assert_allclose(P[:,5],P[:,0],rtol=0,atol=1e-12)
    assert np.array_equal(P[:,5]>R,P[:,0]>R) and np.array_equal(P[:,4]>R,P[:,7]>R)
    M=T.astype("datetime64[s]").astype("datetime64[M]")
    G=[np.flatnonzero(M==m) for m in np.unique(M)]
    rng=np.random.default_rng(20261206)
    draws=[np.concatenate([G[i] for i in r]) for r in rng.integers(len(G),size=(2000,len(G)))]
    hit=(P>R[:,None])==Y[:,None];ids=np.arange(len(Y))
    scores=[]
    for i,w in enumerate(hit.T):
        ci=np.quantile([ba(Y,w,d)-ba(Y,hit[:,0],d) for d in draws],[.025,.975])
        scores.append(dict(ba=ba(Y,w,ids),brier=float(np.mean((P[:,i]-Y)**2)),ci=ci.tolist(),
             repairs=int((w&~hit[:,0]).sum()),harms=int((~w&hit[:,0]).sum())))
    diff=np.quantile([ba(Y,hit[:,4],d)-ba(Y,hit[:,6],d) for d in draws],[.025,.975])
    print(json.dumps(dict(n=len(Y),names=OLD+["soft_anchored","uniform_anchored","rotated_anchored","soft_center_only"],
                          scores=scores,folds=fold,soft_vs_rotate_ci=diff.tolist(),source_sha=SEM,ref_sha=REF)))
if __name__=="__main__":main()
