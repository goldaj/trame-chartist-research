"""Use archived forecasts for the current UTC day as guarded hourly context."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr,grammarrout_d1 as gp
from research.token_grammar.wickchoir import read,summary
PROTOCOL="3f606bdec1b1ac7d8b9cfe356fcc9db73927dfb4"

def aligned(issued,o,lag=0):
    day=o//tr.DAY*tr.DAY-lag*tr.DAY
    i=np.minimum(np.searchsorted(issued,day),len(issued)-1)
    ok=(issued[i]==day)&(issued[i]+2*tr.H1<=o-lag*tr.DAY)
    return i,ok

def geometry(a,o):
    h=(o%tr.DAY)//tr.H1
    k=np.arange(48)
    now=k>=48-h[:,None]
    previous=(k>=24-h[:,None])&~now
    vol=np.maximum((abs(a)*previous).sum(1),1e-14)
    net=(a*now).sum(1)
    m=np.c_[np.clip(net/vol,-4,4)/4,h/24,np.clip((abs(a)*now).sum(1)/vol,0,4)/4]
    return m,np.sign(net)

def combine(m,s,v):
    return np.c_[m,v,v*m[:,1,None],v*s[:,None]]

def check():
    ds=np.arange(12)*tr.DAY; a=ds[[8]]+tr.H1;b=a+tr.H1
    assert not aligned(ds,a)[1].any() and aligned(ds,b)[0].tolist()==[8] and aligned(ds,b)[1].all()
    assert aligned(ds,b,7)[0].tolist()==[1] and aligned(ds,b,7)[1].all()
    assert not aligned(np.delete(ds,8),b)[1].any()
    x=np.arange(1,49)[None,:]
    coef,_=geometry(x,b)
    assert np.isclose(coef[0,0],(47+48)/(np.arange(23,47).sum()*4))
    t=np.arange(100)*tr.H1
    c=np.exp(np.cumsum(np.resize([.001,-.002,.003],100)));o=t[[90]]
    a,aa=tr.take(t,c,o,tr.H1,48);c[91:]*=2
    b,bb=tr.take(t,c,o,tr.H1,48)
    assert aa.all() and bb.all();np.testing.assert_equal(a,b)

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    dd,dr=tr.daily_record(Path("."),38)
    d,dy,dp,dq=(dd[x] for x in ("t","y","prior","additive"))
    pool,_,refs,_=gp.inventory(d,dy,dp,dq)
    assert len(refs)==40 and refs==json.loads(Path("daily335/a/metrics.json").read_text())["accepted_cycles"]
    vote=pool[:,1:]>dp[:,None];val=np.c_[pool[:,1:].mean(1)-dp,(vote!=(dq>dp)[:,None]).mean(1)]
    ht,hx=read("H1",folder,tr.H1); o=t-tr.H1
    a,aa=tr.take(ht,hx[:,3],o,tr.H1,48)
    i,ii=aligned(d-tr.DAY,o);j,jj=aligned(d-tr.DAY,o,7)
    ok=aa&ii&jj;m,s=geometry(a,o)
    obs=dict(cross=combine(m,s,val[i]),stale=combine(m,s,val[j]),additive=np.c_[m,val[i]],geometry=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,z in obs.items(): pred[k][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,daily_reference_sha256=dr,daily_candidates=len(refs),
      coverage=int(ok.sum()),adjustable=int(adj.sum()),distinct_daily_inputs=len(set(i[adj])),
      opposite_current_net=int((adj&(s*val[i,0]<0)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
