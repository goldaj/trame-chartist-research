"""Interval-letter grammar with conditional three-bar closures."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="54c4bf91ec61904ceab59ae64bdd58198eddbd50"

def words(lo,hi):
    a,b=lo[:,:-1],hi[:,:-1]; c,d=lo[:,1:],hi[:,1:]
    return np.select([(a==c)&(b==d),d<a,c>b,(a<=c)&(d<=b),(c<=a)&(b<=d),c<a],
                     [6,0,1,2,3,4],default=5)

def clauses(lo,hi,z,ctl=False):
    a,b=lo[:,:-2],hi[:,:-2]; c,d=lo[:,2:],hi[:,2:]
    inside=z[:,:-1]==2;outside=z[:,:-1]==3
    if ctl:inside=np.roll(inside,1,axis=1);outside=np.roll(outside,1,axis=1)
    direction=(c<a).astype(int)+2*(d>b)
    comp=np.where(inside,direction+1,0)
    ret=outside&(a<=c)&(d<=b)
    return comp,ret

def hist(z,n):
    return np.c_[np.column_stack([(z==k).mean(1) for k in range(n)]),np.eye(n)[z[:,-1]]]

def pack(x,ctl=False):
    lo,hi=x[:,:,2],x[:,:,1]
    z=words(lo,hi)
    comp,ret=clauses(lo,hi,z,ctl)
    return np.c_[hist(comp,5),ret.mean(1),ret[:,-1]],z,comp,ret

def gather(t,x,o):
    wanted=o[:,None]-np.arange(12,0,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return x[i],(t[i]==wanted).all(1)

def check():
    lo=np.array([[10.,11.,11.],[10.,11.,9.]])
    hi=np.array([[20.,19.,21.],[20.,19.,19.]])
    z=words(lo,hi); c,v=clauses(lo,hi,z)
    assert z[:,0].tolist()==[2,2] and c[:,0].tolist()==[3,2]
    np.testing.assert_array_equal(words(lo*2,hi*2),z)
    np.testing.assert_equal(clauses(lo*2,hi*2,z)[0],c)
    t=np.arange(20)*tr.H1; o=t[[18]]
    x=np.arange(100).reshape(20,5);a,ok=gather(t,x,o)
    x[18:]+=900; b,ok2=gather(t,x,o)
    assert ok.all() and ok2.all();np.testing.assert_equal(a,b)

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=gather(ht,hx,t-tr.H1)
    one,z,comp,ret=pack(x);two,_,_,_=pack(x,True)
    retbar=np.log(x[:,:,3]/x[:,:,0]); amp=np.maximum(np.median(abs(retbar),1),1e-14)
    simple=np.c_[np.sign(retbar).mean(1),np.clip(retbar.sum(1)/amp,-12,12)/12,
                 np.clip(retbar[:,-1]/amp,-4,4)/4]
    state=np.c_[simple,hist(z,7)]
    obs=dict(cross=np.c_[state,one],perm=np.c_[state,two],letters=state,margins=simple)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,f in obs.items(): pred[k][ev]=tr.fit(f,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      compression_order=["none","no_exit","lower","upper","dual"],
      compression_counts=np.bincount(comp[adj].ravel(),minlength=5).tolist(),
      expansions_returned=int(ret[adj].sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
