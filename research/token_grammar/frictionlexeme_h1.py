from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.ethpunct_d1 import gather
PROTOCOL="fe19fea72b874119086070c87b5f946dfefcd3c5"
def glyph(x,s):
    a=x[:,:-1];b=x[:,1:];m=(a==1)&(b==-1);n=(a==-1)&(b==1)
    return np.c_[m.mean(1),n.mean(1),((m|n)*s[:,:-1]).mean(1)]
def encode(a):
    d=np.round(np.log(a[:,:,3]/a[:,:,0]),12);v=a[:,:,4]
    assert (v>=0).all()
    ar=abs(d[:,8:])>np.median(abs(d[:,:8]),axis=1)[:,None]
    vr=v[:,8:]>np.median(v[:,:8],axis=1)[:,None]
    z=ar.astype(int)-vr;u=np.sign(d[:,8:]);r=d[:,8:]
    j=np.r_[0,np.roll(np.arange(1,7),2),7]
    m=np.c_[(z==1).mean(1),(z==-1).mean(1),(u>0).mean(1),r.sum(1)/np.maximum(abs(r).sum(1),1e-14)]
    return m,glyph(z,u),glyph(z[:,j],u[:,j])
def check():
    a=np.array([[0,1,-1,1,0,0,0,0]])
    b=a[:,[0,1,3,2,4,5,6,7]]
    np.testing.assert_equal(np.sort(a,axis=1),np.sort(b,axis=1))
    assert not np.array_equal(glyph(a,np.ones_like(a)),glyph(b,np.ones_like(a)))
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,0.],(80,1));o=t[[55]]
    f,a=gather(t,x,o-2*tr.H1,16);x[54,3]=8;y,b=gather(t,x,o-2*tr.H1,16)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-2*tr.H1
    a,ok=gather(ht,hx,end,16);m,z,w=encode(a)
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
      some_opposition=int((z[adj,:2]>0).any(1).sum()),
      decisions_vs_rotate=int(((pred["cross"]>p)!=(pred["rotate"]>p)).sum()),
      decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
