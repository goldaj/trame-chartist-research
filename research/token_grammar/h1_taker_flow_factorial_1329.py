"""Matched 2-by-2 initiative flow experiment, 53 pre-2022 Binance archives."""
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.trame_parallel.world_binance_taker_hourly_panel import load_panel
from research.trame_parallel.gram_h1_origin_timestamp_guard import audit,check
def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,proof=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);idx=np.searchsorted(ht,t)
    origin=t-tr.H1
    assert np.array_equal(ht[idx],t) and np.array_equal(ht[idx-1],origin) and np.array_equal(y,hx[idx,3]>hx[idx-1,3])
    a,pins,slots,bad,offgrid=load_panel(root/"crossvenue02")
    end=(a[:,0]/1000).astype(np.int64)+tr.H1
    want=origin[:,None]-np.array([2,1])[None,:]*tr.H1
    audit(t,want,300)
    B=np.minimum(np.searchsorted(end,want),len(a)-1)
    S=np.minimum(np.searchsorted(ht,want),len(ht)-1)
    ok=(end[B]==want).all(1)&(ht[S]==want).all(1)&(a[B,5]>0).all(1)&(hx[S,4]>0).all(1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(np.int64))
    train=ok&(origin>=stamp("2017-11-01"))&(t<stamp("2019-01-01")-20*tr.H1)
    obs=ok&(origin>=stamp("2019-01-01"))
    assert train.sum()>9500 and obs.sum()>25500
    fields={}
    for name,j in (("old",0),("fresh",1)):
        z=a[B[:,j]];bs=hx[S[:,j]]
        xp=np.c_[np.log(z[:,4]/z[:,1]),np.log(bs[:,3]/bs[:,0]),np.log(z[:,2]/z[:,3]),np.log1p(z[:,5]),np.log1p(z[:,8])]
        flow=2*z[:,9]/np.maximum(z[:,5],1e-20)-1
        fields[name+"_base"]=xp;fields[name+"_flow"]=np.c_[xp,flow]
    pp={"base":q[obs].copy()}
    for k,x in fields.items():
        a=x[train];mu=a.mean(0);sd=np.maximum(a.std(0),.001)
        u=np.clip((a-mu)/sd,-6,6);v=np.clip((x[obs]-mu)/sd,-6,6)
        coef=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-q[train])/len(u))
        pp[k]=np.clip(q[obs]+.5*v@coef,0,1)
    pp["cross"]=pp.pop("fresh_flow")
    out.mkdir(parents=True,exist_ok=True)
    stats=dict(protocol="H1-1329-taker-flow-factorial",source_sha256=tr.SOURCE,reference_sha256=proof,
        archive_pins=pins,offgrid_excluded=offgrid,train_n=int(train.sum()),matched_n=int(obs.sum()),
        pooled=summary(t[obs],y[obs],p[obs],pp))
    (out/"metrics.json").write_text(json.dumps(stats,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t[obs],y=y[obs],prior=p[obs],**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
