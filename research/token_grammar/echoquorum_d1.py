"""Parse coarse words by adjacent confirmations in a finer candle channel."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="897919629c1643219176c98cfe821e6969ffe62a"
def parse(b,w,mode):
    n=len(b);length=np.zeros(n,int);word=np.zeros(n);prev=np.zeros(n,bool)
    votes=np.zeros(n,int);qualified=np.zeros(n,bool)
    closed=np.zeros(n,int);confirmed=np.zeros(n);last=np.zeros(n)
    for j in range(b.shape[1]):
        opened=length==0
        word[opened]=b[opened,j]
        go=(~opened)&(word!=0)&(word==w[:,j])
        votes+=go
        qualified|=(go&prev) if mode!="loose" else votes>=2
        prev=go
        length+=1
        finish=(length==5)|((mode!="fixed")&qualified)
        confirmed[finish]+=word[finish]*qualified[finish]
        last[finish]=word[finish]
        closed+=finish
        length[finish]=0;votes[finish]=0;prev[finish]=False;qualified[finish]=False
    units=b.shape[1]
    return np.c_[closed/units,confirmed/units,last,word*length/units],length
def candles(ht,hx,o):
    a,ok=source(ht,hx,o-2*tr.H1)
    op,hi,lo,cl=np.moveaxis(a,-1,0)
    return (np.sign(np.round(cl-op,12)),
         np.sign(np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12)),ok)
def check():
    b=np.array([[1,-1,-1,-1], [1,-1,-1,-1]])
    w=np.array([[-1,1,1,-1],[-1,1,-1,1]])
    x,n=parse(b,w,"cross")
    assert n.tolist()==[1,4] and x[:,0].tolist()==[.25,0.]
    assert parse(b,w,"loose")[1].tolist()==[1,0]
    assert parse(b,w,"fixed")[1].tolist()==[4,4]
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,g,a=candles(t,x,o);x[54:,:4]*=10
    v,w,b=candles(t,x,o);assert a.all() and b.all();np.testing.assert_equal(f,v);np.testing.assert_equal(g,w)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);b,w,ok=candles(ht,hx,t-tr.DAY)
    x,lx=parse(b,w,"cross");f,lf=parse(b,w,"fixed");s,ls=parse(b,w,"loose")
    m=np.c_[b.mean(1),w.mean(1),b[:,-1],w[:,-1]]
    obs=dict(cross=np.c_[m,x],fixed=np.c_[m,f],loose=np.c_[m,s],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      open_fragment_pct={k:float(100*(v[adj]>0).mean()) for k,v in (("current",lx),("fixed",lf),("loose",ls))},
      closed_words_mean={k:float(16*v[adj,0].mean()) for k,v in (("current",x),("fixed",f),("loose",s))},
      window_diff_vs_loose_pct=float(100*np.any(x[adj]!=s[adj],axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
