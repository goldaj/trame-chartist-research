"""Transport durations of previously closed daily grammatical windows."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source
from research.token_grammar.novelword_d1 import parse,check as check_words
PROTOCOL="68f40d3353f52def650ce1732a75e20d6c78380a"
def replay(r,trace):
    n,w=r.shape;total=np.zeros(n);prev=np.zeros(n);age=np.zeros(n,int)
    closed=age.copy();long=age.copy();net=age.copy()
    for j in range(w):
        age+=1;total+=r[:,j];done=trace[:,j];sg=np.sign(total)
        assert np.isin(age[done],(2,4)).all()
        net+=np.where(done&(closed>0),prev*sg,0).astype(int)
        long+=done&(age==4);closed+=done
        prev[done]=sg[done];age[done]=0;total[done]=0
    return np.c_[long/np.maximum(closed,1),net/np.maximum(closed-1,1),prev,age/16]
def check():
    check_words();r=np.tile([1.,-.1,-1.,-.1],(2,4));r[1]*=-1
    x,trc=parse(r,"current")
    np.testing.assert_equal(x,replay(r,trc))
    b=r.copy();b[:,9:]*=-8
    q,u=parse(b,"current");np.testing.assert_equal(u[:,:9],trc[:,:9])
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    r1,_,good=source(ht,hx,t-2*tr.DAY);r7,_,good7=source(ht,hx,t-8*tr.DAY)
    ok&=good&good7
    s=np.sign(r);x,u=parse(r,"current");f,h=parse(r,"fixed")
    _,j=parse(r1,"current");_,k=parse(r7,"current")
    np.testing.assert_equal(x,replay(r,u))
    d,e=replay(r,j),replay(r,k)
    m=np.c_[s.mean(1),s[:,-1],np.clip(abs(r).mean(1),0,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],day=np.c_[m,d],week=np.c_[m,e],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d0 in np.unique(mo):
        start=int(d0.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d0)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      width4_mean_window_pct={k:float(100*a[adj,0].mean()) for k,a in (("current",x),("day",d),("week",e))},
      unfinished_pct={k:float(100*(a[adj,3]>0).mean()) for k,a in (("current",x),("day",d),("week",e))},
      boundaries_diff_pct={k:float(100*np.any(u[adj]!=a[adj],axis=1).mean()) for k,a in (("day",j),("week",k))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
