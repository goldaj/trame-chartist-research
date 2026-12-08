from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="6fe9dfc8eb90fc04757e6d7e7a7099f99681c805"
def glyph(x,y,adjacent=False):
    a=x[:,0].copy();b=y[:,0].copy()
    n=np.zeros(len(x),int);net=n.copy();last=n.copy();age=np.ones_like(n)
    for k in range(1,x.shape[1]):
        d=(x[:,k]>b).astype(int)-(y[:,k]<a)
        end=d!=0
        n+=end;net+=d;last=np.where(end,d,last);age=np.where(end,1,age+1)
        if adjacent:a,b=x[:,k],y[:,k]
        else:
            a=np.where(end,x[:,k],np.maximum(x[:,k],a))
            b=np.where(end,y[:,k],np.minimum(y[:,k],b))
            assert (a<=b).all()
    return np.c_[n/x.shape[1],net/x.shape[1],age/x.shape[1],last]
def encode(a):
    op,hi,lo,cl=np.round(a[:,:,:4],12).transpose(2,0,1)
    j=np.r_[0,np.roll(np.arange(1,15),5),15]
    m=np.c_[(hi-lo).mean(1)/np.maximum(hi.max(1)-lo.min(1),1e-14),np.sign(cl[:,-1,None]-cl[:,:-1]).mean(1)]
    return m,glyph(lo,hi),glyph(lo[:,j],hi[:,j]),glyph(lo,hi,True)
def fixture():
    x=np.array([[0,1,3]]);y=np.array([[2,4,5]])
    n=glyph(x,y);a=glyph(x,y,True)
    assert n[0,0]==1/3 and n[0,3]==1 and a[0,0]==0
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
    a,ok=source(ht,hx,end);m,z,w,x=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,adjacent=np.c_[m,x])
    pred={k:q.copy() for k in ("base",*obs)};adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any():continue
        adj|=ev
        for kn,input_word in obs.items():pred[kn][ev]=tr.fit(input_word,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      some_closed=int((z[adj,0]>0).sum()),changed_vs_adjacent=int((z[adj]!=x[adj]).any(1).sum()),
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
