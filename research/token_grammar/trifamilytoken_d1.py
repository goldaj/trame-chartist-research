"""D1-504: combine three typed sources before decoding."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.ethpunct_d1 import gather,MONTHS,load_month
from research.token_grammar import altecho_d1 as et, wickfalsefriend_d1 as wk, payrollinertia_d1 as pl
P="ad6c77cce1685a24a8de0e06e4decc29a19919cf"
def mul(w,e,b):
    return np.c_[w*e,w*b,e*b,w*e*b]
def masked(x,m):
    return np.where(m,x,0.)
def check():
    w=np.array([1.,1.]);a=np.array([0.,-1.]);g=np.array([True,False])
    x=masked(a,g)
    np.testing.assert_equal(x,[0,0]);assert g[0]!=g[1]
    d=mul(w,x,np.array([1.,1.]))
    np.testing.assert_equal(d[:,-1],[0.,0.])
    et.check();wk.check();pl.check()
def run(out):
    check();root=Path(".");folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(root,38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);o=t-tr.DAY;end=o-2*tr.H1
    price,ok=gather(ht,hx,end,16)
    m,z,_=wk.encode(np.log(price[:,:,:4]));w=z[:,2]
    eth={};pins=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
    assert sorted(pins)==MONTHS
    for mth in MONTHS:
        info,v=load_month(root/"ethphase_sources",mth,False)
        assert info["sha256"]==pins[mth] and not eth.keys()&v.keys()
        eth.update(v)
    e0,ec=map(np.asarray,zip(*sorted(eth.items())))
    e,ke=gather(e0,ec,end,17);f,kf=gather(e0,ec,end-tr.DAY,17);gm=ke&kf
    d=np.round(np.log(price[:,:,3]/price[:,:,0]),12)
    def event(v):return np.sign(np.round(np.diff(np.log(v),axis=1),12))
    _,ez,_,_=et.encode(d,event(e));_,ew,_,_=et.encode(d,event(f))
    E=masked(ez.mean(1),gm);Ew=masked(ew.mean(1),gm)
    bs=Path("daily496/a/private_editions.json").read_bytes()
    ev=Path("daily496/a/metrics.json").read_bytes();doc=json.loads(ev);rows=json.loads(bs)
    assert doc["protocol"]==pl.BASE and len(rows)==50
    assert [a["gate"] for a in rows]==[x["candidate_d1_gate"] for x in doc["audit"] if "candidate_d1_gate" in x]
    g=np.array([x["gate"][:10] for x in rows],dtype="datetime64[s]").astype(int)
    months=np.array([x["day"] for x in rows],dtype="datetime64[M]").astype(int)
    x,bb,_=pl.design(o,g,months,np.array([j["deltas"] for j in rows]))
    B=masked(x["cross"][:,-2],bb);Bw=masked(x["stale"][:,-2],bb)
    pr=np.c_[m,z];ad=np.c_[pr,gm,E,bb,B]
    inter=mul(w,E,B); iw=mul(w,Ew,Bw)
    obs=dict(cross=np.c_[ad,inter],stale=np.c_[ad,iw],additive=ad,price=pr)
    preds={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);hold=ok&(mo==d)
        if train.sum()<90 or not hold.any():continue
        adj|=hold
        for k,x in obs.items():preds[k][hold]=tr.fit(x,q,y,train,hold)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in preds.values())
    result=dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      pin_h1=tr.SOURCE,pin_eth=pins,pin_bls=sha256(bs).hexdigest(),pin_bls_audit=sha256(ev).hexdigest(),reference_sha256=ref,
      adjustable=int(adj.sum()),eth_available=int((adj&gm).sum()),bls_available=int((adj&bb).sum()),
      jointly_available=int((adj&bb&gm).sum()),triple_nonzero=int((adj&(inter[:,-1]!=0)).sum()),
      changed_vs_additive=int(((preds["cross"]>p)!=(preds["additive"]>p)).sum()),
      changed_vs_stale=int(((preds["cross"]>p)!=(preds["stale"]>p)).sum()),
      pooled=summary(t,y,p,preds))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**preds)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
