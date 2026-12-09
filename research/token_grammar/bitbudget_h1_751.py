"""H1-751: causal segmentation by fixed budget of prior dictionary bits."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
PROTOCOL="14d7a31df4f4e99d363fa8832f6f948e6a0bfee0"
from research.token_grammar.secondmention_h1_742 import summarize
def symbols(w):
    return ((w[:,0]+1)*3+w[:,1]+1).astype(int)
def weights(w):
    c=symbols(w)
    return (np.stack([(c==i).sum(1) for i in range(9)],axis=1)+1)/25
def emit(c,p):
    close=np.zeros_like(c,dtype=bool);cash=np.zeros(len(c));n=np.zeros(len(c),np.int8)
    bits=-np.log2(np.take_along_axis(p,c,axis=1))
    for i,b in enumerate(bits.T):
        cash+=b;n+=1
        e=(cash>=8)|(n==8)
        close[:,i]=e;cash[e]=0;n[e]=0
    return close
def fields(x,p):
    w=word(x);g=w.reshape(-1,2,4,4);c=symbols(w);z=weights(word(p))
    m=np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
    cuts=dict(cross=emit(c,z),rotated=emit(c,np.roll(z,2,axis=1)),
              fixed=np.broadcast_to(np.arange(16)%4==3,(len(x),16)))
    return {k:np.c_[m,summarize(w,c)] for k,c in cuts.items()},cuts
def check():
    w=np.zeros((1,2,16),int);p=weights(w);assert np.isclose(p.sum(),1)
    c=np.full((1,16),4)
    a=emit(c,p);b=emit(c,np.roll(p,2,axis=1))
    assert a.sum()==2 and b.sum()==8
    np.testing.assert_equal(emit(c[:,:7],p),a[:,:7])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(100,1))
    o=t[[60]]-2*tr.H1;f,g=source(t,x,o);p,h=source(t,x,o-24*tr.H1)
    x[59:,:4]*=10;ff,gg=source(t,x,o);pp,hh=source(t,x,o-24*tr.H1)
    assert g.all() and h.all() and gg.all() and hh.all()
    a,_=fields(f,p);b,_=fields(ff,pp)
    for k in a:np.testing.assert_equal(a[k],b[k])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    x,ok=source(ht,hx,end);prev,old=source(ht,hx,end-24*tr.H1);ok&=old;fs,cuts=fields(x,prev)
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
            closure_histogram={k:v[adj].sum(0).tolist() for k,v in cuts.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

