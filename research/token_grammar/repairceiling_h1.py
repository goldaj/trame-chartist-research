"""H1-681: fixed-membership complementarity audit."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="0e69841a9091f7775b5981a5deabf9803be9ffe4"
IDS=(670,672,673,676,677,678,679,680)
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
    avg=(q+f.sum(0))/9
    votes=dec.sum(0)
    s=np.sign(votes-4)
    majority=np.where(s==0,q,np.clip(p+s*np.abs(f-p).mean(0),0,1))
    np.testing.assert_equal(majority>p,np.where(s==0,call,s>0))
    def changes(v):
        a=v>p;diff=a!=call
        return [int((diff&(a==y)).sum()),int((diff&(a!=y)).sum())]
    totals=r.sum(0)
    years=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,archives=archives,individual_repair_counts=dict(zip(IDS,r.sum(1).tolist())),
      exclusive_repairs=dict(zip(IDS,(r&(totals==1)).sum(1).tolist())),
      repair_union=int((totals>0).sum()),oracle_ba=score(y,oracle_decs),
      subset_by_year={int(k):dict(n=int((years==k).sum()),repaired=int(((totals>0)&(years==k)).sum()),
          maximum_ba=score(y[years==k],oracle_decs[years==k])) for k in np.unique(years)},
      changes=dict(mean=changes(avg),majority=changes(majority)),pooled=summary(t,y,p,dict(base=q,cross=avg,majority=majority)))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,base=q,cross=avg,majority=majority)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
