"""H1-510: encode two-sided fence breaches without inventing intrabar order."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="7913c112cc49bfed369cf66abdede0306dba8fed"
def grammar(u,d):
    hit=u|d;anyhit=hit.any(1);j=hit.argmax(1);i=np.arange(len(u))
    side=u[i,j].astype(int)-d[i,j];amb=u[i,j]&d[i,j]
    opp=np.where(side[:,None]>0,d,u)&(np.arange(8)[None,:]>j[:,None])&(side[:,None]!=0)
    found=opp.any(1)
    return np.c_[(j+1)*anyhit/8,side,amb,np.where(found,opp.argmax(1)-j,0)/8,found*side]
def features(a):
    ceiling=a[:,:8,1].max(1);floor=a[:,:8,2].min(1)
    u=a[:,8:,1]>ceiling[:,None];d=a[:,8:,2]<floor[:,None]
    c=a[:,8:,3];uc=c>ceiling[:,None];dc=c<floor[:,None]
    hi=a[:,:,1].max(1);lo=a[:,:,2].min(1)
    m=np.c_[u.mean(1),d.mean(1),(2*c[:,-1]-hi-lo)/np.maximum(hi-lo,1e-14)]
    ix=[6,5,4,3,2,1,0,7];z=grammar(u,d)
    return m,z,grammar(u[:,ix],d[:,ix]),grammar(uc,dc)
def check():
    u=np.array([[1,0,0,0,0,0,0,0]],bool);d=np.roll(u,2,axis=1)
    np.testing.assert_equal(grammar(u,d)[0],[.125,1,0,.25,1])
    np.testing.assert_equal(grammar(d,u)[0],[.125,-1,0,.25,-1])
    np.testing.assert_equal(grammar(u,u)[0],[.125,0,1,0,0])
    t=np.arange(80)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(80,1));o=t[[55]]
    x[51,1]+=5
    a,ok=source(t,x,o-tr.H1);x[55,2]-=3
    b,g=source(t,x,o-tr.H1)
    assert (ok&g).all();np.testing.assert_equal(features(a),features(b))
def run(out):
    check();folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-2*tr.H1)
    m,z,w,c=features(a)
    obs=dict(cross=np.c_[m,z],reverse=np.c_[m,w],close=np.c_[m,c],margins=m)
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
      states={k:dict(first_hit=int((v[adj,0]>0).sum()),first_dual=int(v[adj,2].sum()),two_sides_known_order=int((v[adj,4]!=0).sum())) for k,v in (("cross",z),("reverse",w),("close",c))},
      order_words_differ=int(np.any(z[adj]!=w[adj],axis=1).sum()),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
