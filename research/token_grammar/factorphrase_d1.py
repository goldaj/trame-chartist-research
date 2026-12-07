"""Compose eight closed factorized tokens for the daily target."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read, summary

from research.token_grammar.factortoken_h1 import scan, links, bits

PROTOCOL="1584bd8e72dc49852e2302088576991eff5e6a82"

def join(t,stream,o):
    ends,x,runs,allruns=stream
    idx=np.searchsorted(ends,o,side="right")-1
    ix=np.clip(idx[:,None]-np.arange(7,-1,-1),0,len(ends)-1)
    oi=np.minimum(np.searchsorted(t,o),len(t)-1)
    ok=(idx>=7)&(o==t[oi])&(runs[ix[:,0]]==allruns[oi])&(runs[ix[:,-1]]==allruns[oi])
    age=(o-ends[ix[:,-1]])/tr.H1
    return x[ix],age,ok

def check():
    w=np.zeros((1,8,6)); w[0,:,0]=[1,1,-1,-1,1,1,-1,-1]; w[0,:,1]=[.5,.75,1,.75,.5,.75,1,.75]
    assert not np.array_equal(links(w,list(range(8))),links(w,[0,2,1,3,4,6,5,7]))
    t=np.arange(80)*tr.H1
    t[49:]+=tr.H1
    r=np.resize([.03,-.01,-.02,.04,.05,-.08],80)
    v=1+np.arange(len(t),dtype=float)
    for k in (False,True):
        prefix=scan(t[:60],r[:60],v[:60],k)
        new=r.copy(); new[60:]*=-30
        whole=scan(t,new,v,k)
        n=len(prefix[0])
        for a,b in zip(prefix[:3],whole[:3]): np.testing.assert_array_equal(a,b[:n])
        assert not join(t,whole,t[[49]])[-1].any()
        assert join(t,whole,t[[77]])[-1].all()

def main(out):
    check()
    folder=Path("input")
    assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",folder,tr.H1)
    raw=np.round(np.log(hx[:,3]/hx[:,0]),12)
    modes={}; masks=[]; geometry={}
    for k,on in [("fixed",False),("adaptive",True)]:
        stream=scan(ht,raw,hx[:,4],on)
        w,age,ok=join(ht,stream,t-tr.DAY)
        masks.append(ok)
        geom=w[:,:,1]*4
        geometry[k]=dict(last_duration_counts=np.bincount(geom[ok,-1].astype(int),minlength=5)[2:5].tolist(),
                         mean_covered_hours=float(geom[ok].sum(1).mean()),mean_open_age_hours=float(age[ok].mean()))
        m=np.c_[w.reshape(len(t),-1),age/4]
        modes[k+"_bare"]=m
        modes["cross" if on else "fixed_true"]=np.c_[m,links(w,list(range(8)))]
        modes[k+"_placebo"]=np.c_[m,links(w,[0,2,1,3,4,6,5,7])]
    ok=masks[0]&masks[1]
    pred={key:q.copy() for key in ("base",*modes)}
    adj=np.zeros(len(t),bool)
    mo=tr.month(t)
    for d in np.unique(mo):
        start=int(d.astype("datetime64[s]").astype(int))
        train=ok&(t<start-20*tr.DAY); ev=ok&(mo==d)
        if train.sum()<90 or not ev.any(): continue
        adj|=ev
        for key,z in modes.items(): pred[key][ev]=tr.fit(z,q,y,train,ev)
    assert adj.any() and all(np.array_equal(z[~adj],q[~adj]) for z in pred.values())
    correct=(q>p)==y
    repair={key:[int((~correct&((v>p)==y)).sum()),int((correct&((v>p)!=y)).sum())] for key,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                h1_sha256=tr.SOURCE,reference_sha256=ref,coverage=int(ok.sum()),adjustable=int(adj.sum()),
                geometry=geometry,repairs_damages=repair,logscore_bits={key:bits(y,v) for key,v in pred.items()},
                pooled=summary(t,y,p,pred),matched=summary(t[adj],y[adj],p[adj],{key:v[adj] for key,v in pred.items()}))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    import sys
    main(Path(sys.argv[1]))
