"""D1-642: choose an ordered reading channel from its prefix."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="74959f564ff6ea064e3b0efb42e7ee3d96fce59f"
def pre(x):
    ch=(x[:,:,1:8]!=x[:,:,:7]).mean(2)
    return ch,ch[:,1]<ch[:,0]
def pick(x,g):
    v=np.where(g[:,None],x[:,1],x[:,0])
    return np.c_[v[:,-8:].mean(1),abs(v[:,-8:]).mean(1),v[:,-4:].mean(1),abs(v[:,-4:]).mean(1)]
def fields(x):
    b,k=x.transpose(1,0,2);rates,choose=pre(x)
    m=np.c_[b.mean(1),abs(b).mean(1),b[:,-4:].mean(1),abs(b[:,-4:]).mean(1),
            k.mean(1),abs(k).mean(1),k[:,-4:].mean(1),abs(k[:,-4:]).mean(1),rates]
    return dict(cross=np.c_[m,pick(x,choose)],inverse=np.c_[m,pick(x,~choose)],
          body=np.c_[m,pick(x,np.zeros_like(choose))],wick=np.c_[m,pick(x,np.ones_like(choose))],margins=m),choose
def check():
    w=np.ones((3,2,16),dtype=int);w[1,0,:8]=np.arange(8)%2;w[2,1,:8]=np.arange(8)%2
    g=pre(w)[1];np.testing.assert_equal(g,[False,True,False])
    y=w.copy();y[:,:,8:]*=-1
    np.testing.assert_equal(g,pre(y)[1]);assert np.any(pick(w,g)!=pick(y,g))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(word(f)),fields(word(g)))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);fs,chosen=fields(word(x))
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
            wick_chosen=int(chosen[adj].sum()),feature_rows_changed={k:int(np.any(v[adj,10:]!=fs["cross"][adj,10:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

