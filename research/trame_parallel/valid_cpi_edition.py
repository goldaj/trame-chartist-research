"""Resampling by the actual vintage of a known macro input (no refit)."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.cpimotor_d1_855 import states,load_macro,tr
from research.trame_parallel.valid_affine_blocks import parts,ba
PIN="8d335f9ab63ee5e014e75bf25014b9407e70f151c8b654ff9edd3991895b2d9f"

def sample(A,B,L):
    n=len(A)
    j=np.random.default_rng(20261210+L).integers(n,size=(4096,(n+L-1)//L))
    w=((j[:,:,None]+np.arange(L))%n).reshape(4096,-1)[:,:n]
    return ba(A[w].sum(1))-ba(B[w].sum(1))

def run(p,folder):
    assert sha256(p.read_bytes()).hexdigest()==PIN
    z=np.repeat([[3,4,8,7]],5,axis=0)
    assert (sample(z,z,3)==0).all()
    g,_,_=load_macro(folder)
    with np.load(p,allow_pickle=False) as d:
        t=d["t"];y=d["y"].astype(bool);p=d["prior"]
        ok,k,_=states(g,t-2*tr.DAY)
        assert len(t)==725 and ok.all() and t.max()<tr.END
        mo=t.astype("datetime64[s]").astype("datetime64[M]")
        m0,n0=np.unique(mo,return_inverse=True)
        k0,k1=np.unique(k,return_inverse=True)
        assert len(k0)==25
        pa={x:parts(y,d[x]>p) for x in ("cross","headline","base")}
    output={"n":len(t),"calendar_months":len(m0),"editions":len(k0),"days_per_edition_min_max":[int(np.bincount(k1).min()),int(np.bincount(k1).max())],
            "editions_in_multiple_months":sum(len(np.unique(mo[k1==j]))>1 for j in range(len(k0))),
            "months_with_multiple_editions":int(sum(len(np.unique(k[n0==j]))>1 for j in range(len(m0)))),
            "archive_sha256":PIN,"contrasts":{}}
    def groups(a,q):return np.stack([a[q==i].sum(0) for i in np.unique(q)])
    for name in ("base","headline"):
        output["contrasts"][name]=z={}
        for label,i in (("edition",k1),("calendar",n0)):
            A,B=groups(pa["cross"],i),groups(pa[name],i)
            for L in (1,3):
                r=sample(A,B,L)
                z[f"{label}_{L}"]=np.quantile(r,[.025,.975]).tolist()
        z["point_delta"]=float(ba(pa["cross"].sum(0))-ba(pa[name].sum(0)))
    print(json.dumps(output,indent=2,sort_keys=True))
if __name__=="__main__":run(*(Path(x) for x in sys.argv[1:]))
