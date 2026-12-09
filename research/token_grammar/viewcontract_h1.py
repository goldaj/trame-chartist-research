"""H1-776: agreement across interleaved views of one past phrase."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word

PROTOCOL="c852452e2fb97a3666f903c5adffc0eeb9c46c00"
def split(w,interleaved):
    return (w[:,:,::2],w[:,:,1::2]) if interleaved else (w[:,:,:8],w[:,:,8:])
def features(z):
    h=z.reshape(-1,2,2,4)
    return np.c_[h.mean(3).reshape(-1,4),abs(h).mean(3).reshape(-1,4),
                 (z[:,:,1:]!=z[:,:,:-1]).mean(2)]
def contract(a,b):
    return np.where(np.sign(a)==np.sign(b),np.sign(a)*np.minimum(abs(a),abs(b)),0.)
def check():
    np.testing.assert_equal(contract(np.array([.04,-.03,.01]),np.array([.02,.02,.06])),[.02,0.,.01])
    w=np.tile(np.arange(16),(1,2,1))
    for mode in (True,False):np.testing.assert_equal(np.sort(np.concatenate(split(w,mode),2),2),w)
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);x[59:,:4]*=10;ff,gg=source(t,x,o)
    assert g.all() and gg.all()
    for mode in (True,False):
        for a,b in zip(split(word(f),mode),split(word(ff),mode)):
            np.testing.assert_equal(features(a),features(b))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    w=word(x).astype(int)
    a,b=map(features,split(w,True));c,d=map(features,split(w,False))
    joint=np.c_[a,b]
    pred={k:q.copy() for k in ("base","cross","mean","half_mean","concat","contiguous")}
    same=np.zeros(len(t),bool);offset=np.zeros(len(t))
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.H1))[-1440:];ev=ok&(mo==m)
        if len(hist)<720 or not ev.any():continue
        train=np.zeros(len(t),bool);train[hist]=True;adj|=ev
        assert t[train].max()<t[ev].min()
        fit=lambda x:tr.fit(x,q,y,train,ev)-q[ev]
        da,db,dc,dd=map(fit,(a,b,c,d))
        same[ev]=(np.sign(da)==np.sign(db))&(da!=0)
        offset[ev]=contract(da,db)
        pred["cross"][ev]=q[ev]+offset[ev]
        pred["mean"][ev]=q[ev]+.5*(da+db)
        pred["half_mean"][ev]=q[ev]+.25*(da+db)
        pred["concat"][ev]=tr.fit(joint,q,y,train,ev)
        pred["contiguous"][ev]=q[ev]+contract(dc,dd)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      agreed=int(same.sum()),median_absolute_active_offset=float(np.median(abs(offset[same]))),
      changed_vs_cross={k:int(np.sum((v>p)!=(pred['cross']>p))) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


