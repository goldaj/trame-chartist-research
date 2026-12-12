import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from scipy.special import expit,logit
from research.token_grammar.wickchoir import read
from research.s3r_d1.compass_d1 import daily,cohort
import amp,lane
H=3600;D=86400;END=1640995200

def fp(x):return sha256(np.ascontiguousarray(x).tobytes()).hexdigest()
def pack(o,z,p):
    q=o[:,None]-H*np.arange(49,0,-1)
    j=np.searchsorted(z,q)
    k=(j[:,-1]<len(z))&(z[np.minimum(j,len(z)-1)]==q).all(1)
    assert (z[j[k,-1]]<=o[k]-H).all()
    levels=np.where(k[:,None],p[np.minimum(j,len(z)-1)],1)
    r=100*np.diff(np.log(levels),axis=1)
    blocks=r.reshape(len(r),8,6)
    return k,[np.stack([amp.signed_amp_token(100*x) for x in r[:,24:]]),
              np.stack([lane.forms(lane.letters(x[1:]))[1] for x in levels]),
              np.c_[blocks.sum(2),np.abs(blocks).sum(2)]]
def fit(o,t,y,base,z,p):
    dt,dailyprice=daily(z-H,p)
    i=cohort(dt);T=dt[i+1]; Y=dailyprice[i+1,-1]>dailyprice[i,-1]
    pool,features=pack(dt[i],z,p)
    km,V=pack(o,z,p)
    j=np.searchsorted(T,t)
    assert np.array_equal(T[j],t) and np.array_equal(Y[j],y) and np.array_equal(dt[i[j]],o)
    assert [F.shape[1] for F in features]==[12,8,16]
    m=o.astype("datetime64[s]").astype("datetime64[M]")
    out=np.tile(base,(3,1));cut=np.zeros(len(t),dtype=np.int64);maxT=cut.copy();hashes=[];ct=[]
    for mo in np.unique(m):
        start=int(mo.astype("datetime64[s]").astype(np.int64))
        tr=pool&(T<start-20*D)
        ev=km&(m==mo)
        if not ev.any():continue
        assert tr.sum()>=90 and (T[tr]<start-20*D).all()
        cut[ev]=start;maxT[ev]=T[tr].max()
        ct.append(int(tr.sum()))
        for k,(A,B) in enumerate(zip(features,V)):
            sc=StandardScaler().fit(A[tr])
            lr=LogisticRegression(C=.1,max_iter=300,tol=1e-10).fit(sc.transform(A[tr]),Y[tr])
            r=lr.decision_function(sc.transform(B[ev]))-lr.intercept_[0]
            hashes.append(fp(np.r_[sc.mean_,sc.scale_,lr.coef_.ravel(),lr.intercept_]))
            out[k,ev]=expit(logit(base[ev])+.25*np.clip(r,-1,1))
    return out,cut,maxT,hashes,ct
def main():
    for path,pin in [(amp.__file__,"0aa33ce2b54481f5ce6abe7045806502bda9d3fb7f2e8b53bbfcb9af969120b1"),(lane.__file__,"d3fdb84a4eef6b6938bee4cf95cc9f2089a0ee2cc19be3e54ebddfc97e5b8ec6")]:
        assert sha256(Path(path).read_bytes()).hexdigest()==pin
    p=Path("daily39/private_predictions.npz")
    assert sha256(p.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(p,allow_pickle=False) as f:t,y,pri,q=[f[w] for w in ("t","y","prior","additive")]
    assert len(t)==1826 and (t%86400==0).all() and t.max()<END
    o=t-D;z,x=read("H1",Path("input"),H);a=z<END;z,x=z[a],x[a]
    assert sha256(z.astype("<i8").tobytes()+x.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
    Q,cut,mt,hashes,ntrain=fit(o,t,y,q,z,x[:,3])
    first=o<1498867200
    z0=z<=max(t[first])
    R,r1,r2,hh,nn=fit(o[first],t[first],y[first],q[first],z[z0],x[z0,3])
    assert np.array_equal(Q[:,first],R) and np.array_equal(cut[first],r1) and np.array_equal(mt[first],r2) and hashes[:len(hh)]==hh
    h=(q>pri)==y
    flips=(Q>pri)!=(q>pri)
    fix=flips&~h; harm=flips&h
    w=np.where(y,.5/sum(y),.5/sum(~y)); score=lambda b:float(w@b)
    assert (mt[cut>0]<cut[cut>0]-20*D).all()
    print(json.dumps(dict(n=len(o),covered=int(sum(cut>0)),models=len(hashes),folds=len(ntrain),train_range=[min(ntrain),max(ntrain)],prefix=int(sum(first)),model_manifest_sha=sha256("".join(hashes).encode()).hexdigest(),scores=[score(h)]+[score(h^m) for m in flips],brier=[float(np.mean((k-y)**2)) for k in [q,*Q]],repairs=fix.sum(1).tolist(),harms=harm.sum(1).tolist(),vote=score(h^(flips.sum(0)>=2)),oracle=score(h|fix.any(0)),union_fixes=int(sum(fix.any(0))),union_harms=int(sum(harm.any(0))))))
    if len(__import__("sys").argv)>1:
        np.savez_compressed(__import__("sys").argv[1],t=t,origin=o,feat_last=o-H,available=o,fold_start=cut,fit_max_target=mt,fit_last_resolved=mt,encoded_ids=np.array(hashes).reshape(-1,3),y=y,pri=pri,base=q,candidates=Q)
if __name__=="__main__":main()
