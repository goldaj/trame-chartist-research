"""Transfer a frozen price hierarchy between UTC weekend and weekdays."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import gather,check as check_source
from research.token_grammar.parentpath_h1 import token
PROTOCOL="5a29cb149ffb38caadfb100c254f5ab6e3c80330"
SEED=20261208
N=16

def regime(o):
    return ((o//tr.DAY+3)%7)>=5

def matched(h,g,valid):
    a,b,c=[np.zeros(len(h),bool) for _ in range(3)]
    for hour in range(24):
        x,y=[np.flatnonzero(valid&(h==hour)&(g==k)) for k in (False,True)]
        k=min(len(x),len(y))
        if not k:continue
        a[x[-k:]]=True;b[y[-k:]]=True
        l=k//2
        if l:c[y[-l:]]=True
        if k-l:c[x[-(k-l):]]=True
    assert (np.bincount(h[a],minlength=24)==np.bincount(h[b],minlength=24)).all()
    np.testing.assert_equal(np.bincount(h[a],minlength=24),np.bincount(h[c],minlength=24))
    assert not (a&b).any() and not ((a|b|c)&~valid).any()
    return a,b,c

def check():
    check_source()
    t=np.array([tr.DAY*2-1,tr.DAY*2,tr.DAY*3,tr.DAY*4])
    np.testing.assert_equal(regime(t),[False,True,True,False])
    s=np.arange(360)*tr.H1;g=regime(s);h=s//tr.H1%24
    train=s<300*tr.H1
    a,b,c=matched(h,g,train)
    assert a.sum()==b.sum()==c.sum()>0
    q=np.full(len(s),.52);yy=np.arange(len(s))%3>0;f=np.c_[h,g]
    first=tr.fit(f,q,yy,a,~train); yy[~train]=~yy[~train]
    np.testing.assert_equal(tr.fit(f,q,yy,a,~train),first)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,ok=gather(ht,hx,t-tr.H1)
    x,_=token(r);den=np.maximum(np.median(abs(r),1),1e-14)
    z=np.c_[np.sign(r).mean(1),np.sign(r[:,-1]),np.clip(abs(r).mean(1)/den,0,4)/4,x]
    src=t-tr.H1;g=regime(src);h=src//tr.H1%24
    pred={k:q.copy() for k in ("base","cross","same","mixed")}
    adj=np.zeros(len(t),bool);mo=tr.month(t);examples=[]
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        a,b,c=matched(h,g,train)
        if a.sum()<360 or not ev.any():continue
        adj|=ev;examples.append(int(a.sum()))
        for own in (False,True):
            e=ev&(g==own)
            if not e.any():continue
            for k,mask in (("cross",a if own else b),("same",b if own else a),("mixed",c)):
                pred[k][e]=tr.fit(z,q,y,mask,e)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      training_n_minmax=[min(examples),max(examples)],
      by_origin={k:dict(n=int(mask.sum()),balanced_accuracy={n:float(tr.ba(tr.confusion(y[mask],v[mask],p[mask]).sum(0)))
        for n,v in pred.items()}) for k,mask in (("weekday",~g),("weekend",g))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
