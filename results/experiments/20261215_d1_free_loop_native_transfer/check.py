from pathlib import Path
import hashlib,json
import numpy as np
from research.token_grammar.wickchoir import read,bars
from research.token_grammar.triscope import fit
H=86400
f=Path("daily39/private_predictions.npz")
ref="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
assert hashlib.sha256(f.read_bytes()).hexdigest()==ref
t,y,p,q=[np.load(f)[k] for k in ("t","y","prior","additive")]
end=1640995200
assert len(t)==1826 and t.max()<end
s,X=read("H1",Path("input"),3600);k=s<end;s,X=s[k],X[k];pin="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
assert hashlib.sha256(s.astype("<i8").tobytes()+X.astype("<f8").tobytes()).hexdigest()==pin
ht,hx=bars(s,X,H,3600);D=dict(zip(ht,hx[:,3]));o=t-H
np.testing.assert_equal(np.array([D[b]>D[a] for a,b in zip(o,t)]),y)
def take(o,D):
    A=[]
    for O in o:
        keys=O-H*np.arange(10,-1,-1)
        if all(d in D for d in keys):A.append(np.diff(np.log([D[d] for d in keys])))
        else:A.append([np.nan]*10)
    return np.array(A)
R=take(o,D);ok=np.isfinite(R[:,0])
i=np.flatnonzero(ok)[0]
mut={k:(p*2 if k>o[i] else p) for k,p in D.items()}
np.testing.assert_equal(R[i],take(o[i:i+1],mut)[0])
sub=D.copy();del sub[o[i]-H];assert np.isnan(take(o[i:i+1],sub)).all()
def word(w):
    x=0;a=[0];last={0:0};v=[None,None]
    for i,k in enumerate(w,1):
        x+=k;a.append(x)
        if x in last:
            q=[v0-x for v0 in a[last[x]+1:i]]
            if q:
                s=sum(q);g=int(s>0)-int(s<0)
                if v[1] is None:v[1]=g
                if v[0] is None and min(q)<0<max(q):v[0]=g
        last[x]=i
    return [v0 or 0 for v0 in v]
assert word([-1,2,1,-2])[0]==1
assert word([-1,1,1,-1])[0]==0
B=np.c_[R[:,-1],R[:,-3:].sum(1),R.sum(1),R.std(1)]
year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
arm=("TWIN","returns","free","strict","rotation_free")
out={k:q.copy() for k in arm}; nz=np.zeros((len(t),3),bool);trained={}
for yr in range(2017,2022):
    k=int(np.datetime64(str(yr),"s").astype(int));tr=ok&(t<k-20*H);ev=ok&(year==yr)
    trained[yr]=int(sum(tr))
    if tr.sum()<90 or not np.any(ev):continue
    V=np.nan_to_num(R[:,-8:],nan=0);threshold=np.median(np.abs(V[tr]))
    W=np.sign(V).astype(int)*(1+(np.abs(V)>threshold))
    F=np.array([word(w) for w in W.tolist()]);G=np.array([word(w) for w in np.roll(W,3,axis=1).tolist()])
    nz[ev]=np.c_[F[:,1]!=0,F[:,0]!=0,G[:,1]!=0][ev]
    for tag,x in zip(arm[1:],[B,np.c_[B,F[:,1]],np.c_[B,F[:,0]],np.c_[B,G[:,1]]]):
        out[tag][ev]=fit(x,q,y,tr,ev)
K=(q>p)==y;mo=t.astype("datetime64[s]").astype("datetime64[M]")
groups=[np.flatnonzero(mo==j) for j in np.unique(mo)]
rg=np.random.default_rng(20261215)
boot=[np.concatenate([groups[i] for i in rg.integers(len(groups),size=len(groups))]) for _ in range(1000)]
def ba(h,z):return float((h[z].mean()+h[~z].mean())/2)
res={}
base=(out["returns"]>p)==y
for k,Q in out.items():
    B=(Q>p)==y
    res[k]=dict(ba=ba(B,y),brier=float(np.square(Q-y).mean()),repairs=int(sum(B&~K)),harms=int(sum(K&~B)),
        ci_pp=(100*np.quantile([ba(B[d],y[d])-ba(K[d],y[d]) for d in boot],[.025,.975])).tolist(),
        ci_vs_returns_pp=(100*np.quantile([ba(B[d],y[d])-ba(base[d],y[d]) for d in boot],[.025,.975])).tolist())
print(json.dumps(dict(n=len(y),eligible=int(sum(ok)),eligible_by_fit=trained,nonzero_tokens=nz.sum(0).tolist(),
    ref=ref,source=pin,scores=res),indent=2))
