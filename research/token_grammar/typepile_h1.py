"""Compose volume-typed opposite hourly letters without retroactive closure."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.jointletter_h1 import encode,check as check_source
PROTOCOL="a192d754fdb95ff2ceaa4ee7d7f61c94798b04bb"
SEED=20261208

def parse(signs,kinds,mode):
    n=len(signs);p=[];closed=0;duration=0
    idx=0 if mode=="queue" else -1
    for i,(s,k) in enumerate(zip(signs,kinds)):
        if s==0:continue
        if p and p[idx][0]==-s and (mode=="untyped" or p[idx][1]==k):
            _,_,j=p.pop(idx);duration+=i-j;closed+=1
        else:p.append((s,k,i))
    assert 2*closed+len(p)==sum(s!=0 for s in signs)
    net=[sum(s for s,k,_ in p if k==v)/n for v in (0,1)]
    age=(n-1-p[-1][2])/n if p else 0
    return [len(p)/n,age,closed/n,duration/(n*max(1,closed)),*net]

def pack(s,k,mode):return np.array([parse(a,b,mode) for a,b in zip(s,k)])

def align(t,z,seen,o):
    h=o[:,None]-np.arange(12,0,-1)*tr.H1
    i=np.minimum(np.searchsorted(t,h),len(t)-1)
    return z[i],(t[i]==h).all(1)&seen[i].all(1)

def check():
    check_source()
    s=[1,1,-1,-1];typ=[0,1,1,0]
    assert parse(s,typ,"stack")[0]==0
    assert parse(s,typ,"queue")[0]==.5
    assert parse(s,[0,1,0,1],"stack")[0]==1
    t=np.arange(20)*tr.H1; o=t[[18]]; z=np.arange(20)%10;v=np.ones(20,bool)
    a,aa=align(t,z,v,o);z[18:]=-5
    b,bb=align(t,z,v,o);assert aa.all() and bb.all();np.testing.assert_equal(a,b)

def run(out):
    check();folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.hourly(Path("."),54);t,y,p,q=(dt[x] for x in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1);z,good=encode(ht,hx[:,3],hx[:,4])
    l,ok=align(ht,z,good,t-tr.H1);s=np.sign(l//2-2);k=l%2
    ix=np.r_[np.random.default_rng(SEED).permutation(11),11]
    x=pack(s,k,"stack");u=pack(s,k,"untyped");f=pack(s,k,"queue");w=pack(s,k[:,ix],"stack")
    m=np.c_[s.mean(1),(s==0).mean(1),k.mean(1),s[:,-1],k[:,-1]]
    obs=dict(cross=np.c_[m,x],untyped=np.c_[m,u],queue=np.c_[m,f],permuted=np.c_[m,w],margins=m)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.H1);ev=ok&(mo==d)
        if train.sum()<720 or not ev.any(): continue
        adj|=ev
        for kn,r in obs.items(): pred[kn][ev]=tr.fit(r,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
      pattern={k:dict(mean_open=float(a[adj,0].mean()*12),mean_closed=float(a[adj,2].mean()*12),
      completely_closed=int((adj&(a[:,0]==0)).sum())) for k,a in (("typed",x),("untyped",u),("queue",f),("permuted",w))},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
