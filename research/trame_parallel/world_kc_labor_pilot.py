"""WORLD: compare calendar and confirmed LMCI vintage features, frozen pilot."""
from pathlib import Path
import numpy as np
from hashlib import sha256
import json
from research.trame_parallel.world_kc_labor_full_clock import load
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather
def features(ed,t,extra):
    gate=np.array([int(x[1].timestamp()) for x in ed])+extra
    x=np.array([x[3:] for x in ed])
    idx=np.searchsorted(gate,t,side="right")-1; ii=np.maximum(0,idx)
    age=t-gate[ii]
    active=(idx>=0)&(age>=0)&(age<45*tr.DAY)
    clock=np.c_[age/(45*tr.DAY),age<tr.DAY,age<7*tr.DAY]
    values=np.c_[clock,x[ii]]
    sign=np.c_[clock,np.sign(x[ii])]
    return idx,active,clock,values,sign
def fit(x,y,train,ev,ed):
    g=ed[train];freq=np.bincount(g)
    w=1/freq[g];w/=w.sum()
    a=x[train];mu=w@a;std=np.sqrt(w@((a-mu)**2))
    std=np.where(std>1e-8,std,1);u=(a-mu)/std;v=(x[ev]-mu)/std
    f=np.linalg.solve(u.T@(w[:,None]*u)+.1*np.eye(u.shape[1]),u.T@(w*(y[train]-w@y[train])))
    return v@f
def one(root,t0,v0,ed,daily):
    step=tr.DAY if daily else tr.H1
    dt,base=tr.daily_record(root,38) if daily else tr.hourly(root,54)
    t,y,p,q=[dt[k] for k in ("t","y","prior","additive" if daily else "cut")]
    assert len(t)==(1826 if daily else 43800) and max(t)<tr.END
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=t0[(t0>=stamp("2014-01-01"))&(t0%step==0)]
    hist,valid=gather(t0,np.log(v0[:,3]),ts,step,1)
    yy=hist[:,-1]>hist[:,0];ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    id0,ok,clock,value,sign=features(ed,ts,0)
    id1,ok1,lateclock,lateval,latesign=features(ed,ts,tr.DAY)
    common=valid&ok&ok1
    train=common&(ts<stamp("2017-01-01")-20*step)
    mon=common[ii];ev=ii[mon]
    assert len(set(id0[train]))==29 and len(set(id0[ev]))==61
    pp={"base":q.copy()}
    for name,x,e in [("cross",value,id0),("clock",clock,id0),("sign",sign,id0),("delay",lateval,id1),("delay_clock",lateclock,id1)]:
        pp[name]=q.copy()
        pp[name][mon]=np.clip(q[mon]+.5*fit(x,yy,train,ev,e),0,1)
    return dict(train=int(train.sum()),matched=int(mon.sum()),distinct_train=len(set(id0[train])),distinct_monitor=len(set(id0[ev])),score=summary(t,y,p,pp),reference_sha256=base)
def main():
    root=Path(".");a,hashes=load();assert len(a)==89
    assert sha256(tr.files(root/"input","H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    t,v=read("H1",root/"input",tr.H1)
    print(json.dumps(dict(H1=one(root,t,v,a,False),D1=one(root,t,v,a,True),hours_sha256=tr.SOURCE,script_sha256=sha256(Path(__file__).read_bytes()).hexdigest()),indent=2,sort_keys=True))
if __name__=="__main__":main()
