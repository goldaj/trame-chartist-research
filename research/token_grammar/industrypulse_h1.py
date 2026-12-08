"""Fresh first-published activity composition on an exactly matched hourly grid."""
from datetime import datetime,timezone,timedelta
from zoneinfo import ZoneInfo
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import industryorigins_d1 as a,industrybase_h1 as b,industrynormal_d1 as c
from research.token_grammar import industrycrisis_h1 as d,industryclock_h1 as e,industrialmix_d1 as f
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="58f4354d638f11a8269d1a4bd4dca9782b2c78c0"
def releases():
    assert a.reconcile()["exact"]
    modules=(a,b,c,d,e,f);rows=sorted((r for m in modules for r in m.DATA),key=lambda r:r[0])
    at=[];vals=[]
    for date,zone,m,v,_ in rows:
        day=datetime.strptime(date,"%Y%m%d")
        assert (day.replace(day=1)-timedelta(days=1)).strftime("%Y-%m")==m
        et=day.replace(hour=9,minute=15,tzinfo=ZoneInfo("America/New_York"));assert et.tzname()==zone
        utc=et.astimezone(timezone.utc);at.append(int(utc.timestamp()));vals.append(v)
    return np.array(at),np.array(vals),{m.__name__:sha256(Path(m.__file__).read_bytes()).hexdigest() for m in modules}
def state(o,g,v,step,n):
    k=np.searchsorted(g,o,"right")-1;j=k.clip(0)
    active=(k>=1)&(o-g[j]>=0)&(o-g[j]<n*step)
    return v[j],v[(j-1).clip(0)],active,k
def compose(r,z):
    tot=z[:,0];s=z[:,1:]
    ad=(s-tot[:,None])/(1+abs(tot)+abs(s).sum(1))[:,None]
    head=np.c_[r,tot/(1+abs(tot))]
    return head,np.c_[head,ad],np.c_[head,ad,ad*r[:,:1]]
def check():
    g=np.array([0,72,200])*tr.H1;v=np.arange(12.).reshape(3,4)
    t=np.array([71,72,143,144,199])*tr.H1
    a,b,k,j=state(t,g,v,tr.H1,72);v[-1]*=7
    f,p,l,m=state(t,g,v,tr.H1,72);assert k.tolist()==[False,True,True,False,False]
    np.testing.assert_equal((a,b,k,j),(f,p,l,m))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    r=np.c_[body.sum(1)/np.maximum(abs(body).sum(1),1e-14),np.sign(body[:,-1])]
    at,values,src=releases();g=((at+tr.H1)//tr.H1+1)*tr.H1
    v,w,release,edition=state(t-tr.H1,g,values,tr.H1,72);ok&=release
    hd,ad,f=compose(r,v);_,_,z=compose(r,w)
    obs=dict(cross=f,stale=z,additive=ad,headline=hd,price=r)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t);train_editions=[]
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        n=len(np.unique(edition[train]))
        if train.sum()<720 or n<15 or not te.any(): continue
        adj|=te;train_editions.append(n)
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,source_pins=src,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      qualified_editions=len(at),eligible_editions=len(np.unique(edition[ok])),adjusted_editions=len(np.unique(edition[adj])),
      min_train_editions=min(train_editions),changed_vs_additive=int(((pred["cross"]>p)!=(pred["additive"]>p)).sum()),
      pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,edition=edition,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
