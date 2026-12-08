"""D1-433: joint occupancy of actual price intervals, not a local common intersection."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="53053ad494090c3742dfdb969bdaa49e939d4e0b"
def cover(lo,hi):
    e=np.sort(np.c_[lo,hi],axis=1)
    w=np.diff(e,axis=1);k=e[:,:-1]+w/2
    hit=(k[:,:,None]>=lo[:,None,:])&(k[:,:,None]<=hi[:,None,:])
    a=hit[:,:,:lo.shape[1]//2].sum(2);b=hit[:,:,lo.shape[1]//2:].sum(2)
    u=np.maximum((w*((a+b)>0)).sum(1),1e-14)
    return np.c_[(w*((a>0)&(b>0))).sum(1)/u,(w*((a==0)&(b>0))).sum(1)/u-(w*((b==0)&(a>0))).sum(1)/u,(w*((a>1)&(b>1))).sum(1)/u]
def fit_token(a):
    l=a[:,:,2];h=a[:,:,1];c=a[:,-1,3];r=h-l
    lo=l.min(1);hi=h.max(1);scale=np.maximum(hi-lo,1e-14)
    m=np.c_[(2*c-hi-lo)/scale,(r[:,8:].sum(1)-r[:,:8].sum(1))/np.maximum(r.sum(1),1e-14)]
    j=np.r_[np.arange(0,16,2),np.arange(1,16,2)]
    hull=cover(np.c_[l[:,:8].min(1),l[:,8:].min(1)],np.c_[h[:,:8].max(1),h[:,8:].max(1)])
    return m,cover(l,h),cover(l[:,j],h[:,j]),hull
def check():
    l=np.array([[0,3,1,2.]])
    h=np.array([[1,4,2,3.]])
    a=cover(l,h)
    np.testing.assert_equal(a,[[0,0,0]])
    np.testing.assert_equal(a,cover(l+10,h+10))
    assert cover(np.array([[0.,1.]]),np.array([[4.,3.]]))[0,0]==.5
    h[0,0]=2;assert cover(l,h)[0,0]>0
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(f,y)
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.DAY-2*tr.H1);m,z,w,l=fit_token(a)
    obs=dict(cross=np.c_[m,z],parity=np.c_[m,w],hull=np.c_[m,l],margins=m)
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,x in obs.items():pred[kn][ev]=tr.fit(x,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      mean_overlap={k:float(v[adj,0].mean()) for k,v in (("current",z),("parity",w),("hull",l))},
      multi_overlap=float(z[adj,2].mean()),different_overlap_vs_hull=int((abs(z[adj,0]-l[adj,0])>1e-12).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
