"""H1-535: conditional lexicon with hierarchical backoff."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="fad2ef0585fd3e926fca3482b6f15ce0dc628b29"
def glyph(a):
    s=np.round(a[:,:,3]-a[:,:,0],12).reshape(-1,4,4).sum(2)
    return np.sign(np.round(s,12)).astype(int)
def code(x):
    return (x+1)@3**np.arange(x.shape[1]-1,-1,-1)
def tables(x,r,shrink=(128,64,32)):
    out=[];counts=[];prev=None
    for i,k in enumerate((1,2,4)):
        n=3**k;codek=code(x[:,-k:])
        cnt=np.bincount(codek,minlength=n)
        s=np.bincount(codek,weights=r,minlength=n)
        prior=0 if prev is None else prev[np.arange(n)%len(prev)]
        prev=(s+shrink[i]*prior)/(cnt+shrink[i]);out.append(prev);counts.append(cnt)
    return out,counts
def check():
    from itertools import product
    x=np.array(list(product([-1,1],repeat=4)),int)
    r=np.prod(x,axis=1)*.5
    x=np.repeat(x,128,axis=0);r=np.repeat(r,128)
    tb,ct=tables(x,r);assert not tb[1].any() and np.mean(np.sign(tb[2][code(x)])==np.sign(r))==1.
    unseen=np.flatnonzero(ct[2]==0);np.testing.assert_equal(tb[2][unseen],tb[1][unseen%9])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(glyph(f),glyph(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);x=glyph(a);rot=x[:,[1,2,0,3]]
    pred={k:q.copy() for k in ("base","cross","two","rotate","ridge")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);seen=0
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev;r=y[train]-q[train]
        z,ct=tables(x[train],r);w,_=tables(rot[train],r)
        word=code(x[ev]);seen+=int((ct[2][word]>0).sum())
        for kn,v in (("cross",z[2][word]),("two",z[1][word%9]),("rotate",w[2][code(rot[ev])])):
            pred[kn][ev]=np.clip(q[ev]+.5*v,0,1)
        pred["ridge"][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      known_four_letter_words=seen,
      decisions_vs_two=int(((pred["cross"]>p)!=(pred["two"]>p)).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
