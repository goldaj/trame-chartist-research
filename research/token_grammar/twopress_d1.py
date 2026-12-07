"""Mixed market stress and network pressure with frozen clocks."""
import argparse,json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
from research.s3r_d1.macrocross_d1_141 import source, join_source, arms, VIX_PIN
from research.s3r_d1.blockclock import native, signature
from research.s3r_exotic.blockbeat_h1_284 import NET_PIN
PROTOCOL="9cc23c3552131852bfb5a079f66399125d517ee4"

def network(o,net):
    values=[]
    for lag in (3,10):
        r=[signature(j-lag*tr.DAY,net) for j in o]
        values.append(np.stack([v[:3] if v is not None else np.full(3,np.nan) for v in r]))
    return values

def combine(m,n,old):
    plain=np.c_[m,n]
    def fields(a):
        return np.c_[plain,m[:,1]*a[:,2],m[:,0]*a[:,0]]
    return dict(macro=m,network=n,plain=plain,cross=fields(n),shift=fields(old))

def check():
    tr.check()
    end=50*tr.DAY
    net={k:np.ones(3) for k in range(0,end+tr.DAY,tr.DAY)}
    net[end-3*tr.DAY]=np.array([2.,3.,5.])
    n,old=network(np.array([end]),net)
    m=np.array([[.4,.8,.32]])
    a=combine(m,n,old)
    assert (a['cross'][0,-2:] > a['shift'][0,-2:]).all()
    net[end-2*tr.DAY]=np.ones(3)*50
    for k,v in combine(m,*network(np.array([end]),net)).items():
        np.testing.assert_array_equal(a[k],v)
    del net[end-10*tr.DAY]
    assert not np.isfinite(network(np.array([end]),net)[1]).all()

def run(folder,out):
    check()
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dat,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dat[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    root=Path(".")
    vp=root/"macro_sources/vix_2015_2021.csv"
    assert sha256(vp.read_bytes()).hexdigest()==VIX_PIN
    data=np.genfromtxt(vp,delimiter=",",names=True,dtype=None,encoding="ascii")
    vt=data["date"].astype("datetime64[s]").astype(np.int64)
    assert np.all(np.diff(vt)>0) and (data["close"]>0).all() and vt[-1]<tr.END
    dates,dollars,vix=join_source(*source(root/"dollar_sources"),vt,data["close"])
    m,valid=arms(t-tr.DAY,dates,dollars,vix,int(np.datetime64("2019-02-01","s").astype(int)))
    m=m["macrocross"][:,[1,3,5]]
    meta,net=native(root/"network_sources",False)
    assert meta["sha256"]==NET_PIN
    n,old=network(t-tr.DAY,net)
    ok=valid&np.isfinite(n).all(1)&np.isfinite(old).all(1)
    obs=combine(m,n,old)
    m=tr.month(t)
    pred={k:q.copy() for k in ("base",*obs)}
    adjust=np.zeros(len(t),bool)
    for k in np.unique(m):
        now=int(k.astype("datetime64[s]").astype(int))
        trn=ok&(t<now-20*tr.DAY)
        ev=ok&(m==k)
        if trn.sum()<90 or not ev.any(): continue
        adjust|=ev
        for key,z in obs.items(): pred[key][ev]=tr.fit(z,q,y,trn,ev)
    assert adjust.any() and all(np.array_equal(z[~adjust],q[~adjust]) for z in pred.values())
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
           h1_sha256=tr.SOURCE,network_pin=NET_PIN,vix_pin=VIX_PIN,dollar_pins={p.name:sha256(p.read_bytes()).hexdigest() for p in (root/"dollar_sources").glob("*.csv")},reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adjust.sum()),
           pooled=summary(t,y,p,pred),matched=summary(t[adjust],y[adjust],p[adjust],{k:z[adjust] for k,z in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adjust,**pred)
    print(json.dumps(r["pooled"]))
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--data",type=Path,default=Path("input"))
    a=p.parse_args()
    run(a.data,a.out)
