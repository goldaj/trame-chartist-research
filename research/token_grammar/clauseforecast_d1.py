"""Separate next-clause symbol prediction from D1 BTC direction."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.echoquorum_d1 import candles,parse,check as check_echo
PROTOCOL="fcea590d556e29ebfda02f9c038e45aecfb9dcf3"
def first(b,w):
    sign=b[:,0]
    agree=(w[:,1:5]==sign[:,None])&(sign[:,None]!=0)
    return (1+sign*(agree[:,:-1]&agree[:,1:]).any(1)).astype(int)
def check():
    check_echo()
    b=np.tile([1,-1,1,-1,1],(4,1));b[2]*=-1;b[3,0]=0
    w=np.array([[-1,-1,-1,1,1],[-1,1,-1,1,-1],[1,-1,-1,1,1],[0,0,0,0,0]])
    np.testing.assert_equal(first(b,w),[2,1,0,1])
    t=np.arange(100)*tr.H1;x=np.tile([10.,14.,8.,11.,1.],(100,1));o=t[[50]]
    a,b,_=candles(t,x,o);f,g,_=candles(t,x,o+tr.DAY)
    x[57:76]=[11.,14.,8.,10.,1.]
    c,d,_=candles(t,x,o);h,i,_=candles(t,x,o+tr.DAY)
    np.testing.assert_equal(a,c);np.testing.assert_equal(b,d)
    assert first(f,g)[0]!=first(h,i)[0]
def catfit(x,one,train,ev):
    a=x[train];m=a.mean(0);s=np.maximum(1,a.std(0));u=(a-m)/s
    z=one[train].mean(0)
    w=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(one[train]-z)/len(u))
    return np.argmax(z+((x[ev]-m)/s)@w,axis=1)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);b,w,ok=candles(ht,hx,t-tr.DAY)
    fb,fw,nextok=candles(ht,hx,t);aux=first(fb,fw);one=np.eye(3)[aux];ok&=nextok
    assert ok.all()
    m=np.c_[b.mean(1),w.mean(1),b[:,-1],w[:,-1]]
    x,_=parse(b,w,"cross");z,_=parse(b,np.roll(w,4,axis=1),"cross")
    obs=dict(cross=np.c_[m,x],rotated=np.c_[m,z],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    cp={k:np.ones(len(t),int) for k in pred}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        majority=np.argmax(one[train].sum(0)) if train.any() else 1
        for k in cp:cp[k][ev]=majority
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items():
            pred[kn][ev]=tr.fit(v,q,y,train,ev)
            cp[kn][ev]=catfit(v,one,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      symbol_counts=np.bincount(aux,minlength=3).tolist(),
      symbol_accuracy={k:float((v==aux).mean()) for k,v in cp.items()},
      symbol_changes_vs_majority={k:int((v!=cp["base"]).sum()) for k,v in cp.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
