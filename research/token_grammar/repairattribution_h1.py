"""H1-701: attribute incremental retrospective repairs to actual input."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="3ebf49e554d18552b2f512dde6d24d13ff35cc53"
OLD=(670,672,673,676,677,678,679,680)
def score(y,a):
    return float(((y&a).sum()/y.sum()+((~y)&(~a)).sum()/(~y).sum())/2)
def compare(y,q,dec,unanimous,prev,control):
    diff=dec!=q;wins=diff&(q!=y);loss=diff&(q==y)
    x=wins&~prev
    return dict(ba=score(y,dec),flips=int(diff.sum()),wins=int(wins.sum()),losses=int(loss.sum()),
      unanimous_wins=int((wins&unanimous).sum()),unanimous_losses=int((loss&unanimous).sum()),
      novel_wins=int(x.sum()),overlap_ohlc=int((wins&control).sum()),
      novel_overlap_ohlc=int((x&control).sum()),novel_unique_ohlc=int((x&~control).sum()),
      oracle=score(y,np.where(prev|wins,y,q)))
def check():
    y=np.array([True,False,True,False]);q=np.array([False,True,True,False])
    res=compare(y,q,~q,np.array([False,True,True,True]),np.array([True,False,False,False]),np.array([True,False,False,False]))
    assert [res[k] for k in ("wins","losses","unanimous_wins","unanimous_losses","novel_unique_ohlc","oracle")]==[2,2,1,2,1,1.]
def run(out):
    check();dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"));y=y.astype(bool)
    assert len(t)==43800 and t.max()<tr.END
    arch={}
    def read(i,keys):
        path=Path(f"exotic{i}/a/private_predictions.npz")
        arch[i]=sha256(path.read_bytes()).hexdigest()
        with np.load(path,allow_pickle=False) as x:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):
                np.testing.assert_array_equal(x[k],v)
            return [x[k] if k=="adjustable" else x[k]>p for k in keys]
    base=q>p;old=np.array([read(i,["cross"])[0] for i in OLD])
    unanimous=(old==base).all(0);prev=(~unanimous)&(base!=y)
    assert prev.sum()==1371
    a,b,c,d,eligible=read(682,["cross","first","margins","shift","adjustable"])
    e,f,g=read(700,["cross","uniform","rotated"])
    control=(c!=base)&(base!=y)
    variants=dict(strict=a,first=b,ohlc=c,shift=d,volume=e,uniform=f,rotated_vol=g)
    assert np.all((a==base)|eligible)
    rows={k:compare(y,base,v,unanimous,prev,control) for k,v in variants.items()}
    for k in rows:assert rows[k]["novel_wins"]==rows[k]["unanimous_wins"]
    assert rows["strict"]["novel_wins"]==311
    rng=np.random.default_rng(20261208);mo=tr.month(t);groups=[]
    for m in np.unique(mo):
        for v in (False,True):
            ix=np.flatnonzero((mo==m)&(base==v)&eligible)
            n=int((a[ix]!=base[ix]).sum())
            if n:groups.append((ix,n))
    samples={k:[] for k in ("novel_wins","unanimous_losses","oracle")}
    for _ in range(200):
        b=base.copy()
        for ix,n in groups:b[rng.choice(ix,n,replace=False)]=not bool(base[ix[0]])
        assert np.sum(b!=base)==rows["strict"]["flips"]
        z=compare(y,base,b,unanimous,prev,control)
        for k in samples:samples[k].append(z[k])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,archives=arch,base=score(y,base),origins=len(t),old_union=int(prev.sum()),
      old_oracle=score(y,np.where(prev,y,base)),unanimous=int(unanimous.sum()),rows=rows,
      strict_disagreement_ohlc=int((a!=c).sum()),draws=200,seed=20261208,
      random_quantiles={k:np.quantile(v,[.05,.5,.95]).tolist() for k,v in samples.items()})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
