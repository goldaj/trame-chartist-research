from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="6f945372fa2337658beff028ea9bd4655961b248"
def glyph(p,c):
    out=np.zeros((len(p),3))
    for k in range(1,5):
        h=np.stack([(p[:,j:j+k]==c[:,-k:]).all(axis=(1,2)) for j in range(8-k)],axis=1)
        n=h.sum(1); ok=n>0
        out[ok]=np.c_[np.full(len(p),k/4),n/7,(h*p[:,k:,0]).sum(1)/np.maximum(n,1)][ok]
    return out
def encode(a):
    op,hi,lo,cl=a.transpose(2,0,1)
    s=np.stack((np.sign(np.round(cl-op,12)),np.sign(np.round((hi-np.maximum(op,cl))-(np.minimum(op,cl)-lo),12))),axis=2)
    p,c=s[:,:8],s[:,8:]
    m=np.c_[(p==1).mean(1),(p==-1).mean(1),(c==1).mean(1),(c==-1).mean(1)]
    return m,glyph(p,c),glyph(np.roll(p,3,axis=1),c)
def fixture():
    p=np.array([[[1,0],[1,1],[0,1],[-1,-1],[-1,1],[0,-1],[1,0],[-1,1]]])
    c=np.concatenate((p[:,2:6],p[:,2:6]),axis=1)
    shifted=np.roll(p,3,axis=1)
    np.testing.assert_equal(np.sort(p[:,:,0]*3+p[:,:,1],axis=1),np.sort(shifted[:,:,0]*3+shifted[:,:,1],axis=1))
    assert glyph(p,c)[0,0]==1 and glyph(shifted,c)[0,0]<1
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=source(ht,hx,end);m,z,w=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],length=np.c_[m,z[:,:2]],margins=m)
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
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      max_suffix_counts={str(k):int((z[adj,0]==k/4).sum()) for k in range(5)},
      decisions_vs_length=int(((pred["cross"]>p)!=(pred["length"]>p)).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
