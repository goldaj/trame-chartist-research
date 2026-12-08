"""H1-515: a pending negation closes only with an observed confirmation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="7706238fc39d84abc025d00b01ab030649baf442"
def grammar(s,w):
    n=len(s);state=np.zeros(n);since=np.zeros(n,int);pending=np.zeros(n)
    last=np.zeros(n);closes=np.zeros(n,int);cancel=closes.copy()
    for i,(a,b) in enumerate(zip(s.T,w.T)):
        begin=(state==0)&(a!=0)
        opp=a*state<0
        confirm=opp&((a==b)|(a==pending))
        cancel+=(~opp)&(pending!=0)
        last[confirm]=state[confirm]*(i-since[confirm])
        closes+=confirm;set_=begin|confirm
        state[set_]=a[set_];since[set_]=i
        pending=np.where(opp&~confirm,a,0)
    return np.c_[state,state*(s.shape[1]-since)/16,pending,last/16,closes/16,cancel/16]
def feature(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0)
    s=np.sign(np.round(cl-op,12));w=np.sign(np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12))
    m=np.c_[s.mean(1),w.mean(1),s[:,-1]]
    return m,grammar(s,w),grammar(s,np.c_[np.zeros(len(s)),w[:,:-1]]),grammar(s,np.zeros_like(w)),grammar(s,s)
def check():
    s=np.array([[1,-1,1,-1,-1,0],[1,-1,1,-1,1,1]])
    w=np.zeros_like(s);a=grammar(s,w)
    assert a[0,0]==-1 and a[0,3]==4/16 and a[0,4]==1/16 and a[0,5]==1/16
    assert a[1,0]==1 and a[1,5]==2/16
    assert grammar(s[:,:2],w[:,:2])[0,2]==-1
    w[0,1]=-1
    v=grammar(s[:1,:2],w[:1,:2]);assert v[0,0]==-1 and v[0,3]==1/16 and v[0,2]==0
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=8;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(feature(f),feature(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,z,w,c,i=feature(a)
    arms=dict(cross=z,lag=w,two=c,immediate=i)
    obs={k:np.c_[m,v] for k,v in arms.items()};obs["margins"]=m
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      states={k:dict(pending=int((v[adj,2]!=0).sum()),closed=float(v[adj,4].mean()*16),
          canceled=float(v[adj,5].mean()*16)) for k,v in arms.items()},
      changed_words_vs_lag=int((z[adj]!=w[adj]).any(1).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
