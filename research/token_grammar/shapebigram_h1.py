"""Separate next shape-symbol from next BTC direction for signed shape bigrams."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.clauseforecast_d1 import catfit
PROTOCOL="8c79cfbacc6bd3b641e8b97349482b2bbafc6163"
def letters(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0);b=np.round(cl-op,12)
    w=np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12)
    wick=abs(w)>abs(b)
    return 2*wick.astype(int)+(np.where(wick,w,b)>0)
def margin(s):
    v=np.eye(4)[s];return np.c_[v[:,:8].mean(1),v[:,8:].mean(1),v[:,-1]]
def adjacent(s):
    return np.eye(16)[4*s[:,:-1]+s[:,1:]].mean(1)
def check():
    s=np.tile([0,1],(1,8));r=s.copy();r[0,[1,2]]=r[0,[2,1]]
    np.testing.assert_equal(margin(s),margin(r));assert np.any(adjacent(s)!=adjacent(r))
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);g,k=source(t,x,o+tr.H1)
    x[56]=[12.,14.,8.,9.,1.]
    y,b=source(t,x,o);z,j=source(t,x,o+tr.H1)
    assert a.all() and b.all() and k.all() and j.all()
    np.testing.assert_equal(letters(f),letters(y))
    assert letters(g)[0,-1]!=letters(z)[0,-1]
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1);b,yk=source(ht,hx,t)
    ok&=yk;assert ok.all();aux=letters(b)[:,-1];one=np.eye(4)[aux]
    s=letters(a);m=margin(s);ix=np.r_[np.random.default_rng(20261208).permutation(15),15]
    x=adjacent(s);w=adjacent(s[:,ix])
    obs=dict(cross=np.c_[m,x],shuffled=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    cp={k:np.zeros(len(t),int) for k in pred}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        majority=np.argmax(one[train].sum(0)) if train.any() else 0
        for k in cp:cp[k][ev]=majority
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items():
            pred[kn][ev]=tr.fit(z,q,y,train,ev)
            cp[kn][ev]=catfit(z,one,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      symbol_counts=np.bincount(aux,minlength=4).tolist(),permutation=ix.tolist(),
      symbol_accuracy={k:float((v==aux).mean()) for k,v in cp.items()},
      symbol_changes_vs_majority={k:int((v!=cp["base"]).sum()) for k,v in cp.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
