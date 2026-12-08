"""The auction calendar sets a window boundary before its first price observation."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.auctionphase_h1 import join,readauction,check as check_source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="aae8ea7f8889a4185dc6a9280386ff0c3ca248a3"
def efficiency(v): return v.sum(1)/np.maximum(abs(v).sum(1),1e-14)
def phrase(x,n):
    z=np.zeros((len(x),3));i=np.arange(16)
    for k in (4,8,12):
        sel=n==k;v=x[sel]
        a,b=v[:,:-k],v[:,-k:]
        np.testing.assert_equal(np.c_[a,b],v)
        z[sel]=np.c_[np.full(len(v),k/16),efficiency(a),efficiency(b)]
    assert np.isin(n,[4,8,12]).all();return z
def check():
    check_source();x=np.tile(np.r_[np.ones(8),-np.ones(8)],(2,1))
    v=phrase(x,np.array([4,12]));assert v[0,0]==.25 and v[1,0]==.75 and not np.array_equal(v[0,1:],v[1,1:])
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-tr.DAY-2*tr.H1)
    body=np.round(x[:,:,3]-x[:,:,0],12)
    eff=body.sum(1)/np.maximum(abs(body).sum(1),1e-14)
    price=np.c_[eff,np.sign(body[:,-1])]
    end=t-tr.DAY-2*tr.H1;before=end-16*tr.H1
    (u,v),src=readauction();a,_,_,mc,i=join(before,*u);c,_,_,nc,j=join(before,*v)
    ap,_,_,mp,_=join(before-7*tr.DAY,*u);cp,_,_,npok,_=join(before-7*tr.DAY,*v);ok&=mc&nc&mp&npok
    chose=np.where(a<c,4,12);lag=np.where(ap<cp,4,12)
    clock=np.c_[price,a/35,c/35,c>a]
    f=phrase(body,chose);g=phrase(body,lag);k=phrase(body,np.full(len(t),8))
    obs=dict(cross=np.c_[clock,f],lag=np.c_[clock,g],fixed=np.c_[clock,k],price=price,clock=clock)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);te=ok&(mo==month)
        if train.sum()<90 or not te.any(): continue
        adj|=te
        for kn,v in obs.items(): pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      auction_sha256=src,h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      events_7y=len(np.unique(i[adj])),events_10y=len(np.unique(j[adj])),
      short=int((chose[adj]==4).sum()),different_cut_vs_lag=int((chose[adj]!=lag[adj]).sum()),
      changed_vs_lag=int(((pred["cross"]>p)!=(pred["lag"]>p)).sum()),
      changed_vs_clock=int(((pred["cross"]>p)!=(pred["clock"]>p)).sum()),pooled=summary(t,y,p,pred),
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

