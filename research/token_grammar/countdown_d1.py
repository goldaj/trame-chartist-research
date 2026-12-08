from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="3c74fcec389ebb6a6c0c5f8cacc6afc7c5b4dcd0"
def gather(t,x,o):
    wants=o[:,None]-np.arange(15,-1,-1)*tr.H1
    j=np.minimum(np.searchsorted(t,wants),len(t)-1)
    return x[j],(t[j]==wants).all(1)
def first(a):
    mask=a.any(1)
    return mask,a.argmax(1)
def glyph(r,v,s):
    rm,ri=first(r);vm,vi=first(v);both=rm&vm
    dr=(vi-ri)/8
    return np.c_[dr*both,(vi==ri)&both,dr*s[np.arange(len(r)),ri]*both]
def encode(a):
    r=np.round(np.log(a[:,:,3])-np.log(a[:,:,0]),12);v=a[:,:,4]
    b=abs(r[:,8:])>2*np.median(abs(r[:,:8]),axis=1)[:,None]
    u=v[:,8:]>2*np.median(v[:,:8],axis=1)[:,None]
    s=np.sign(r[:,8:])
    mask,pos=first(b)
    m=np.c_[mask,u.any(1),b.mean(1),u.mean(1),s[np.arange(len(b)),pos]*mask]
    return m,glyph(b,u,s),glyph(b,np.roll(u,3,axis=1),s)
def check():
    a=np.array([[False,True]+[False]*6]);b=np.roll(a,3,axis=1);s=np.ones_like(a)
    assert glyph(a,b,s)[0,0]==3/8 and glyph(a,a,s)[0,1]==1
    b[0,-1]=True
    assert glyph(a,b,s)[0,0]==3/8
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    f,a=gather(t,x,o-2*tr.H1);x[54,3]=8;y,b=gather(t,x,o-2*tr.H1)
    assert a.all() and b.all();np.testing.assert_equal(encode(f),encode(y))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);end=t-tr.DAY-2*tr.H1
    a,ok=gather(ht,hx,end);m,z,w=encode(a)
    obs=dict(cross=np.c_[m,z],rotate=np.c_[m,w],margins=m)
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
      differing_word_vs_rotate=int((z[adj]!=w[adj]).any(1).sum()),
      both=int((m[adj,0]*m[adj,1]).sum()),volume_first=int((z[adj,0]<0).sum()),
      same_time=int(z[adj,1].sum()),decisions_vs_margins=int(((pred["cross"]>p)!=(pred["margins"]>p)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
