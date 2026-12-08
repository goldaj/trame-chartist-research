"""Query past candle ranges at the last known close."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
PROTOCOL="df212565efd9eedc2fb7823f65fd2705bfd2065f"
SEED=20261208
N=16

def source(t,x,origin):
    wanted=origin[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return np.log(x[i,:4]),(t[i]==wanted).all(1)

def features(a,mode):
    o,h,l,c=np.moveaxis(a,-1,0)
    anchor=np.median(c[:,-4:],axis=1) if mode=="median" else c[:,-1]
    lo=np.minimum(o,c) if mode=="body" else l
    hi=np.maximum(o,c) if mode=="body" else h
    hit=(anchor[:,None]>=lo[:,:15]-1e-12)&(anchor[:,None]<=hi[:,:15]+1e-12)
    start=hit&~np.c_[np.zeros(len(hit),bool),hit[:,:-1]]
    ix=np.max(np.where(hit,np.arange(15)[None,:],-1),axis=1)
    dist=15-ix
    mm=np.maximum(np.median((h-l)[:,:15],axis=1,keepdims=True),1e-14)
    width=np.clip((h-l)[:,:15]/mm,0,4)/4
    sig=np.sign(np.round(c-o,12))
    count=hit.sum(1)
    z=np.c_[hit.mean(1),start.sum(1)/15,dist/16,
            (width*hit).sum(1)/np.maximum(1,count), (sig[:,:15]*hit).sum(1)/np.maximum(1,count),hit[:,-1]]
    m=np.c_[sig.mean(1),sig[:,-1],width.mean(1),np.clip((h[:,-1]-l[:,-1])/mm[:,0],0,4)/4]
    return z,hit,m

def check():
    check_source()
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);assert a.all()
    assert features(f,"range")[1].all() and features(f,"body")[1].all()
    x[55,3]=15;g,_=source(t,x,o)
    assert not features(g,"range")[1].any() and features(g,"range")[0][0,2]==1
    np.testing.assert_allclose(features(g+4,"range")[0],features(g,"range")[0])
    x[56:,:4]*=10
    np.testing.assert_equal(g,source(t,x,o)[0])

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    x,s,m=features(a,"range");f,g,_=features(a,"body");w,j,_=features(a,"median")
    obs=dict(cross=np.c_[m,x],body=np.c_[m,f],median=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,v in obs.items(): pred[kn][ev]=tr.fit(v,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      touch={k:dict(hit_pct=float(100*v[adj].mean()),window_no_hit_pct=float(100*(~v[adj].any(1)).mean()))
             for k,v in (("current",s),("body",g),("median",j))},
      window_diff_vs_body_pct=float(100*(s[adj]!=g[adj]).any(1).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
