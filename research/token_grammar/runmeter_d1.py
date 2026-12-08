"""Compare parity and duration of causal sign runs."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="561c3dffb6f3458a59a745cdbc6666906363f3f0"
SEED=20261208

def tokens(a):
    s=np.sign(a)
    k=np.flatnonzero(s[1:]!=s[:-1])+1
    lengths=np.diff(np.r_[0,k,len(a)])
    return lengths[:-1],s[np.r_[0,k][:-1]],lengths[-1]

def features(r,parity=True):
    rows=[];stats=[]
    for a in r:
        lens,suffix_sign,open_length=tokens(a)
        transform=(lambda v:2*(v%2)-1) if parity else (lambda v:v/len(a))
        z=transform(lens)
        rows.append([len(lens)/len(a),z.mean() if len(z) else 0,
                     (z*suffix_sign).mean() if len(z) else 0,z[-1] if len(z) else 0,transform(open_length)])
        stats.append([len(lens),(lens%2).sum(),open_length])
    return np.array(rows),np.array(stats)

def check():
    check_source()
    a=np.array([1.,2.,-1.,-2.,-3.])
    lens,signs,age=tokens(a)
    assert lens.tolist()==[2] and signs.tolist()==[1] and age==3
    assert features(a[None,:])[0][0,-1]==1
    assert tokens(np.r_[a,0.])[0].tolist()==[2,3]

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    r2,_,valid2=source(ht,hx,t-2*tr.DAY);ok&=valid2
    c,zc=features(r);f,zf=features(r,False);w,zw=features(r2)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1),0,4)/4,
               np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],duration=np.c_[m,f],stale=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      tokens={k:dict(closed=int(s[adj,0].sum()),odd=int(s[adj,1].sum()),
                    mean_open=float(s[adj,2].mean())) for k,s in (("current",zc),("stale",zw))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
