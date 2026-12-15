import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
p=Path(sys.argv.pop(1));q=Path(sys.argv.pop(1));r=Path(sys.argv.pop(1));mt=Path(sys.argv.pop(1));bz=Path(sys.argv.pop(1))
pins=["806e7c81b232b5c41d77fa71418ca786813759dc9db08e2affa6ce4b46f2ce2a","717e6306cd25701cb4a976f1d38f0b1c11dce5a2e62c113ea1bbc401f6f2b15e","257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c"]
assert [hashlib.sha256(i.read_bytes()).hexdigest() for i in [p,q,r]]==pins
tweaks=[("    assert len(k)==43800", "    globals()['bundle']=(t,y,pri,Q[0],Q[4])\n    assert len(k)==43800"),None,None]
def run(f,args,x):
    save=sys.argv;sys.argv=[str(f),*args];s=f.read_text()
    if x is not None:
        a,b=x;assert s.count(a)==1;s=s.replace(a,b)
    Z={"__name__":"__main__","__file__":str(f)}
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(s,str(f),"exec"),Z)
    sys.argv=save
    return Z
A=run(p,[],tweaks[0]);B=run(q,[str(mt),"exotic54/private_predictions.npz"],None);C=run(r,[str(bz),"exotic54/private_predictions.npz"],None)
t,y,pri,base,V=A["bundle"]
for k,b in zip(("t","y","p","q"),(t,y,pri,base)):np.testing.assert_equal(B[k],b)
for k,b in zip(("t","y","p","base"),(t,y,pri,base)):np.testing.assert_equal(C[k],b)
K=base>pri;g=K==y;E=np.c_[V,B["P"]["centres"],C["arms"]["size"]]>pri[:,None];F=E!=K[:,None]
H=E==y[:,None];R=H&~g[:,None]
Y=(t-3600).astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
M=(t-3600).astype("datetime64[s]").astype("datetime64[M]")
tr=(Y==2020)&(t<1609459200-86400)&B["ok"]&C["ok"];te=(Y==2021)&B["ok"]&C["ok"]
assert sum(tr)>8000 and sum(te)>8000
def weights(yy):return np.where(yy,.5/yy.sum(),.5/(~yy).sum())
w=weights(y[tr]);w1=weights(y[te])
idx=sorted(range(E.shape[1]),key=lambda j:(-float(w@H[tr,j]),j))[:2]
div=[];U=np.zeros(sum(tr),bool)
for _ in range(2):
    j=max((k for k in range(E.shape[1]) if k not in div),key=lambda j:(float(w@(R[tr,j]&~U)),-j))
    div.append(j);U|=R[tr,j]
b=float(w1@g[te]);h=R[te];d=F[te][:,div];v=d.any(1);m=M[te];s=K[te];gain=w1*~g[te]
Z=np.zeros(512);rng=np.random.default_rng(20261215)
for mo in np.unique(m):
    for k in (False,True):
        J=np.flatnonzero((m==mo)&(s==k))
        if not len(J):continue
        L=np.array([gain[J]@np.roll(v[J],z) for z in range(len(J))]);Z+=L[rng.integers(len(J),size=len(Z))]
obs=float(gain@v)
out=dict(pins=pins,ids=["tree_residual","effort_centroid","binance_size"],train=int(sum(tr)),test=int(sum(te)),
 base=b,individual=[float(w1@z) for z in H[te].T],accuracy_pair=idx,diversity_pair=div,
 single=[b+float(w1@z) for z in h.T],pairs={f"{i}-{j}":b+float(w1@h[:,[i,j]].any(1)) for i,j in [(0,1),(0,2),(1,2)]},full=b+float(w1@h.any(1)),
 selected_diversity=b+obs,selected_accuracy=b+float(w1@h[:,idx].any(1)),
 exclusive=(h&(h.sum(1)==1)[:,None]).sum(0).tolist(),paired_corrections=int(sum(h[:,div].any(1))),
 placebo_ge=int(sum(Z>=obs-1e-12)),placebo_gain_q=np.quantile(Z,[.025,.5,.975]).tolist())
print(json.dumps(out,indent=2))
