"""Measure geometric grammar transfer to held-out zigzag surface forms."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

PROTOCOL="ceb396c0dddb94f08b9db1294783384aad929653"

def encode(a):
    s=np.sign(a).astype(int)+1
    surface=s @ np.array([9,3,1])
    path=np.cumsum(a,axis=2)
    choose=np.argmax(np.round(np.abs(path),12),axis=2)
    shape=np.sign(np.take_along_axis(path,choose[:,:,None],axis=2)[:,:,0]).astype(int)+1
    hidden=np.isin(surface,[20,6]).any(1)
    return surface,shape,hidden

def link(x,v,ordered=True):
    a=x[:,:-1];b=x[:,1:]
    if ordered: return a*v+b
    return np.minimum(a,b)*v+np.maximum(a,b)

def estimate(z,v,q,y,train,ev):
    k=z[train].ravel()
    c=np.bincount(k,minlength=v*v)
    value=np.bincount(k,weights=np.repeat(y[train]-q[train],z.shape[1]),minlength=v*v)/(c+60)
    index=z[ev]
    return np.clip(q[ev]+.5*value[index].mean(1),0,1),c[index]>0

def check():
    a=np.array([[[3,-1,2],[-3,1,-2],[1,1,1],[-1,-1,-1]],[[2,1,-1],[-2,-1,1],[1,1,1],[-1,-1,-1]]],float)
    s,g,h=encode(a)
    np.testing.assert_array_equal(h,[True,False])
    for u,v in zip(encode(a*8),[s,g,h]): np.testing.assert_array_equal(u,v)
    assert np.isin(link(s,27)[0,:2],link(s,27)[1]).sum()==0
    tr.check()

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    r,ok=tr.take(ht,hx[:,3],t-tr.H1,tr.H1,12)
    surface,shape,hidden=encode(r.reshape(-1,4,3))
    modes=dict(cross=(link(shape,3),3),bag=(link(shape,3,False),3),surface=(link(surface,27),27))
    pred={key:q.copy() for key in ("base",*modes)}
    covered={key:np.zeros((len(t),3),bool) for key in modes}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&~hidden&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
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
                pooled=summary(t,y,p,pred),
                novel=summary(t[new],y[new],p[new],{k:v[new] for k,v in pred.items()}),
                other=summary(t[old],y[old],p[old],{k:v[old] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,hidden=hidden,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
