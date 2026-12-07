"""Parse transitions in forecast disagreement across hours as daily context."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr,grammarpick_h1 as gp
from research.token_grammar.wickchoir import summary
PROTOCOL="b1527c076140415378888b60ae13d540a51c73d7"

def windows(target_hour,daily_origin):
    # A cached forecast is issued one hour before its target.
    goal=daily_origin[:,None]-np.arange(24,0,-1)*tr.H1
    i=np.minimum(np.searchsorted(target_hour,goal),len(target_hour)-1)
    ok=(target_hour[i]==goal).all(1)
    assert np.all((target_hour[i[ok]]-tr.H1)<=(daily_origin[ok,None]-2*tr.H1))
    return i,ok

def pack(state,sign):
    result=[]
    for a,b in zip(state,sign):
        j=np.r_[0,np.flatnonzero(a[1:]!=a[:-1])+1,len(a)]
        st=j[-2];prev=st-j[-3] if len(j)>2 else 0
        result.append([(len(a)-st)/24,a[-1],prev/24,(len(j)-2)/23,b[st:].mean()])
    return np.array(result)

def check():
    t=np.arange(100)*tr.H1; o=t[[54]]
    i,ok=windows(t,o)
    assert ok.all() and i[0].tolist()==list(range(30,54))
    a=np.r_[np.zeros(22,bool),np.ones(2,bool)][None,:]
    b=np.ones_like(a,dtype=int)
    q=pack(a,b)
    assert q[0,0]==2/24 and q[0,2]==22/24 and q[0,3]==1/23
    t2=np.delete(t,31)
    assert not windows(t2,o)[1].any()

def run(out):
    check(); folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    hd,href=tr.hourly(Path("."),54)
    ht,hy,hp,hq=(hd[x] for x in ("t","y","prior","cut"))
    pool,_,refs,_=gp.inventory(ht,hy,hp,hq)
    assert len(refs)==41 and refs==json.loads(Path("exotic420/a/metrics.json").read_text())["accepted_cycles"]
    vote=pool[:,1:]>hp[:,None];cent=(hq>hp)
    dissent=(vote!=cent[:,None]).mean(1)
    sign=2*(vote.mean(1)>.5).astype(int)-1
    i,ok=windows(ht,t-tr.DAY)
    up=sign[i]; f=dissent[i]; split=f>.10
    j=np.r_[np.random.default_rng(20261207).permutation(23),23]
    marg=np.c_[up.mean(1),split.mean(1),f.mean(1)]
    a=pack(split,up);b=pack(split[:,j],up[:,j])
    obs=dict(cross=np.c_[marg,a],placebo=np.c_[marg,b],margins=marg)
    pred={k:q.copy() for k in ("base",*obs)}
    adj=np.zeros(len(t),bool);mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for k,s in obs.items(): pred[k][ev]=tr.fit(s,q,y,train,ev)
    assert adj.any() and all(np.array_equal(v[~adj],q[~adj]) for v in pred.values())
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=tr.SOURCE,reference_sha256=ref,hourly_reference_sha256=href,hourly_pool_n=len(refs),
      coverage=int(ok.sum()),adjustable=int(adj.sum()),mean_fraction_divergent_hours=float(split[adj].mean()),
      means_switches_per_path=[float(c[adj,3].mean()*23) for c in (a,b)],
      open_state_differs_from_constant=int((adj&(a[:,2]>0)).sum()),
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
