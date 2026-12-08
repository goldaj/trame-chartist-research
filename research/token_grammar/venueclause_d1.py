"""Close intraday clauses at the end of cross-venue disagreement."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.twinspan_h1 import load
from research.token_grammar.venuerank_h1 import rank
from research.token_grammar.priceecho_h1 import source as gather
P="cf619bc926697c9496742867074c1691122f50d4"

def clauses(a,b):
    conflict=(a-.5)*(b-.5)<0
    age=np.zeros(len(a),int);total=age.copy();cnt=age.copy();last=age.copy()
    for j in range(a.shape[1]):
        finish=(~conflict[:,j])&(age>0)
        cnt+=finish;last=np.where(finish,age,last);total+=age*finish
        age=np.where(conflict[:,j],age+1,0)
    return np.c_[conflict.mean(1),cnt/16,total/np.maximum(cnt,1)/16,last/16,
                 (np.sign(a-.5)*conflict).sum(1)/np.maximum(1,conflict.sum(1)),age/16]

def check():
    x=np.array([[.25,.25,.25,.25]])
    y=np.array([[.75,.75,.25,.75]])
    f=clauses(x,y)
    assert f[0,0]==.75 and f[0,1]==1/16 and f[0,2]==2/16 and f[0,-1]==1/16
    assert clauses(x[:,:2],y[:,:2])[0,-1]==2/16 and clauses(x[:,:2],y[:,:2])[0,1]==0
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=gather(t,x,o);x[56:,:4]*=10
    g,b=gather(t,x*2,o);assert a.all() and b.all();np.testing.assert_equal(rank(f),rank(g))

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);bt,bx,src=load(Path("crossvenue02"));o=t-tr.DAY-2*tr.H1
    a,m1=gather(ht,hx,o);b,m2=gather(bt,bx,o)
    bo,m3=gather(bt,bx,o-tr.H1)
    x,r_y=rank(a),rank(b)
    m=np.c_[x.mean(1),r_y.mean(1),x[:,-1],r_y[:,-1]]
    s=clauses(x,r_y);f=clauses(x,rank(bo))
    ok=m1&m2&m3
    obs=dict(cross=np.c_[m,s],lagged=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,features in obs.items(): pred[k][ev]=tr.fit(features,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      binance_archive_sha256=src,opposite_half_pct=float(100*s[adj,0].mean()),lagged_opposite_half_pct=float(100*f[adj,0].mean()),open_clauses=int((s[adj,5]>0).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
