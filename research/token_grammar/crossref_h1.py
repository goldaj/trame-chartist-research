"""H1-525: re-entry into a prior range opens a cross-reference."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="df5c68335f543ac9397912e2433e55582f752e58"
def refs(lo,hi,nxt,tail):
    d=np.where(nxt>hi,1,np.where(nxt<lo,-1,0))
    width=hi-lo
    hit=(d[:,None,:]!=0)&(width[:,None,:]>1e-14)&(tail[:,:,None]>=lo[:,None,:])&(tail[:,:,None]<=hi[:,None,:])
    any_hit=hit.any(2)
    first=any_hit.argmax(1);closed=any_hit.any(1)
    row=np.arange(len(lo));h=hit[row,first]
    fifo=h.argmax(1);last=6-h[:,::-1].argmax(1)
    dist=abs(tail[row,first,None]-(lo+hi)/2)/np.maximum(width,1e-14)
    near=np.where(h,dist,np.inf).argmin(1)
    def attach(j):return np.c_[d[row,j]*closed,(8+first-j)*closed/15]
    return np.where(closed,first+1,0),attach(fifo),attach(last),attach(near),h.sum(1)
def semantic(a):
    op,hi,lo,cl=np.moveaxis(a,-1,0)
    k,z,w,v,count=refs(lo[:,:7],hi[:,:7],cl[:,1:8],cl[:,8:])
    s=np.sign(np.round(cl-op,12));m=s.reshape(-1,4,4).mean(2)
    j=np.arange(8)[None,:]<k[:,None];u=s[:,8:]>0
    f=np.c_[k/8,(j*u).sum(1)/np.maximum(k,1),(~j*u).sum(1)/np.maximum(8-k,1)]
    return m,f,z,w,v,count
def check():
    lo=np.array([[0,1,10,10,10,10,10.]])
    hi=np.array([[4,3,11,11,11,11,11.]])
    nxt=np.array([[5,0,10,10,10,10,10.]])
    tail=np.array([[9,2,2,2,2,2,2,2.]])
    k,f,l,n,h=refs(lo,hi,nxt,tail)
    assert k[0]==2 and h[0]==2 and f[0,0]==1 and l[0,0]==-1
    assert refs(lo,hi,nxt,tail+30)[0][0]==0
    for v,w in zip(refs(lo,hi,nxt,tail),refs(lo+10,hi+10,nxt+10,tail+10)):np.testing.assert_equal(v,w)
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-tr.H1);x[55,3]=9;y,b=source(t,x,o-tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1);m,l,z,w,v,count=semantic(a)
    common=np.c_[m,l]
    obs=dict(cross=np.c_[common,z],recent=np.c_[common,w],near=np.c_[common,v],boundary=common,margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      closed=int((count[adj]>0).sum()),multiple=int((count[adj]>1).sum()),
      fifo_near_diff=int(np.any(z[adj]!=v[adj],axis=1).sum()),
      fifo_recent_diff=int(np.any(z[adj]!=w[adj],axis=1).sum()),
      decisions_vs_boundary=int(((pred["cross"]>p)!=(pred["boundary"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
