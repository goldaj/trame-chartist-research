"""Recognize nested closed price excursions while keeping the open suffix."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="3f6efa72a1405527fe6e3b4ac8942c32fab93a4e"
SEED=20261208
N=16

def recognizer(r,nested):
    value=prev=0.; turns=[0.];closed=[];last=-1
    for i,inc in enumerate(r):
        if inc==0:continue
        if prev*inc<0:
            turns.append(value)
            while len(turns)>=4:
                a,b,c,d=turns[-4:]
                width=abs(b-c)
                if width>min(abs(b-a),abs(d-c))+1e-14:break
                closed.append(width);last=i
                if not nested:break
                del turns[-3:-1]
        value+=inc;prev=inc
    return turns,closed,last,value

def token(r,nested):
    turns,closed,last,v=recognizer(r,nested)
    scale=max(sum(abs(r)),1e-14)
    return [len(closed)/N,sum(closed)/scale,(N-1-last)/N if last>=0 else 0,
            len(turns)/N,np.clip((v-turns[-1])/scale,-1,1)]

def gather(t,x,o):
    h=o[:,None]-np.arange(N,0,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,h),len(t)-1)
    r=np.round(np.log(x[i,3]/x[i,0]),12)
    return r,(t[i]==h).all(1)

def check():
    a=np.array([3.,-1.,2.,-4.,1.]);b=a[[0,2,1,3,4]]
    assert sorted(a)==sorted(b) and not recognizer(a[:3],True)[1]
    assert recognizer(a,True)[1]==[1.] and recognizer(a,True)[2]==3
    assert not recognizer(b,True)[1]
    np.testing.assert_allclose(token(a*15,True),token(a,True))
    t=np.arange(40)*tr.H1;x=np.ones((40,5));o=t[[35]]
    r,ok=gather(t,x,o);x[35:,3]*=2;s,good=gather(t,x,o)
    assert ok.all() and good.all();np.testing.assert_equal(r,s)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,ok=gather(ht,hx,t-tr.H1)
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x=np.array([token(a,True) for a in r]);f=np.array([token(a,False) for a in r])
    w=np.array([token(a,True) for a in r[:,ix]])
    den=np.maximum(np.median(abs(r),1),1e-14)
    m=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1)/den,0,4)/4]
    obs=dict(cross=np.c_[m,x],local=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      cycles_summary={k:dict(mean_closed=float(v[adj,0].mean()*N),with_closure=int((adj&(v[:,0]>0)).sum()),
        mean_open_extrema=float(v[adj,3].mean()*N)) for k,v in (("current",x),("local",f),("shuffled",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
