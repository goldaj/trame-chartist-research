"""Cross-horizon G.17 outcome alignment by edition and by UTC origin day."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar import industrypulse_h1 as hi,industryday_d1 as dd
PROTOCOL="725622a3dc9a9e9bf8a73279b1034bb90ffd53df"
def rank(x):
    _,inv,counts=np.unique(x,return_inverse=True,return_counts=True)
    mid=np.cumsum(counts)-(counts+1)/2.
    return mid[inv]
def rho(x,y):
    a=rank(x);b=rank(y);a-=a.mean();b-=b.mean()
    d=np.linalg.norm(a)*np.linalg.norm(b)
    return float(a@b/d) if d else None
def check():
    assert abs(rho(np.array([1.,2.,3.]),np.array([3.,2.,1.]))+1)<1e-14
    np.testing.assert_equal(rank(np.array([-2,0,0,2])),[0,1.5,1.5,3])
def read(root,ref,mod):
    root=Path(root);path=root/"private_predictions.npz"
    p=np.load(path);meta=json.loads((root/"metrics.json").read_bytes())
    assert meta["protocol"]==mod.PROTOCOL
    assert meta["implementation_sha256"]==sha256(Path(mod.__file__).read_bytes()).hexdigest()
    d,rf=ref
    assert meta["reference_sha256"]==rf
    for k in ("t","y","prior"):np.testing.assert_equal(p[k],d[k])
    np.testing.assert_equal(p["base"],d["cut" if mod==hi else "additive"])
    return p,meta,sha256(path.read_bytes()).hexdigest()
def right(p,key):
    return ((p[key]>p["prior"])==p["y"]).astype(int)
def report():
    check();h,hm,hsha=read("exotic607/a",tr.hourly(Path("."),54),hi)
    d,dm,dsha=read("daily522/a",tr.daily_record(Path("."),38),dd)
    at,v,src=hi.releases();assert src==hm["source_pins"]==dm["source_pins"]
    assert h["t"].max()<tr.END and d["t"].max()<tr.END
    origin_h=h["t"]-tr.H1;origin_d=d["t"]-tr.DAY
    gt=((at+tr.H1)//tr.H1+1)*tr.H1;gd=((at+tr.H1)//tr.DAY+1)*tr.DAY
    _,_,live_h,jh=hi.state(origin_h,gt,v,tr.H1,72)
    _,_,live_d,jd=hi.state(origin_d,gd,v,tr.DAY,6)
    np.testing.assert_equal(jh,h["edition"]);np.testing.assert_equal(jd,d["edition"])
    ah=h["adjustable"];ad=d["adjustable"]
    assert not (ah&~live_h).any() and not (ad&~live_d).any()
    assert abs(np.sum(ah)-3168)==0 and abs(np.sum(ad)-258)==0
    dh=right(h,"cross")-right(h,"base");dy=right(d,"cross")-right(d,"base")
    result=[];kept=0;hours=0
    for j in np.intersect1d(jh[ah],jd[ad]):
        hd=[];di=[]
        for i in np.flatnonzero(ad&(jd==j)):
            w=ah&(jh==j)&(origin_h>=origin_d[i])&(origin_h<origin_d[i]+tr.DAY)
            if w.sum()<12:continue
            kept+=1;hours+=w.sum();hd.extend(dh[w]);di.append(dy[i])
        if hd:result.append((np.mean(hd),np.mean(di)))
    x,y=np.array(result).T
    ix=(np.random.default_rng(20261208).integers(len(x),size=(2000,(len(x)+2)//3,1))+np.arange(3)[None,None,:])%len(x)
    ix=ix.reshape(2000,-1)[:,:len(x)]
    boots=[rho(x[i],y[i]) for i in ix];vals=[v for v in boots if v is not None]
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_archive_sha256=dict(h1=hsha,d1=dsha),joint_editions=len(x),joint_days=int(kept),joint_hours=int(hours),
      both_positive=int(((x>0)&(y>0)).sum()),both_negative=int(((x<0)&(y<0)).sum()),
      opposite=int((x*y<0).sum()),ties_at_least_one=int(((x==0)|(y==0)).sum()),
      rank_correlation=rho(x,y),ci95_block3=np.quantile(vals,[.025,.975]).tolist(),bootstrap_defined=len(vals),
      rank_correlation_lag=rho(x[:-1],y[1:]),rank_correlation_same_on_lag_support=rho(x[1:],y[1:]),
      mean_episode_delta_h1=float(x.mean()),mean_episode_delta_d1=float(y.mean()))
if __name__=="__main__":
    print(json.dumps(report(),sort_keys=True,indent=2))
