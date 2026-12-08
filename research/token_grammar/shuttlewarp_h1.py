"""H1-662: bounded dynamic alignment of two contemporaneous candle words."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.cancelwall_h1 import source
from research.token_grammar.wickchoir import read,summary
PROTOCOL="dd98480f2dba22ea189ea3451d23dac9b3e28750"
def warp(a,b):
    n,k=a.shape;cost=np.full((k,k,n),np.inf)
    lag=np.zeros((k,k,n),int);other=lag.copy()
    cost[0,0]=abs(a[:,0]-b[:,0]);r=np.arange(n)
    for i in range(k):
        for j in range(max(0,i-1),min(k,i+2)):
            if (i,j)==(0,0):continue
            sources=[(p,q,w) for p,q,w in ((i-1,j-1,0),(i-1,j,1),(i,j-1,1))
                     if min(p,q)>=0 and abs(p-q)<=1]
            c=np.stack([cost[p,q]+.05*w for p,q,w in sources])
            win=np.argmin(c,axis=0)
            cost[i,j]=c[win,r]+abs(a[:,i]-b[:,j])
            lag[i,j]=np.stack([lag[p,q] for p,q,w in sources])[win,r]+j-i
            other[i,j]=np.stack([other[p,q]+w for p,q,w in sources])[win,r]
    # Each horizontal+vertical pair contributes one visit beyond the k diagonal visits.
    w=other[-1,-1];assert (w%2==0).all()
    return np.c_[cost[-1,-1]/k,lag[-1,-1]/(k+w//2),w/(2*k)]
def brute(a,b,i=0,j=0):
    c=abs(a[i]-b[j]);k=len(a)
    if i==j==k-1:return c
    return c+min(brute(a,b,u,v)+.05*w for u,v,w in ((i+1,j+1,0),(i+1,j,1),(i,j+1,1))
                 if max(u,v)<k and abs(u-v)<=1)
def encode(x):
    op,hi,lo,cl=x[:,-8:,:].transpose(2,0,1)
    span=np.maximum(np.round(hi-lo,12),1e-12)
    a=np.round(cl-op,12)/span
    b=np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12)/span
    m=np.c_[a.mean(1),b.mean(1),abs(a).mean(1),abs(b).mean(1),a[:,-1],b[:,-1]]
    diagonal=np.c_[abs(a-b).mean(1),np.zeros((len(a),2))]
    return m,warp(a,b),diagonal,warp(a,b[:,[0,1,3,2,5,4,6,7]])
def check():
    a=np.zeros((1,8));b=a.copy();a[0,3]=1;b[0,4]=1
    v=warp(a,b)[0];assert v[0]<abs(a-b).mean() and v[1]>0 and v[2]>0
    import itertools
    s=np.array(list(itertools.product((-1,0,1),repeat=3)))
    x=np.repeat(s,len(s),axis=0);y=np.tile(s,(len(s),1))
    np.testing.assert_allclose(warp(x,y)[:,0]*3,[brute(c,d) for c,d in zip(x,y)],rtol=0,atol=1e-12)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1))
    o=t[[55]]-2*tr.H1;f,a=source(t,x,o);g=x.copy();g[54:,:4]*=10;g,b=source(t,g,o)
    assert a.all() and b.all()
    for i,j in zip(encode(f),encode(g)):np.testing.assert_equal(i,j)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);x,ok=source(ht,hx,t-2*tr.H1);m,f,r,u=encode(x)
    obs=dict(cross=np.c_[m,f],diagonal=np.c_[m,r],margins=m,swapped=np.c_[m,u])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for month in np.unique(mo):
        start=int(month.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);te=ok&(mo==month)
        if train.sum()<720 or not te.any(): continue
        adj|=te
        for kn,v in obs.items():pred[kn][te]=tr.fit(v,q,y,train,te)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      warped_windows=int((f[adj,2]>0).sum()),mean_signed_lag=float(f[adj,1].mean()),
      different_words=int((f[adj]!=r[adj]).any(1).sum()),
      changed_vs_diagonal=int(((pred["cross"]>p)!=(pred["diagonal"]>p)).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
