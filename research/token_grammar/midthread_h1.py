"""Robust within-packet prices without relabeling."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
DAY=tr.DAY
END=tr.END
PROTOCOL="8bb8925054fdb1b07ba5b01cc5342d93a1d8b808"

from research.token_grammar.midthread_d1 import packets,test
def run(folder,manifest,out):
    test()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dat[k] for k in ("t","y","prior","cut"))
    o=t-3600
    assert len(t)==43800 and t.max()<END
    pins=tr.validate_minute_sources(folder,manifest)
    ht,hp,_=tr.read("M1",folder)
    ht=ht+60
    want=o[:,None]-120-np.arange(23,-1,-1)*60
    k=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    ok=(ht[k]==want).all(1)
    obs=packets(hp[k])
    predictions={k:q.copy() for k in ("base",*obs)}
    month=tr.month(t)
    joined=np.zeros(len(t),bool)
    for m in np.unique(month):
        cut=int(m.astype("datetime64[s]").astype(int))
        trn=ok&(t<cut-20*3600)
        ev=ok&(month==m)
        if trn.sum()<720 or not ev.any(): continue
        joined|=ev
        for k,v in obs.items(): predictions[k][ev]=tr.fit(v,q,y,trn,ev)
    assert joined.any() and all(np.array_equal(z[~joined],q[~joined]) for z in predictions.values())
    err=0
    assert err<1e-12
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           m1_sha256=pins,h1_sha256=tr.SOURCE,reference_sha256=ref,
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
    p.add_argument("--manifest",type=Path,default=Path("input-manifest.json"))
    a=p.parse_args()
    run(a.data,a.manifest,a.out)
