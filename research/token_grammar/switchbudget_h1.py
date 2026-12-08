"""H1-520: audit binary switch capacity without learning or using reserve."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="50a06d61fdf91f008e14ed80bc34c6187a56de8f"
def bitkey(v):return np.packbits(v).tobytes()
def minimal(weights,gap):
    if gap<=0:return 0
    s=np.cumsum(np.sort(weights)[::-1])
    i=int(np.searchsorted(s,gap-1e-12))
    return i+1 if i<len(s) else None
def check():
    a=np.array([True,False,True]);b=bitkey(a)
    assert len({b,bitkey(a.copy()),bitkey(~a)})==2
    assert minimal(np.array([.1,.2,.3]),.30)==1
    assert minimal(np.array([.1,.2,.3]),.31)==2
    assert minimal(np.array([.1,.2,.3]),.61) is None
def run(root):
    check();dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    base=q>p;families={};seen=set();probs=[];support=[]
    for i in range(507,520):
        path=Path(f"exotic{i}/a/private_predictions.npz");f=np.load(path)
        for k,r in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(f[k],r)
        s=f["cross"];d=(s>p)!=base;key=bitkey(d)
        fam=dict(source_sha256=sha256(path.read_bytes()).hexdigest(),changed=int(d.sum()),duplicate=key in seen)
        families[str(i)]=fam
        if key in seen:continue
        seen.add(key);probs.append(s);support.append(d)
    m=np.asarray(probs);d=np.asarray(support);n=d.sum(0)
    cls=np.bincount(y.astype(int),minlength=2);weights=.5/cls[y.astype(int)]
    ba=float(weights[base==y].sum());target=.60
    if n.max():
        alt=np.where(n>0,(m*d).sum(axis=0)/np.maximum(n,1),q)
        np.testing.assert_equal((alt>p)!=base,n>0)
    else:alt=q.copy()
    stats={};pred={}
    for k in sorted({1,2,3,len(seen)//2+1,len(seen)}):
        mask=n>=k;good=mask&(base!=y);harm=mask&(base==y)
        pred[k]=np.where(mask,alt,q)
        stats[k]=dict(flips=int(mask.sum()),repairs=np.bincount(y[good].astype(int),minlength=2).tolist(),
          harms=np.bincount(y[harm].astype(int),minlength=2).tolist(),
          veto_oracle_ba=ba+float(weights[good].sum()),ba=ba+float(weights[good].sum()-weights[harm].sum()),
          brier=float(np.mean((pred[k]-y)**2)))
    out=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,class_counts=cls.tolist(),families=families,distinct=len(seen),ref_ba=ba,
      smallest_repairs_all=minimal(weights[base!=y],target-ba),
      smallest_repairs_supported=minimal(weights[(base!=y)&(n>0)],target-ba),
      thresholds=stats,majority=summary(t,y,p,{"base":q,"cross":pred[len(seen)//2+1]}))
    root.mkdir(exist_ok=True,parents=True)
    (root/"metrics.json").write_text(json.dumps(out,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
