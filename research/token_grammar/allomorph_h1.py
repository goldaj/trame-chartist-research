"""H1-531: transfer normalized types across volatility surfaces."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="06d1e5777c5d1a71f105af5678b7543d98287134"
def semantic(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);d=hi-lo
    init=np.maximum(d[:,:8].mean(1),1e-14)
    ex=d[:,8:].mean(1)>init
    s=np.round(cl-op,12).reshape(-1,4,4);mass=abs(s).sum(2)
    m=np.divide(s.sum(2),mass,out=np.zeros_like(mass),where=mass>0)
    return m,np.tanh(s.sum(2)/init[:,None]),ex
def check():
    a=np.tile([0.,2.,-1.,1.],(1,16,1));b=a.copy();b[:,8:,[1,2]]*=2
    m,_,e=semantic(a);n,_,h=semantic(b)
    assert not e[0] and h[0];np.testing.assert_equal(m,n)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,z,ex=semantic(a)
    arms=("cross","expand","pooled","scale")
    pred={k:q.copy() for k in ("base",*arms)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        calm=train&~ex;active=train&ex
        if min(calm.sum(),active.sum())<720 or not ev.any():continue
        adj|=ev
        for kn,x,g in (("cross",m,calm),("expand",m,active),("pooled",m,train),("scale",z,calm)):
            pred[kn][ev]=tr.fit(x,q,y,g,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      expansion_share=float(ex[adj].mean()),
      surface_ba={name:{k:float(np.mean([((v[g]>p[g])==y[g])[y[g]==c].mean() for c in (0,1)]))
                        for k,v in pred.items()} for name,g in (("calm",adj&~ex),("expansion",adj&ex))},
      decisions_vs_scale=int(((pred["cross"]>p)!=(pred["scale"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
