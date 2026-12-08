"""H1-690: complementarity of all four next H1 primary arms."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="9be7e305d4f02511b73f33586994b39c0de2b1f7"
OLD=(670,672,673,676,677,678,679,680)
NEW=(682,683,686,689)
IDS=OLD+NEW
def score(y,a):
    return float(((y&a).sum()/y.sum()+((~y)&(~a)).sum()/(~y).sum())/2)
def oracle(y,q,dec):
    repairs=(dec==y[None,:])&(q!=y)[None,:]
    return np.where(repairs.any(0),y,q),repairs
def check():
    y=np.array([True,False,True,False]);q=np.array([False,True,True,True])
    a=np.array([[True,True,False,True],[False,False,False,True]])
    x,r=oracle(y,q,a)
    assert score(y,x)==.75 and r.sum()==2 and (x[:2]==y[:2]).all() and x[2]
def run(out):
    check();dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"));y=y.astype(bool)
    assert len(t)==43800 and t.max()<tr.END
    f=[];archives={}
    for i in IDS:
        path=Path(f"exotic{i}/a/private_predictions.npz")
        archives[i]=sha256(path.read_bytes()).hexdigest()
        with np.load(path,allow_pickle=False) as x:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):
                np.testing.assert_array_equal(x[k],v)
            f.append(x["cross"])
    f=np.stack(f);dec=f>p;call=q>p
    oracle_decs,r=oracle(y,call,dec)
    m=len(OLD);prev=r[:m].any(0);incoming=r[m:].any(0)
    old=json.loads(Path("exotic681/a/metrics.json").read_text())
    assert prev.sum()==old["repair_union"] and np.isclose(score(y,np.where(prev,y,call)),old["oracle_ba"],rtol=0,atol=1e-14)
    avg=(q+f.sum(0))/(len(IDS)+1)
    flip=((dec[m:]!=call).all(0))&((dec[:m]!=call).any(0))
    gate=np.where(flip,f[m:].mean(0),q)
    np.testing.assert_array_equal(gate>p,call^flip)
    def changes(v):
        a=v>p;diff=a!=call
        return [int((diff&(a==y)).sum()),int((diff&(a!=y)).sum())]
    totals=r.sum(0)
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,archives=archives,individual_repair_counts=dict(zip(IDS,r.sum(1).tolist())),
      exclusive_repairs=dict(zip(IDS,(r&(totals==1)).sum(1).tolist())),
      repair_union=int((totals>0).sum()),oracle_ba=score(y,oracle_decs),
      old_repair_union=int(prev.sum()),old_oracle_ba=old["oracle_ba"],
      new_union=int(incoming.sum()),new_distinct_from_old=int((incoming&~prev).sum()),
      distinct_from_old_by_new=dict(zip(NEW,(r[m:]&~prev).sum(1).tolist())),gate_overrides=int(flip.sum()),
      subset_by_year={int(k):dict(n=int((years==k).sum()),repaired=int(((totals>0)&(years==k)).sum()),
          maximum_ba=score(y[years==k],oracle_decs[years==k])) for k in np.unique(years)},
      changes=dict(mean=changes(avg),gate=changes(gate)),pooled=summary(t,y,p,dict(base=q,cross=avg,gate=gate)))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,base=q,cross=avg,gate=gate)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
