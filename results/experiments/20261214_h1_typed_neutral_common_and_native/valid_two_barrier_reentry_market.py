from pathlib import Path
import numpy as np
from collections import Counter
import sys,hashlib,gzip,json,csv,datetime as dt
SH={2016:'c8cd9b559355101b5c7d17d55e6334c9c243c022efadb692356f4fb2693d7335',2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def load(p,year):
    assert hashlib.sha256(p.read_bytes()).hexdigest()==SH[year]
    epoch=dt.datetime(year,1,1,tzinfo=dt.timezone.utc)
    n=(dt.datetime(year+1,1,1,tzinfo=dt.timezone.utc)-epoch).days
    A=np.full((n*1440,2),np.nan)
    with gzip.open(p,'rt') as f:
        for x in csv.DictReader(f):
            t=dt.datetime.fromisoformat(x['datetime_utc']);assert t.year==year and t.second==0 and t.utcoffset()==dt.timedelta(0)
            i=int((t-epoch).total_seconds())//60
            if i==len(A)-1:continue
            assert np.isnan(A[i,0]);A[i]=float(x['open']),float(x['close'])
    A=A.reshape(-1,60,2);good=np.isfinite(A).all(axis=(1,2))
    t=np.flatnonzero(good)+(int(epoch.timestamp())//3600)
    B=A[good];assert np.all(B>0)
    return t,np.log(B[:,:,1]/B[:,0,0,None])*1e4
def emit(P,b,step):
    state=np.zeros(len(P),dtype='int8');when=np.zeros(len(P),dtype='int8')
    for j in range(step-1,60,step):
        v=P[:,j];prev=state.copy()
        first=(prev==0)&(np.abs(v)>=b)
        opp=(np.abs(prev)==1)&(v*prev<=-b)
        close=(np.abs(prev)==2)&(v*prev>=0)
        state[first]=np.sign(v[first])
        state[opp]*=2
        state[close]=3*np.sign(prev[close])
        when[close]=j+1
    return state,when
def run(files):
    out={}
    for year,p in zip(SH,files):
        t,P=load(p,year);assert len(t)==len(P)
        for b in (10,25):
            A,a=emit(P,b,1);B,z=emit(P,b,5);both=(a>0)&(z>0)
            assert np.all(z[both]>=a[both])
            out[f'{year}:{b}']=dict(eligible=len(t),fine_first=int(np.count_nonzero(A)),fine_opposed=int(np.count_nonzero(np.abs(A)>=2)),fine_emit=int(np.count_nonzero(a)),coarse_emit=int(np.count_nonzero(z)),only_m1=int(np.count_nonzero((a>0)&(z==0))),only_m5=int(np.count_nonzero((z>0)&(a==0))),both=int(both.sum()),different_first_side=int(np.count_nonzero((A!=B)&both)),median_minutes_add=float(np.median(z[both]-a[both])) if both.any() else None)
    return out
if __name__=='__main__':print(json.dumps(run(list(map(Path,sys.argv[1:]))),indent=2))
