"""Test whether signed cancellation links two temporal layers."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.loopnest_h1 import check as check_source
PROTOCOL="58886340fef55a84b6ae55033e8d03cfaa400c57"
SEED=20261208
N=16

def source(t,x,origin):
    wanted=origin[:,None]-np.arange(15,-1,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,wanted),len(t)-1)
    return np.log(x[i,:4]),(t[i]==wanted).all(1)

def reduce(r,offset=0):
    lots=[];net=0.
    for i,x in enumerate(r,offset):
        net+=x
        while lots and lots[-1][1]*x<0:
            old,y=lots.pop()
            v=y+x
            if abs(v)<=1e-14:x=0.;break
            if y*v>0:
                lots.append((old,v));x=0.;break
            x=v
        if abs(x)>1e-14:lots.append((i,x))
        assert abs(sum(v for _,v in lots)-net)<1e-10
    return lots

def pack(r,wall=False):
    a=[]
    for row in r:
        z=reduce(row[:8])+reduce(row[8:],8) if wall else reduce(row)
        v=sum(abs(q) for _,q in z)
        den=max(sum(abs(row)),1e-14)
        a.append([v/den,sum((15-j)*abs(q) for j,q in z)/max(v,1e-14)/16,
                  len(z)/16,sum(q for j,q in z if j<8)/den])
    return np.array(a)

def check():
    check_source()
    a=np.r_[np.ones(8),-np.ones(8)][None,:]
    np.testing.assert_equal(pack(a)[0],[0,0,0,0])
    assert pack(a,True)[0,0]==1
    assert reduce(a[0,:8])==list(enumerate(np.ones(8)))
    t=np.arange(75)*tr.H1;x=np.tile([10.,14.,9.,11.,1.],(75,1));o=t[[55]]
    f,a=source(t,x,o);x[56:,:4]*=10
    g,b=source(t,x,o);assert a.all() and b.all();np.testing.assert_equal(f,g)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);a,ok=source(ht,hx,t-tr.H1)
    op,hi,lo,cl=np.moveaxis(a,-1,0);r=np.round(cl-op,12)
    strength=np.clip(abs(r)/np.maximum(hi-lo,1e-14),0,1)
    m=np.c_[r.sum(1)/np.maximum(abs(r).sum(1),1e-14),np.sign(r[:,-1]),strength.mean(1),strength[:,-1]]
    ix=np.r_[np.random.default_rng(SEED).permutation(15),15]
    x=pack(r);f=pack(r,True);w=pack(r[:,ix])
    obs=dict(cross=np.c_[m,x],wall=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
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
      residual_mass_mean_pct={k:float(100*v[adj,0].mean()) for k,v in (("current",x),("wall",f),("shuffled",w))},
      window_diff_vs_wall_pct=float(100*(abs(x[adj,0]-f[adj,0])>1e-10).mean()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
