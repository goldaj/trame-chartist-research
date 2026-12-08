from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="cde564f4f5783adf3b4d8efbb8536b9232ecd61b"
def trend(v):
    r=np.diff(v,axis=1)
    return ((r>0).sum(1)>=6)|((r<0).sum(1)>=6)
def glyph(r,s,large):
    limit=s*np.where(large,1,.25)
    a=np.sign(r)*(abs(r)>limit[:,None])
    return np.c_[(a!=0).mean(1),a.mean(1),(a[:,:-1]*a[:,1:]<0).mean(1)]
def encode(a):
    s=np.round(a[:,:,3],12)
    l,r=s[:,:8],np.diff(s[:,8:],axis=1)
    z=trend(l);w=trend(np.roll(l,3,axis=1))
    v=np.maximum(np.median(abs(np.diff(l,axis=1)),axis=1),1e-12)
    m=np.c_[v,z,r.sum(1)/(np.maximum(abs(r).sum(1),1e-12)),np.sign(r).mean(1)]
    return m,glyph(r,v,z),glyph(r,v,w),glyph(r,v,np.zeros(len(r),bool)),glyph(r,v,np.ones(len(r),bool)),z,w
def fixture():
    x=np.arange(8)[None,:]
    y=x[:,[0,2,1,4,3,6,5,7]]
    assert trend(x)[0] and not trend(y)[0]
    np.testing.assert_equal(np.sort(x,axis=1),np.sort(y,axis=1))
    r=np.full((1,7),.5)
    assert glyph(r,np.array([1.]),trend(x))[0,0]==0 and glyph(r,np.array([1.]),trend(y))[0,0]==1
    a=np.zeros((1,16,4));a[0,:8,3]=x[0];b=a.copy();b[0,8:,3]=q=np.arange(17,25)
    ma,*_=encode(a);mb,*_=encode(b);np.testing.assert_equal(ma[:,:2],mb[:,:2])
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w,l,h,st,rt=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],low=np.c_[m,l],high=np.c_[m,h],margins=m)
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
      trend_windows=int(st[adj].sum()),trend_diff_vs_rotate=int((st[adj]!=rt[adj]).sum()),
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
