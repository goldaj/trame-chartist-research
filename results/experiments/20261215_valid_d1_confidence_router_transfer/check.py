import sys,json,hashlib
from pathlib import Path
import numpy as np
from sklearn.metrics import balanced_accuracy_score
checks=('a4b10e4c280b3aa769d9670172ee51ec592d7ab07df883896f23e30341443a04','b256806cc32884ba4147b05f22a9c5f908698b8b2b1e34c6579a2536ea8f9ca6')
paths=sys.argv[4:];del sys.argv[4:]
def run(path,sha):
    src=Path(path).read_bytes().rstrip(b'\n')+b'\n'
    assert hashlib.sha256(src).hexdigest()==sha
    d={};exec(compile(src.decode().split("out={'n_train'",1)[0],path,'exec'),d);return d
def route(t,M,p):
    margin=np.abs(M-p[:,None]); now=np.argmax(margin,axis=1)
    J={int(s):int(i) for i,s in enumerate(t)}
    lag=np.array([now[J[s-7*86400]] if s-7*86400 in J else 0 for s in t])
    return now,lag
q=np.arange(1,10)*86400;f=np.tile([.55,.2,.6],(9,1));th=np.full(9,.5)
a0,b0=route(q,f,th)
assert a0[0]==1 and b0[0]==0 and b0[7]==1
f[-1]=[.99,.49,.5]
a1,b1=route(q,f,th)
np.testing.assert_equal(a1[:-1],a0[:-1]);np.testing.assert_equal(b0,b1)

d,e=(run(p,h) for p,h in zip(paths,checks))
for k in ('t','o','y','p','base'):np.testing.assert_equal(d[k],e[k])
t=d['o'];p=d['p'];y=d['y'];M=np.stack([d['base'],d['arms']['ordinal'],e['arms']['volume_anchor']],axis=1)
a,b=route(t,M,p);ix=np.arange(len(t));s=M>p[:,None]
# Median probability realizes majority at a common threshold.
arms=dict(TWIN=M[:,0],maximum_margin=M[ix,a],lagged_identity=M[ix,b],majority=np.median(M,axis=1))
out={}
for yr in (2020,2021):
    m=d['years']==yr;Y=y[m];B=s[m,0]==Y;O=(s[m]==Y[:,None]).any(1)
    W=np.where(Y,.5/sum(Y),.5/sum(~Y));assert abs(W.sum()-1)<1e-12
    _,g=np.unique(t[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    jj=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[jj].sum(1)
    jj,ds=jj[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,Wp in arms.items():
        w=Wp[m];hit=(w>p[m])==Y;dk=hit.astype(int)-B.astype(int)
        num=np.stack([np.bincount(g,weights=dk*Y),np.bincount(g,weights=dk*~Y)],axis=1)
        R[k]=dict(ba=float(W[hit].sum()),brier=float(np.square(w-Y).mean()),fix=int(sum(dk==1)),harm=int(sum(dk==-1)),
                net_oracle_fraction=float(np.dot(W,dk)/W[O&~B].sum()),
                gross_correction_fraction=float(W[dk==1].sum()/W[O&~B].sum()),
                ci_pp=(100*np.quantile((num[jj].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out[yr]=dict(n=int(sum(m)),max_margin_assign=np.bincount(a[m],minlength=3).tolist(),scores=R)
print(json.dumps(out,indent=2))
