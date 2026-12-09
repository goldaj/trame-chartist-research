"""D1-660: choose punctuation by historical ability to predict the next body symbol."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.typedstack_d1 import word
from research.token_grammar.secondmention_h1_742 import summarize
PROTOCOL="c2b02c1056bd11380b089281cc8be09913a80575"
def vote(a):
    target=a[:,:,0,1:]
    return (a[:,:,1,:-1]==target).sum((1,2))>(a[:,:,0,:-1]==target).sum((1,2))
def emit(x):
    prev=np.zeros(len(x),np.int8);run=prev.copy();age=run.copy()
    mask=np.zeros(x.shape,bool)
    for i,c in enumerate(x.T):
        age+=1
        run=np.where(c==0,0,np.where(c==prev,run+1,1))
        close=(run==3)|(age==8);mask[:,i]=close
        run[close]=0;age[close]=0;prev=c
    return mask
def fields(x,p):
    w=word(x);g=w.reshape(-1,2,4,4)
    m=np.c_[g.mean(3).reshape(-1,8),abs(g).mean(3).reshape(-1,8)]
    b,h=emit(w[:,0]),emit(w[:,1])
    v=vote(p[:,:7]);u=vote(p[:,1:]);s=v[:,None];r=u[:,None]
    cuts=dict(cross=np.where(s,h,b),delayed=np.where(r,h,b),body=b,wick=h)
    return {k:np.c_[m,summarize(w,c)] for k,c in cuts.items()},cuts,v,u
def history(t,q,end):
    want=end[:,None]-np.arange(1,9)*tr.DAY
    unique,idx=np.unique(want,return_inverse=True)
    data,ok=source(t,q,unique)
    w=word(data)[idx].reshape(-1,8,2,16)
    return w,ok[idx].reshape(-1,8).all(1)
def check():
    a=np.ones((1,7,2,16),int);a[:,:,0,1::2]*=-1;a[:,:,1]=-a[:,:,0]
    assert vote(a).all() and not vote(np.ones_like(a)).any()
    w=np.array([[1,1,1,-1,-1,-1,0,1]])
    np.testing.assert_equal(emit(w),[[0,0,1,0,0,1,0,0]])
    np.testing.assert_equal(emit(w[:,:5]),emit(w)[:,:5])
    ht=np.arange(500)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(500,1));end=ht[[450]]
    f,a=history(ht,x,end);x[450:,:4]*=10;g,b=history(ht,x,end)
    assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    x,ok=source(ht,hx,end);hist,a=history(ht,hx,end);ok&=a;fs,cuts,g,r=fields(x,hist)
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
            wick_selected=int(g[adj].sum()),selector_disagrees_lag=int((g[adj]!=r[adj]).sum()),
      different_boundary_rows={k:int(np.any(v[adj]!=cuts["cross"][adj],axis=1).sum()) for k,v in cuts.items() if k!="cross"},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

