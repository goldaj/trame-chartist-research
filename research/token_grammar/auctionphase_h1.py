"""Conservative auction calendar and reopening phase, no bid-cover data used."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="f65097f57aefdc83463280141e5c2fdbaca7c03a"
SOURCE="3ba3fd62610b78c6c8b9de0abb55b18d18262130"
def join(o,t,r):
    j=np.searchsorted(t,o,"right")-1;k=j.clip(min=0)
    age=(o-t[k])/tr.DAY
    ok=(j>=1)&(age>=0)&(age<=35)
    return age,r[k],r[(k-1).clip(min=0)],ok,j
def readauction():
    path=Path("daily379")
    buf=(path/"private/body.json").read_bytes()
    meta=json.loads((path/"metrics.json").read_bytes())
    assert meta["protocol"]==SOURCE and meta["sha256"]==sha256(buf).hexdigest()
    d=json.loads(buf)["data"];assert len(d)==meta["rows"]==246
    tapes=[]
    for term in ("7-Year","10-Year"):
        rr=sorted((r["auction_date"],r["reopening"]) for r in d if r["original_security_term"]==term and r["security_type"]=="Note" and r["inflation_index_security"]=="No")
        t=np.array([r[0] for r in rr],dtype="datetime64[s]").astype(int);v=np.array([r[1] for r in rr])
        assert len(t)==len(np.unique(t))==meta["tenors"][term]["count"] and (t<tr.END).all()
        assert np.isin(v,["Yes","No"]).all();tapes.append((t+2*tr.DAY,(v=="Yes").astype(int)))
    return tapes,meta["sha256"]
def check():
    t=np.array([2,10,40])*tr.DAY;r=np.array([1,0,1]);o=np.array([9,10,39])*tr.DAY
    a=join(o,t,r);r[-1]=0
    np.testing.assert_equal(a,join(o,t,r));assert a[3].tolist()==[False,True,True]
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    eff=body.sum(1)/np.maximum(abs(body).sum(1),1e-14)
    price=np.c_[eff,np.sign(body[:,-1])]
    (u,v),src=readauction();a,b,l,mc,i=join(t-tr.H1,*u);c,d,m,nc,j=join(t-tr.H1,*v);ok&=mc&nc
    lead=(c<a).astype(int);clock=np.c_[price,a/35,c/35,lead]
    base=np.c_[clock,b,d];cross=np.c_[base,eff*(d-b),eff*lead]
    obs=dict(cross=cross,stale=np.c_[clock,l,m,eff*(m-l),eff*lead],additive=base,price=price,clock=clock)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      auction_sha256=src,h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      events_7y=len(np.unique(i[adj])),events_10y=len(np.unique(j[adj])),
      changed_vs_stale=int(((pred["cross"]>p)!=(pred["stale"]>p)).sum()),
      changed_vs_clock=int(((pred["cross"]>p)!=(pred["clock"]>p)).sum()),pooled=summary(t,y,p,pred),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
