"""H1-710: frozen vote stability audit, no selection."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar.wickchoir import summary
from research.token_grammar import triscope as tr
PROTOCOL="2501a9c585caf6835268f574bb885a1188a598ff"
IDS=(702,704,705,706,707)
def votes(p,q,f):
    opp=(f>p)!=(q>p)
    switch=opp.sum(0)>=4
    return np.where(switch,(f*opp).sum(0)/np.maximum(1,opp.sum(0)),q)
def counts(y,b,p):
    d=np.where(p==y,1,0)-np.where(b==y,1,0)
    return {k:dict(n=int(g.sum()),repairs=int((g&(d>0)).sum()),harms=int((g&(d<0)).sum()),
             contribution=float(d[g].sum()/max(1,g.sum())/2))
        for k,g in (("up",y),("nonup",~y))}
def ba(y,b):
    return float(((y&b).sum()/y.sum()+(~y&~b).sum()/(~y).sum())/2)
def check():
    y=np.array([True,False,True,False]);base=np.array([True,True,True,False]);new=~base
    assert sum(v["contribution"] for v in counts(y,base,new).values())==ba(y,new)-ba(y,base)
    q=np.array([.59,.48]);p=np.full(2,.5);f=np.tile([.3,.7],(5,1))
    v=votes(p,q,f)
    f[:,1]*=0
    assert votes(p,q,f)[0]==v[0]
def run(out):
    check();dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"));y=y.astype(bool)
    assert len(t)==43800 and t.max()<tr.END
    f=[];archives={}
    for i in (*IDS,708):
        path=Path(f"exotic{i}/a/private_predictions.npz")
        archives[i]=sha256(path.read_bytes()).hexdigest()
        with np.load(path,allow_pickle=False) as x:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):
                np.testing.assert_array_equal(x[k],v)
            if i==708:old=x["vote"]
            else:f.append(x["cross"])
    f=np.stack(f);pred=votes(p,q,f);np.testing.assert_equal(pred,old)
    v=pred>p;b=q>p;groups=counts(y,b,v)
    assert abs(sum(g["contribution"] for g in groups.values())-(ba(y,v)-ba(y,b)))<1e-14
    yr=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    by={}
    for yy in np.unique(yr):
        k=yr==yy
        by[int(yy)]=dict(delta=ba(y[k],v[k])-ba(y[k],b[k]),
            delta_without=ba(y[~k],v[~k])-ba(y[~k],b[~k]),classes=counts(y[k],b[k],v[k]))
    omit={}
    for j,k in enumerate(IDS):
        a=votes(p,q,np.delete(f,j,axis=0))>p
        omit[k]=dict(delta=ba(y,a)-ba(y,b),changes_from_vote=int((a!=v).sum()),classes=counts(y,b,a))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,archives=archives,classes=groups,by_year=by,leave_one_out=omit,
      pooled=summary(t,y,p,dict(base=q,cross=pred)))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
