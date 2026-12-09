"""D1-656: descriptive upper bound for registered daily forecasts."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PINS={"analogues":639,"scale_transfer":650,"age":652,"weighting":653,"volume_boundary":655}
PROTOCOL="45beb6b279c309cec38a40cf734a39749bf2a872"
def ba(y,ok):
    return float((ok[y].mean()+ok[~y].mean())/2)
def compare(y,base,p):
    corr=p==y;bc=base==y;good=corr.sum(0)
    upper=ba(y,bc|(good>0));baseba=ba(y,bc);errors=~bc
    maj=p.sum(0)>=3
    un=np.where(p.all(0),True,np.where((~p).all(0),False,base))
    assert upper>=baseba and upper>=ba(y,maj==y) and upper>=ba(y,un==y)
    return dict(n=len(y),scores=dict(base=baseba,majority=ba(y,maj==y),unanimity=ba(y,un==y),oracle=upper),
        recoverable_fraction=float((good[errors]>0).mean()),
        gain_needed_ratio=(.70-baseba)/(upper-baseba) if upper>baseba else None,
        n_distinct=len({np.packbits(x).tobytes() for x in np.vstack((base,p))}),
        errors_per_alternative_count=np.bincount(good[errors],minlength=6).tolist(),
        unique_repairs={k:int((errors&(good==1)&b).sum()) for k,b in zip(PINS,corr)},
        individual={k:ba(y,c) for k,c in zip(PINS,corr)})
def check():
    y=np.array([0,0,0,1],bool);b=np.array([0,0,1,0],bool)
    p=np.repeat([b],5,axis=0);p[0,2]=False;p[1,3]=True
    s=compare(y,b,p)
    assert np.isclose(s["scores"]["base"],1/3) and s["scores"]["oracle"]==1
    assert s["errors_per_alternative_count"]==[0,2,0,0,0,0] and s["n_distinct"]==3
def run(out):
    check();p=[];adj=[];hashes={};base={}
    for k,i in PINS.items():
        path=Path(f"daily{i}/a/private_predictions.npz");hashes[k]=sha256(path.read_bytes()).hexdigest()
        with np.load(path,allow_pickle=False) as z:
            fields=("t","y","prior","base")
            if not base:base={f:z[f] for f in fields}
            else:
                for f in fields:assert base[f].tobytes()==z[f].tobytes(),f
            assert np.isfinite(z["cross"]).all()
            a=z["adjustable"].astype(bool)
            assert np.array_equal(z["cross"][~a],z["base"][~a])
            p.append(z["cross"]>base["prior"]);adj.append(a)
    t,y,pr,q=(base[k] for k in ("t","y","prior","base"))
    assert len(t)==1826 and np.all(np.diff(t)>0) and t.max()<tr.END
    y=y.astype(bool);b=q>pr;p=np.stack(p);sel=np.logical_and.reduce(adj)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      archive_sha256=hashes,pooled=compare(y,b,p),shared=compare(y[sel],b[sel],p[:,sel]))
    out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
