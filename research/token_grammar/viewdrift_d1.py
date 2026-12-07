"""Daily transfer of the slow-state attention diagnostic."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, attentiontape_h1 as en, attentionbiling_d1 as fr
from research.token_grammar.wickchoir import summary

PROTOCOL="9bddb1dff04aee5cb24b99b8f6f1222035269d28"
from research.token_grammar.viewdrift_h1 import payload, windows, check, PINS

def main(out):
    check(); root=Path(".")
    dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    base,x=payload(root)
    obs,ok,ids=windows(t-tr.DAY,base,x)
    m=tr.month(t); pred={k:q.copy() for k in ("base",*obs)}; adj=np.zeros(len(t),bool)
    for d in np.unique(m):
        now=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<now-20*tr.DAY); ev=ok&(m==d)
        if train.sum()<90 or np.unique(ids[train]).size<30 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                attention_pins=PINS,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                distinct_adjusted_source_days=int(np.unique(ids[adj]).size),
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:z[adj] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
    print(json.dumps(result["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    main(p.parse_args().out)
