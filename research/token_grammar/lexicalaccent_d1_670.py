"""Transfer of a ternary H2 lexicon onto H1 transitions (D1-670)."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.rotationshelter_d1 import gather
from research.token_grammar.wickchoir import read,summary
PROTOCOL="5019d43e857bdbf216c869f9e3939b5f31da74a1"
def phrases(x):
    r=np.round(np.diff(np.log(x),axis=1),12)
    return np.sign(r[:,8:]).astype(int)+1,np.sign(np.round(r.reshape(-1,8,2).sum(2),12)).astype(int)+1
def vocab(s):
    n=np.bincount((3*s[:,:-1]+s[:,1:]).ravel(),minlength=9).reshape(3,3)
    v=(n+1)/(n+1).sum(1,keepdims=True)
    orderless=(n.sum(0)+3)/(n.sum()+9)
    return v,np.tile(orderless,(3,1))
def loss(s,v):
    return -np.log2(v[s[:,:-1],s[:,1:]])
def margin(s):
    return np.c_[np.mean(s==0,1),np.mean(s==2,1),np.mean(s[:,1:]==s[:,:-1],1)]
def describe(g,a):
    return np.c_[g,a[:,:3].mean(1),a[:,3:].mean(1),abs(a).mean(1)]
def check():
    a=np.array([[0,2,0,2,0,2,0,2],[0,0,0,0,2,2,2,2]])
    v,w=vocab(a[:1])
    assert np.mean(loss(a[:1],v))<np.mean(loss(a[1:],v))
    np.testing.assert_equal(w[0],w[2]);np.testing.assert_equal(np.sort(a[0]),np.sort(a[1]))
    t=np.arange(80)*tr.H1;x=np.arange(80)+10;o=t[[55]]-2*tr.H1
    f,a=gather(t,x,o,17);x[54:]*=10;g,b=gather(t,x,o,17)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=gather(ht,hx[:,3],end,17);fine,coarse=phrases(x);g=np.c_[margin(fine),margin(coarse)]
    pred={k:q.copy() for k in ("base","cross","destroyed","native","margins")};adj=np.zeros(len(t),bool);mo=tr.month(t);bits=np.zeros(3);count=0
    for m in np.unique(mo):
        start=int(m.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(ok&(t<start-20*tr.DAY));ev=ok&(mo==m)
        if len(hist)<90 or not ev.any():continue
        middle=len(hist)//2;lex=hist[:middle];train=np.zeros(len(t),bool);train[hist[middle:]]=True;adj|=ev
        assert t[lex[-1]]<t[train].min()<t[ev].min()
        v,_=vocab(fine[lex]);u,rot=vocab(coarse[lex])
        a,b,c=(loss(fine,vv) for vv in (v,u,rot))
        bits+=np.array([a[ev].sum(),b[ev].sum(),c[ev].sum()]);count+=7*ev.sum()
        fs=dict(cross=describe(g,b-a),destroyed=describe(g,c-a),native=describe(g,a),margins=g)
        for kn,v in fs.items():pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(w[~adj],q[~adj]) for w in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      bits_per_h1_transition=(bits/count).tolist(),n_h1_transitions=int(count),
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))


