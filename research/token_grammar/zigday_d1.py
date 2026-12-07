"""Measure geometric grammar transfer to held-out zigzags at daily horizon."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

from research.token_grammar.surfacetransfer_h1 import link, estimate
from research.token_grammar.factortoken_h1 import bits

PROTOCOL="f2d59a7f2c64c9bff7e4ac374eb11451682af398"

def encode(a):
    s=np.sign(np.round(a.reshape(-1,4,3,2).sum(3),12)).astype(int)+1
    surface=s @ np.array([9,3,1])
    path=np.cumsum(a,axis=2)
    choose=np.argmax(np.round(np.abs(path),12),axis=2)
    shape=np.sign(np.take_along_axis(path,choose[:,:,None],axis=2)[:,:,0]).astype(int)+1
    hidden=np.isin(surface,[20,6]).any(1)
    return surface,shape,hidden

def check():
    a=np.array([[[3,-1,2],[-3,1,-2],[1,1,1],[-1,-1,-1]],[[2,1,-1],[-2,-1,1],[1,1,1],[-1,-1,-1]]],float)
    a=np.repeat(a/2,2,axis=2)
    s,g,h=encode(a)
    np.testing.assert_array_equal(h,[True,False])
    for u,v in zip(encode(a*8),[s,g,h]): np.testing.assert_array_equal(u,v)
    assert np.isin(link(s,27)[0,:2],link(s,27)[1]).sum()==0
    tr.check()

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    r,ok=tr.take(ht,hx[:,3],t-tr.DAY,tr.H1,24)
    surface,shape,hidden=encode(r.reshape(-1,4,6))
    modes=dict(cross=(link(shape,3),3),bag=(link(shape,3,False),3),surface=(link(surface,27),27))
    pred={key:q.copy() for key in ("base",*modes)}
    covered={key:np.zeros((len(t),3),bool) for key in modes}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&~hidden&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,(z,v) in modes.items(): pred[key][ev],covered[key][ev]=estimate(z,v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    new=adj&hidden; old=adj&~hidden
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                repairs_damages=repair,
                transition_coverage={k:dict(novel=float(v[new].mean()),other=float(v[old].mean())) for k,v in covered.items()},
                logscore_bits={key:bits(y,v) for key,v in pred.items()},
                pooled=summary(t,y,p,pred),
                novel=summary(t[new],y[new],p[new],{k:v[new] for k,v in pred.items()}),
                other=summary(t[old],y[old],p[old],{k:v[old] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,hidden=hidden,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
