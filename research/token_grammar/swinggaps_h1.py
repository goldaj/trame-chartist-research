from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="0f3bc2e492d00bfc32840589305688b193bbea65"
def glyph(d,s):
    x,y,z=d.T;tot=x+y+z
    v=(x+z-2*y)/tot
    return np.c_[v,(z-x)/tot,v*s]
def encode(a):
    op,hi,lo,cl=a[:,8:].transpose(2,0,1)
    r=np.round(hi-lo,12)
    ix=np.sort(np.argsort(-r,axis=1,kind="stable")[:,:4],axis=1)
    body=np.sign(np.round(cl-op,12));b=np.take_along_axis(body,ix,axis=1)
    peak=np.take_along_axis(r,ix,axis=1).mean(1);total=r.mean(1)
    d=np.diff(ix,axis=1);w=np.roll(d,-1,axis=1);np.testing.assert_equal(np.sort(d,axis=1),np.sort(w,axis=1))
    m=np.c_[np.divide(peak,total,out=np.zeros_like(total),where=total>0),b.mean(1),b[:,-1],ix[:,0]/7,ix[:,-1]/7,np.sort(d,axis=1)/7]
    return m,glyph(d,b[:,-1]),glyph(w,b[:,-1])
def fixture():
    d=np.array([[3,1,2]])
    rot=np.roll(d,-1,axis=1)
    np.testing.assert_equal(np.sort(d,axis=1),np.sort(rot,axis=1))
    assert d.sum()==rot.sum() and glyph(d,np.array([1.]))[0,0]!=glyph(rot,np.array([1.]))[0,0]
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
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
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
      swung_positive=int((z[adj,0]>0).sum()),swung_negative=int((z[adj,0]<0).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
