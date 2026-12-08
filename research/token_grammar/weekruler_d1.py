"""D1-647: cross-scale rank context with a delayed week witness."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary,bars
from research.token_grammar.typedstack_d1 import word
PROTOCOL="b64e0b2b4f6ff31c0bafa9b0b4ffc75481497542"
def history(t,q,end):
    want=end[:,None]-tr.DAY*np.arange(1,15)
    ix=np.minimum(np.searchsorted(t,want),len(t)-1)
    return np.log(q[ix,1]/q[ix,2])/6,(t[ix]==want).all(1)
def ranks(a,b):
    return (np.round(b[:,None,:],12)<np.round(a[:,:,None],12)).mean(2)
def fields(x,v):
    b,k=word(x).transpose(1,0,2)
    op,hi,lo,cl=x.reshape(-1,4,4,4).transpose(3,0,1,2)
    amp=np.round(hi.max(2)-lo.min(2),12);dv=np.round(cl[:,:,-1]-op[:,:,0],12)
    z=np.divide(dv,amp,out=np.zeros_like(amp),where=amp>0)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            k.mean(1),abs(k).mean(1),k[:,-4:].mean(1),abs(k[:,-4:]).mean(1),z]
    return dict(cross=np.c_[m,z*ranks(amp,v[:,:7])],old=np.c_[m,z*ranks(amp,v[:,7:])],
          internal=np.c_[m,z*ranks(amp,amp)],margins=m)
def check():
    t=np.arange(35)*tr.DAY
    x=np.tile([10.,14.,8.,12.,1.],(35,1))
    e=t[[22]]
    f,a=history(t,x,e);y=x.copy();y[22:,1]*=10;g,b=history(t,y,e)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
    q=np.arange(35)!=17;assert not history(t[q],x[q],e)[1].any()
    np.testing.assert_equal(ranks(np.array([[.25,.25]]),np.array([[.1,.2,.3,.4]])),[[.5,.5]])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);dt,dv=bars(ht,hx,tr.DAY,tr.H1);v,b=history(dt,dv,t-tr.DAY);ok&=b;fs=fields(x,v)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==m)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,12:]!=fs["cross"][adj,12:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

