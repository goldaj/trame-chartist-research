"""Measure ordinal pivot aliasing before fitting a new decoder."""
import json,numpy as np
from pathlib import Path
from hashlib import sha256
from research.trame_parallel.valid_ordinal_disjoint_support import tr,read,extrema,validate_minute_sources
def ends(x):
    p=np.zeros(len(x),int);q=p.copy()
    for k in range(5,x.shape[1]+1):
        a,A,b,B=extrema(x[:,:k])
        hit=(a>=3)&(b>=3)&((A&B).sum(1)==1)
        p[(p==0)&hit]=k
        m=hit&(q==0)
        if not m.any():continue
        X=x[m,:k];v=(A&B)[m].argmax(1)
        without=X[~(np.arange(k)==v[:,None])].reshape(-1,k-1)
        af,_,bf,_=extrema(without)
        ii=np.flatnonzero(m)[(af<a[m])&(bf<b[m])]
        q[ii]=k
    return p,q
def fixture():
    x=np.array([[3,2,0,1,3,1,0],[0,1,2,1,0,1,2]],float)
    p,q=ends(x)
    assert p.tolist()==[7,5] and q.tolist()==[0,5]
def run():
    fixture();root=Path(".");f=root/"input"
    pins=validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    mt,mx=read("M1",f,60);ht,hx=read("H1",f,tr.H1);out={}
    for name,get,t,x,lag,step,orig,pad in [("H1",lambda:tr.hourly(root,54),mt,mx,3*tr.H1,900,ht,20*tr.H1),("D1",lambda:tr.daily_record(root,38),ht,hx,2*tr.DAY,6*tr.H1,ht[ht%tr.DAY==0],20*tr.DAY)]:
        ev,ref=get();o=ev["t"];assert o.max()<tr.END
        d=lambda s:int(np.datetime64(s,"s").astype(int))
        train=orig[(orig>=d("2013-01-01"))&(orig<d("2017-01-01")-pad)]
        parts={}
        for tag,O in [("TRAIN",train),("MONITOR",o)]:
            k=dict(n=0,possible=0,mandatory=0,changed=0,lost=0,later=0)
            for batch in range(0,len(O),1024):
                tt=O[batch:batch+1024]
                grid=tt[:,None]-lag-step*np.arange(11,-1,-1)
                j=np.minimum(np.searchsorted(t,grid),len(t)-1);p=x[j,3]
                v=(grid==t[j]).all(1)&(p>0).all(1)&np.isfinite(p).all(1)
                a,b=ends(p[v])
                k["n"]+=int(v.sum());k["possible"]+=int((a>0).sum());k["mandatory"]+=int((b>0).sum())
                k["changed"]+=int((a!=b).sum());k["lost"]+=int(((a>0)&(b==0)).sum());k["later"]+=int((b>a).sum())
            parts[tag]=k
        out[name]=dict(parts,reference_sha256=ref)
    return dict(result=out,minute_pins=pins,fit=False)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
