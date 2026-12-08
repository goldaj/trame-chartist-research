"""Compare likelihoods of two class-specific transition grammars."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import gather,check as check_source
PROTOCOL="8d451fbbfbb649f72b1e672fd7c3d018d3b3ad77"
SEED=20261208
N=16

def letters(r):
    s=np.sign(r).astype(int);hi=(abs(r)>=np.median(abs(r),1)[:,None])
    return np.where(s==0,0,np.where(s>0,1,3)+hi)

def encode(s,ordered):
    return s[:,:-1]*5+s[:,1:] if ordered else s[:,1:]

def estimate(s,y,train,ordered):
    ids=encode(s,ordered)
    counts=[]
    for cat in (False,True):
        a=np.bincount(ids[train&(y==cat)].ravel(),minlength=(25 if ordered else 5))+1
        a=a.reshape(-1,5)
        counts.append((a/a.sum(1,keepdims=True)).ravel())
    return np.log(counts[1]/counts[0])

def score_words(s,p,ordered):
    return p[encode(s,ordered)].mean(1)

def check():
    check_source()
    w=np.array([[1,1,2,2,1],[1,2,1,2,1],[1,2,2,1,1]])
    y=np.array([True,False,True]);train=np.array([True,True,False])
    p=estimate(w,y,train,True)
    assert score_words(w[:1],p,True)[0]>0
    np.testing.assert_equal(estimate(w,y,train,False),np.zeros(5))
    y[2]=False
    np.testing.assert_equal(estimate(w,y,train,True),p)
    r=np.array([[0,1,-1,3,-4.]])
    np.testing.assert_equal(letters(r*16),letters(r))
    ix=lambda: np.r_[np.random.default_rng(SEED).permutation(15),15]
    np.testing.assert_equal(ix(),ix())
    np.testing.assert_equal(np.sort(ix()),np.arange(16))
    assert ix()[-1]==15

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,ok=gather(ht,hx,t-tr.H1)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    s=letters(r); w=s[:,ix]
    pred={k:q.copy() for k in ("base","cross","unordered","shuffled")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);clipped={k:0 for k in pred if k!="base"}
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,words,ordered in (("cross",s,True),("unordered",s,False),("shuffled",w,True)):
            score=score_words(words[ev],estimate(words,y,train,ordered),ordered)
            delta=np.clip(.25*score,-.15,.15)
            z=q[ev]
            pred[kn][ev]=z*np.exp(delta)/(1-z+z*np.exp(delta))
            clipped[kn]+=int((abs(delta)==.15).sum())
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      clipped=clipped,
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
