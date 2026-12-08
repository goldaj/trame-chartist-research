"""Variable word width controlled by novelty of already closed token pairs."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="bd74ab5db7d2232d58c1ac9e57aacc2c11d84251"
def parse(r,mode):
    n,w=r.shape;age=np.zeros(n,int);width=np.full(n,2);z=np.zeros(n)
    prev=np.zeros(n,int);closed=age.copy();long=age.copy();net=age.copy()
    old=np.zeros(n,bool);seen=np.zeros((n,9),bool);trace=np.zeros_like(r,dtype=bool)
    ids=np.arange(n)
    for j in range(w):
        age+=1;z+=r[:,j];done=age==width;sg=np.sign(z).astype(int)
        pair=(prev+1)*3+sg+1;learn=done&(closed>0)
        new=learn&~seen[ids,pair]
        seen[ids[learn],pair[learn]]=True
        net+=np.where(learn,prev*sg,0)
        long+=done&(width==4);closed+=done
        prev[done]=sg[done];trace[:,j]=done
        if mode=="current":width[done]=np.where(new[done],4,2)
        elif mode=="delay":width[done]=np.where(old[done],4,2)
        else:width[done]=2
        old[done]=new[done];age[done]=0;z[done]=0
    return np.c_[long/np.maximum(closed,1),net/np.maximum(closed-1,1),prev,age/16],trace
def check():
    check_source();r=np.ones((1,16))
    _,a=parse(r,"current");_,b=parse(r,"delay");_,c=parse(r,"fixed")
    assert np.flatnonzero(a[0]).tolist()==[1,3,7,9,11,13,15]
    assert np.flatnonzero(b[0]).tolist()==[1,3,5,9,11,13,15]
    assert np.flatnonzero(c[0]).tolist()==list(range(1,16,2))
    r[:,8:]*=-10
    _,u=parse(r,"current")
    np.testing.assert_equal(a[:,:8],u[:,:8])
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    s=np.sign(r);x,u=parse(r,"current");f,h=parse(r,"fixed");w,j=parse(r,"delay")
    m=np.c_[s.mean(1),s[:,-1],np.clip(abs(r).mean(1),0,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],lagged=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      width4_mean_window_pct={k:float(100*a[adj,0].mean()) for k,a in (("current",x),("lagged",w))},
      unfinished_pct={k:float(100*(a[adj,3]>0).mean()) for k,a in (("current",x),("lagged",w),("fixed",f))},
      boundaries_diff_vs_lagged_pct=float(100*np.any(u[adj]!=j[adj],axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
