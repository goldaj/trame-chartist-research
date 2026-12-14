import sys,json,hashlib
from pathlib import Path
import numpy as np
import pandas as pd
def start(y):return int(pd.Timestamp(f"{y}-01-01",tz="UTC").timestamp())
def sha(path,expected): assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==expected
def token(r):
    a,b=np.triu_indices(4,1)
    x,y=r[:,a],r[:,b]
    use=(x*y<0)&(np.abs(x)!=np.abs(y))
    den=np.maximum(1,use.sum(axis=1))
    v=np.where(np.abs(y)>np.abs(x),np.sign(y),-np.sign(x))
    return np.where(use,v,0).sum(axis=1)/den
assert token(np.array([[0,0,-1,2],[-1,0,0,-2],[0,0,2,-1]])).tolist()==[1,0,-1]
def main(root):
    root=Path(root)
    src=[root/"input"/f"BTCUSD_bitstamp_1min_{year}.csv.gz" for year in (2020,2021)]
    for p,s in zip(src,("cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532","3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70")):sha(p,s)
    c=pd.concat([pd.read_csv(x,usecols=["datetime_utc","close"]) for x in src])
    when=pd.DatetimeIndex(pd.to_datetime(c.datetime_utc,utc=True)).astype("datetime64[ns, UTC]").asi8//10**9+60
    assert np.all(np.diff(when)>0) and when[-1]<=start(2022)
    raw=c.close.to_numpy();cp=np.rint(raw*100).astype(np.int64)
    assert np.max(abs(raw*100-cp))<1e-8 and np.max(cp)<10**8
    out={}
    for h in (3600,86400):
        orig=np.arange(start(2021)-h,start(2022)-h,h)
        target=orig[:,None]+np.arange(-4,1)*h//4
        idx=np.searchsorted(when,target)
        assert np.all(when[idx]==target) and np.all(idx[:,-1]-idx[:,0]==h//60)
        cts=cp[idx];move=np.sign(np.diff(cts,axis=1));rt=np.diff(np.log(raw[idx]),axis=1)
        assert np.array_equal(move,np.sign(rt))
        lo=np.minimum(cts[:,:-1],cts[:,1:]);hi=np.maximum(cts[:,:-1],cts[:,1:])
        a,b=np.triu_indices(4,1)
        opp=move[:,a]*move[:,b]<0
        ie=(hi[:,a]*lo[:,b]==hi[:,b]*lo[:,a])&opp
        fe=(abs(rt[:,a])==abs(rt[:,b]))&opp
        sig=lambda e:(np.sign(((opp&~e)*move[:,b]).sum(axis=1)))
        assert np.array_equal(sig(fe),np.sign(token(rt)))
        ex,fl,nr=sig(ie),sig(fe),sig(np.zeros_like(opp))
        out[h]=dict(n=len(orig),pairs=int(opp.sum()),ties_exact=int(ie.sum()),ties_float=int(fe.sum()),ties_changed=int((ie!=fe).sum()),sign_exact_vs_float=int((ex!=fl).sum()),sign_exact_vs_unfiltered=int((ex!=nr).sum()),zero_transitions_exact_vs_unfiltered=int(((ex==0)!=(nr==0)).sum()))
    print(json.dumps(out,indent=2))
if __name__=="__main__":main(*sys.argv[1:])
