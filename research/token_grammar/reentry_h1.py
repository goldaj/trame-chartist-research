"""Intrahour excursions from a previously fixed hourly corridor."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="a720fe15e0d67715ff248cb22f5ff602d03e6741"

def parse(z):
    n,m=z.shape
    last=np.zeros(n,int); start=np.zeros(n,int); cnt=np.zeros((n,2)); dur=np.zeros((n,2))
    for j in range(m):
        now=z[:,j]
        end=now!=last
        for k,sign in enumerate((-1,1)):
            close=end&(last==sign)
            cnt[close,k]+=1
            dur[close,k]+=j-start[close]
        start[end]=j
        last=now
    age=np.where(last!=0,m-start,0)
    return np.c_[cnt/m,dur/np.maximum(cnt,1)/m,last,age/m],cnt,age

def inputs(a,b):
    level=np.c_[np.zeros(len(a)),np.cumsum(a,axis=1)]
    level-=level[:,-1:].copy()
    lo=level.min(1); hi=level.max(1); span=np.maximum(hi-lo,1e-14)
    path=np.cumsum(b,axis=1)
    z=(path>hi[:,None]).astype(int)-(path<lo[:,None]).astype(int)
    marg=np.c_[lo/span,hi/span,(z<0).mean(1),(z>0).mean(1),
               np.clip(np.c_[path[:,-1],path.min(1),path.max(1)]/span[:,None],-4,4)]
    return z,marg

def check():
    a,b=np.array([[1,1,0,0,0]]),np.array([[1,0,1,0,0]])
    assert sorted(a[0])==sorted(b[0]) and parse(a)[1][0,1]==1 and parse(b)[1][0,1]==2
    assert parse(np.array([[0,1,1]]))[2][0]==2
    assert parse(np.array([[1,-1,0]]))[1].tolist()==[[1,1]]
    t=np.arange(80)*60; p=100*np.exp(np.cumsum(np.resize([.001,-.003,.005],len(t))))
    end=t[[60]]; a,aa=tr.take(t,p,end,60,58)
    p[61:]*=2
    b,bb=tr.take(t,p,end,60,58)
    assert aa.all() and bb.all(); np.testing.assert_array_equal(a,b)

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    pins=tr.validate_minute_sources(folder,Path("input-manifest.json"))
    dt,ref=tr.hourly(Path("."),54); t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1); mt,mx=read("M1",folder,60); o=t-tr.H1
    a,aa=tr.take(ht,hx[:,3],o-tr.H1,tr.H1,6)
    b,bb=tr.take(mt,mx[:,3],o-120,60,58)
    ok=aa&bb
    z,marg=inputs(a,b); perm=np.r_[np.random.default_rng(20261207).permutation(57),57]
    zp=z[:,perm]
    assert np.array_equal(z[:,-1],zp[:,-1])
    assert np.array_equal((z>0).sum(1),(zp>0).sum(1)) and np.array_equal((z<0).sum(1),(zp<0).sum(1))
    u,c,g= parse(z); w,cc,gg=parse(zp)
    obs=dict(cross=np.c_[marg,u],placebo=np.c_[marg,w],margins=marg)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1); ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,m1_sha256=pins,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                closed_counts_lower_upper=c[adj].sum(0).astype(int).tolist(),
                permuted_closed_counts_lower_upper=cc[adj].sum(0).astype(int).tolist(),
                open_count=int((adj&(g>0)).sum()),open_permuted=int((adj&(gg>0)).sum()),
                pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
