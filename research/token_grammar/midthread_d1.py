"""Robust within-packet prices without relabeling."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
DAY=tr.DAY
END=tr.END
PROTOCOL="1b49048b6b4da76cb40481eca7ec0e7a0bda2c3e"

def packets(p):
    z=p.reshape(-1,8,3)
    out={}
    for k,v in (("cross",np.median(z,axis=2)),("end",z[:,:,-1]),("first",z[:,:,0])):
        out[k]=tr.glyph(np.round(np.log(v[:,1:]/v[:,:-1]),12))
    return out

def test():
    tr.check()
    p=np.repeat(np.arange(1.,9.),3)[None,:]
    q=p.copy()
    q[0,-1]*=17
    np.testing.assert_array_equal(packets(p)["cross"],packets(q)["cross"])
    assert not np.array_equal(packets(p)["end"],packets(q)["end"])
    np.testing.assert_array_equal(packets(p)["cross"],packets(p*11)["cross"])

def run(folder,out):
    test()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    o=t-DAY
    assert len(t)==1826 and t.max()<END
    ht,hp,_=tr.read("H1",folder)
    ht=ht+3600
    want=o[:,None]-np.arange(23,-1,-1)*3600
    k=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    ok=(ht[k]==want).all(1)
    obs=packets(hp[k])
    predictions={k:q.copy() for k in ("base",*obs)}
    month=tr.month(t)
    joined=np.zeros(len(t),bool)
    for m in np.unique(month):
        cut=int(m.astype("datetime64[s]").astype(int))
        trn=ok&(t<cut-20*DAY)
        ev=ok&(month==m)
        if trn.sum()<90 or not ev.any(): continue
        joined|=ev
        for k,v in obs.items(): predictions[k][ev]=tr.fit(v,q,y,trn,ev)
    assert joined.any() and all(np.array_equal(z[~joined],q[~joined]) for z in predictions.values())
    err=0
    assert err<1e-12
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,reference_sha256=ref,
           valid=int(ok.sum()),adjustable=int(joined.sum()),
           pooled=summary(t,y,p,predictions),matched=summary(t[joined],y[joined],p[joined],{k:z[joined] for k,z in predictions.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=joined,**predictions)
    print(json.dumps(r["pooled"]["scores"]))

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    a=p.parse_args()
    run(a.data,a.out)
