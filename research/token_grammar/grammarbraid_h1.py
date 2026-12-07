"""Simultaneous rupture and repetition parsers; measure their token-level braid."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary
from research.token_grammar.factortoken_h1 import join,bits
from research.token_grammar.grammarshift_h1 import scan,check as prefix_check

PROTOCOL="7a4aac8211da83b0d9cd8f66aa8ee74050819d22"

def interaction(u,age,v,aged):
    end0=-age
    end1=-aged
    start0=end0-4*u[:,1]
    start1=end1-4*v[:,1]
    agree=np.maximum(0,np.minimum(end0,end1)-np.maximum(start0,start1))/np.maximum(np.maximum(end0,end1)-np.minimum(start0,start1),1e-14)
    d=u[:,2]-v[:,2]
    return np.c_[agree,agree*u[:,0]*v[:,0],agree*d,(age-aged)*d/4]

def check():
    prefix_check()
    u=np.array([[1,.5,.75,1,1,.5]])
    v=u.copy();v[:,0]*=-1
    same=interaction(u,np.array([0]),v,np.array([0]))
    apart=interaction(u,np.array([0]),v,np.array([3]))
    assert same[0,0]==1 and same[0,1]==-1 and apart[0,0]==0

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54)
    t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    raw=np.round(np.log(hx[:,3]/hx[:,0]),12)
    sa,_=scan(ht,raw,hx[:,4],"rupture")
    sb,_=scan(ht,raw,hx[:,4],"repetition")
    o=t-tr.H1
    a,aa,ak=join(ht,sa,o)
    b,ba,bk=join(ht,sb,o)
    c,ca,ck=join(ht,sb,o-7*tr.DAY)
    ok=ak&bk&ck
    x=np.c_[a.reshape(len(t),-1),aa/4]
    z=np.c_[b.reshape(len(t),-1),ba/4]
    g=interaction(a[:,-1],aa,b[:,-1],ba)
    h=interaction(a[:,-1],aa,c[:,-1],ca)
    obs=dict(rupture=x,repetition=z,concat=np.c_[x,z],cross=np.c_[x,z,g],stale=np.c_[x,z,h])
    pred={key:q.copy() for key in ("base",*obs)}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                overlap_mean=float(g[adj,0].mean()),stale_overlap_mean=float(h[adj,0].mean()),
                disagree_last=int((adj&(a[:,-1,0]*b[:,-1,0]<0)).sum()),
                repairs_damages=repair,logscore_bits={key:bits(y,v) for key,v in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
