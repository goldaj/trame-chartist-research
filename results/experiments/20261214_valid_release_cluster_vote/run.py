import sys,json,hashlib
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
B=lambda y:int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def load(ref,sha,key):
    assert hashlib.sha256(Path(ref).read_bytes()).hexdigest()==sha
    with np.load(ref,allow_pickle=False) as g:
        t,y,prior,p=(g[z] for z in ("t","y","prior",key))
    assert np.all(np.diff(t)>0) and t[-1]<B(2022)
    return t,y.astype(bool),prior,p
def feat(query,t,signal):
    time=t-86400+3600
    idx=np.searchsorted(time,query,side="right")-1
    j=np.maximum(idx,0);prev=np.maximum(idx-1,0)
    ok=(idx>=1)&(time[j]-time[prev]==86400)&(query-time[j]<86400)
    assert np.all(query[ok]>=time[j[ok]])
    x=signal[j].copy();z=signal[prev].copy();x[~ok]=0;z[~ok]=0
    return x,z,ok
def main(h,d):
    t,y,prior,p=load(h,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546","cut")
    tt,_,dp,pd=load(d,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383","additive")
    x,_,_=feat(t-3600,tt,np.sign(pd-dp))
    b=p>prior
    q=p+.01*np.where(x*(2*b.astype(int)-1)<0,x,0)>prior
    s=t>=B(2021)
    g=((t[s]-7200)//86400); y=y[s]; q=q[s]; b=b[s]
    G=np.stack([y,~y,(q.astype(int)-b)*y,(b.astype(int)-q)*~y],1)
    def score(a):return float((a[2]/a[0]+a[3]/a[1])/2)
    U=np.stack([G[g==k].sum(0) for k in np.unique(g)])
    S=G.sum(0); assert len(y)==8760
    repaired=int(((b!=y)&(q==y)).sum()); added=int(((b==y)&(q!=y)).sum())
    assert (repaired,added)==(205,235)
    rng=np.random.default_rng(510)
    def draws(a):return np.quantile([score(a[rng.integers(len(a),size=len(a))].sum(0)) for _ in range(2000)],[.05,.95]).tolist()
    print(json.dumps(dict(n=len(y),release_clusters=len(U),group_sizes=np.unique(np.unique(g,return_counts=True)[1]).tolist(),
        delta=score(S),iid_hourly=draws(G),release_bootstrap=draws(U),
        leave_one_release=[min(score(S-u) for u in U),max(score(S-u) for u in U)],
        net_positive=sum(score(u)>0 for u in U if min(u[:2])>0),
        net_negative=sum(score(u)<0 for u in U if min(u[:2])>0))))
if __name__=="__main__":main(*sys.argv[1:])
