from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="d72cd81db84fccf834307b63adf1163d10a4d212"
def glyph(s,w):
    state=np.repeat(np.arange(-2,3)[None,:],len(s),axis=0)
    for i in range(s.shape[1]):
        state=np.clip(state+s[:,i,None],-2,2)
        state=np.where((abs(state)==2)&(state*w[:,i,None]<0),0,state)
    n=1+(np.diff(np.sort(state,axis=1),axis=1)>0).sum(1)
    return np.c_[n/5,state.mean(1)/2,state[:,2]/2]
def encode(a):
    op,hi,lo,cl=a.transpose(2,0,1)
    s=np.sign(np.round(cl-op,12));w=np.sign(np.round((hi-np.maximum(op,cl))-(np.minimum(op,cl)-lo),12))
    m=np.c_[s.mean(1),w.mean(1),(s!=0).mean(1),(w!=0).mean(1),s[:,-1],w[:,-1]]
    rot=np.roll(w,3,axis=1);np.testing.assert_equal(np.sort(w,axis=1),np.sort(rot,axis=1))
    return m,glyph(s,w),glyph(s,rot),glyph(s,np.zeros_like(w))
def fixture():
    s=np.ones((1,16));w=np.zeros_like(s);w[0,-1]=-1
    assert glyph(s,w)[0,2]==0 and glyph(s,np.roll(w,3,axis=1))[0,2]==1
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
    a,ok=source(ht,hx,end);m,z,w,f=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],noreset=np.c_[m,f],margins=m)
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
      synchronized=int(np.isclose(z[adj,0],.2).sum()),synchronized_noreset=int(np.isclose(f[adj,0],.2).sum()),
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
