"""Transport timing between body and wick mass on the same side."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="c0fff37b83e12c9e8e04f232bbabb95be4a68711"
def pack(b,w):
    features=[];masks=[]
    for side in (1,-1):
        a=np.maximum(side*b,0);d=np.maximum(side*w,0)
        x=a.sum(1);y=d.sum(1);ok=(x>0)&(y>0)
        z=np.cumsum(a/np.where(ok,x,1)[:,None]-d/np.where(ok,y,1)[:,None],axis=1)
        features.extend((np.where(ok,z.mean(1),0),np.where(ok,abs(z).mean(1),0)))
        masks.append(ok)
    return np.column_stack(features),np.column_stack(masks)
def check():
    a=np.array([[1.,0.,0.,0.]]);b=np.array([[0.,0.,1.,0.]])
    z,ok=pack(a,b);np.testing.assert_equal(z,[[.5,.5,0,0]]);np.testing.assert_equal(ok,[[True,False]])
    np.testing.assert_equal(pack(20*a,.1*b)[0],z)
    np.testing.assert_equal(pack(b,a)[0],[[-.5,.5,0,0]])
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);x[56:,:4]*=10
    g,b=source(t,x,o);assert a.all() and b.all();np.testing.assert_equal(f,g)
def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    op,hi,lo,cl=np.moveaxis(a,-1,0);den=np.maximum(hi-lo,1e-14)
    b=np.clip(np.round(cl-op,12)/den,-1,1)
    w=np.clip(np.round(np.minimum(op,cl)-lo-(hi-np.maximum(op,cl)),12)/den,-1,1)
    x,good=pack(b,w);f,_=pack(b,np.c_[np.roll(w[:,:15],1,axis=1),w[:,15]])
    m=np.c_[b.mean(1),w.mean(1),b[:,-1],w[:,-1]]
    obs=dict(cross=np.c_[m,x],rotated=np.c_[m,f],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,z in obs.items(): pred[kn][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      sides_covered_pct=(100*good[adj].mean(0)).tolist(),
      mean_transport=x[adj].mean(0).tolist(),rotated_mean_transport=f[adj].mean(0).tolist(),
      word_diff_pct=float(100*np.any(abs(x[adj]-f[adj])>1e-10,axis=1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
