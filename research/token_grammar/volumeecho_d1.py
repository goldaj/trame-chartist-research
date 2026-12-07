"""Crossed temporal grammar and fixed nonlinear decoder for price/volume echoes."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="8e90db0f30ee16462c9aa15894c03c70a686f498"
SEED=20261207

def align(r,v):
    a,b=np.sign(r[:,:-1]),np.sign(r[:,1:])
    marks=v>2.
    def stats(mark):
        n=mark.sum(1)
        vals=np.stack([a,b,a*b,(a*b<0)],axis=2)
        return np.c_[(vals*mark[:,:,None]).sum(1)/np.maximum(n[:,None],1),n/a.shape[1]]
    return np.c_[stats(marks[:,:-1]),stats(marks[:,1:]),marks[:,-1]]

def hidden(a):
    gen=np.random.default_rng(SEED); k=a.shape[1]
    w=gen.normal(size=(k,32))/np.sqrt(k)
    b=gen.uniform(-1,1,size=32)
    return np.tanh(a@w+b)

def check():
    check_source()
    r=np.array([[1.,-1.,-1.,1.]])
    x=align(r,np.array([[3.,0.,0.,0.]])); y=align(r,np.array([[0.,3.,0.,0.]]))
    assert x[0,2]==-1 and y[0,2]==1
    o=align(r,np.array([[0.,0.,0.,3.]]))
    assert o[0,4]==0 and o[0,9]>0 and o[0,-1]==1
    test=np.r_[x,y,o];np.testing.assert_equal(hidden(test)[:2],hidden(test[:2]))

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    idx=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x,w=align(r,v),align(r,v[:,idx])
    marg=np.c_[np.clip(r.sum(1),-12,12)/12,np.clip(abs(r).mean(1),0,4)/4,
               np.clip(r[:,-1],-4,4)/4,np.clip(v.mean(1),0,4)/4]
    a,b=np.c_[marg,x],np.c_[marg,w]
    obs=dict(cross=hidden(a),nonlinear_perm=hidden(b),linear=a,linear_perm=b,
             margins=marg,nonlinear_margins=hidden(marg))
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,f in obs.items(): pred[k][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      volume_leads_events=int(round(x[adj,4].sum()*15)),volume_follows_events=int(round(x[adj,9].sum()*15)),
      open_leads=int(x[adj,-1].sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
