"""Close a daily phrase using price envelopes in volume time."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.clockrace_d1 import source,check as check_source
PROTOCOL="57afe9a120440142ca9f57b3902625e8a67c07d5"
SEED=20261208

def hull(t,x,direction):
    out=[]
    for j in range(len(t)):
        while len(out)>1:
            a,b=out[-2:]
            cross=(t[b]-t[a])*(x[j]-x[b])-(x[b]-x[a])*(t[j]-t[b])
            if direction*cross>1e-13:break
            out.pop()
        out.append(j)
    return np.array(out)

def token(p,v):
    x=np.r_[0,np.cumsum(p)]
    x/=max(np.ptp(x),1e-12)
    t=np.r_[0,np.cumsum(np.clip(v,.02,8))];t/=t[-1]
    assert np.all(np.diff(t)>0)
    low=hull(t,x,1); high=hull(t,x,-1)
    lo=np.interp(t,t[low],x[low]);hi=np.interp(t,t[high],x[high])
    assert np.all(lo<=x+1e-10) and np.all(x<=hi+1e-10)
    integrate=lambda a: float(np.dot(np.diff(t),(a[:-1]+a[1:])*.5))
    def edge(ids):
        a,b=ids[-2:]; span=t[b]-t[a]
        return [span,np.clip((x[b]-x[a])/span,-8,8)/8,len(ids)/len(x)]
    return [integrate(hi-lo),integrate(x-(hi+lo)/2),*edge(high),*edge(low)]

def check():
    check_source()
    p=np.array([1.,1.]);a=token(p,[1.,3.]);b=token(p,[3.,1.])
    assert a[4]>a[7] and b[4]<b[7]
    np.testing.assert_allclose(token(p*12,[1.,3.]),a)
    q=token(p,[1.,1.]);assert q[0]==0 and q[4]==q[7]==2/3

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);r,v,ok=source(ht,hx,t-tr.DAY)
    ii=np.r_[np.random.default_rng(SEED).permutation(15),15]
    pack=lambda vol:np.array([token(a,b) for a,b in zip(r,vol)])
    c=pack(v);f=pack(np.ones_like(v));w=pack(v[:,ii])
    m=np.c_[np.clip(r.sum(1),-12,12)/12,np.clip(abs(r).mean(1),0,4)/4,
               np.clip(r[:,-1],-4,4)/4,np.clip(v.mean(1),0,4)/4]
    obs=dict(cross=np.c_[m,c],fixed=np.c_[m,f],shuffled=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY);ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for kn,v_ in obs.items(): pred[kn][ev]=tr.fit(v_,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v_[~adj],q[~adj]) for v_ in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      different_vertex_counts=int((adj&(c[:,[4,7]]!=f[:,[4,7]]).any(1)).sum()),
      mean_width={k:float(v[adj,0].mean()) for k,v in (("current",c),("fixed",f),("shuffled",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
