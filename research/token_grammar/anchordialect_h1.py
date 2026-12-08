"""H1-722: grammar that translates symbols into orientation of a prefix."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="1eb91f422d1e7fcd166d3af53fecfce68879ba05"
def anchor(x):
    return np.where(x[:,:,0]!=0,x[:,:,0],x[:,:,1])
def forms(b,k):
    b=b.reshape(-1,4,4);k=k.reshape(-1,4,4)
    a=anchor(b);v=anchor(k);s=b[:,:,2:].mean(2);w=k[:,:,2:].mean(2)
    m=np.c_[a,v,s,w]
    def pack(q):return np.c_[m,q*s,q*w]
    return dict(cross=pack(a),wick=pack(v),rotated=pack(np.roll(a,2,axis=1)),margins=m)
def fields(x):
    b,k=word(x).transpose(1,0,2)
    return forms(b,k)
def check():
    x=np.array([[[0,-1,1,1],[1,-1,1,0],[0,0,-1,1],[-1,0,1,-1]]])
    np.testing.assert_equal(anchor(x),[[-1,1,0,-1]])
    y=x.copy();y[:,:,2:]*=-1
    np.testing.assert_equal(anchor(x),anchor(y))
    f=forms(x,x);g=forms(-x,-x)
    np.testing.assert_equal(f["cross"][:,16:],g["cross"][:,16:])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all();np.testing.assert_equal(fields(f),fields(g))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);fs=fields(x)
    pred={k:q.copy() for k in ("base",*fs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==m)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
            feature_rows_changed={k:int(np.any(v[adj,16:]!=fs["cross"][adj,16:],axis=1).sum()) for k,v in fs.items() if k not in ("cross","margins")},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

