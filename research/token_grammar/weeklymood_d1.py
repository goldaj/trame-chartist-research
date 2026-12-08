from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="89466106c57181a6896e76045adddcd2a7ba34a6"
def efficiency(x):
    return x.sum(1)/np.maximum(abs(x).sum(1),1e-14)
def glyph(r,typ):
    s=np.sign(r);p=s[:,:-1]*s[:,1:]
    hit=p==typ[:,None]
    n=np.where(hit.any(1),hit.argmax(1)+2,0)
    k=s[np.arange(len(s)),np.maximum(n-1,0)]*(n>0)
    tail=r*(np.arange(16)[None,:]>=n[:,None])
    return np.c_[n/16,k,efficiency(tail)]
def encode(a,w):
    r=np.round(a[:,:,3]-a[:,:,0],12)
    early,late=efficiency(w[:,:7]),efficiency(w[:,7:])
    s=np.where(abs(late)>.5,1,-1);t=np.where(abs(early)>.5,1,-1)
    m=np.c_[late,early,np.sign(r).mean(1),efficiency(r)]
    return m,glyph(r,s),glyph(r,t),glyph(r,np.ones_like(s)),glyph(r,-np.ones_like(s))
def fixture():
    x=np.array([[1,1,-1,0,1,-1,-1,*[0]*9]])
    assert glyph(x,np.array([1]))[0,0]==2/16 and glyph(x,np.array([-1]))[0,0]==3/16
def check():
    fixture()
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=source(t,x,o-2*tr.H1);x[54,3]=8;y,b=source(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f,np.zeros((1,14))),encode(y,np.zeros((1,14))))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=source(ht,hx,end);q7,found=tr.take(ht,hx[:,3],t-2*tr.DAY,tr.DAY,14);ok&=found
    m,z,w,x,y0=encode(a,q7)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m,repeat=np.c_[m,x],alternate=np.c_[m,y0])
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
      closed=int((z[adj,0]>0).sum()),different_boundaries=int((z[adj,0]!=w[adj,0]).sum()),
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
