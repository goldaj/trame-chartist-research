"""WORLD: changes in archived Treasury curves in a chronology-matched H1/D1 pilot."""
from pathlib import Path
from datetime import datetime,date,time,timedelta
from hashlib import sha256
from zoneinfo import ZoneInfo
import xml.etree.ElementTree as ET
import numpy as np
import json
from research.trame_parallel.world_rates_vix import FROZEN,NS
from research.trame_parallel.world_kc_labor_pilot import fit
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather
PINS=("ad46fbd9535e09927775e6cdfe6dc9e871fe911a21e5ba4549a272e9beec0f6b","a642d27190edc3300d129e7d438f89aaadb8e710b2f19f5a67d4f41be7af81f1")+tuple(FROZEN)
EARLY=Path("experiments-local/world_treasury_train_provenance/sources")
def releases():
    ny=ZoneInfo("America/New_York");data=[]
    for yr,pin in enumerate(PINS,2015):
        root=EARLY if yr<2017 else Path("treasury_sources")
        raw=(root/f"yield-{yr}.xml").read_bytes()
        assert sha256(raw).hexdigest()==pin
        for item in ET.fromstring(raw).findall(".//{*}properties"):
            name=lambda k:item.findtext("{"+NS+"}"+k)
            d=date.fromisoformat(name("NEW_DATE")[:10]);assert d.year==yr
            v=[name(f"BC_{k}YEAR") for k in (2,3,5,7,10)]
            if not all(v):continue
            u,b,c,e,l=map(float,v)
            local=lambda dd,h,mm:int(datetime.combine(dd,time(h,mm),ny).timestamp())
            data.append((local(d,0,0),local(d,23,59),local(d+timedelta(days=1),23,59),u,l-u,c-(5*u+3*l)/8,b-(2*u+c)/3,e-(3*c+2*l)/5))
    data.sort();x=np.array(data)
    assert len(set(x[:,0]))==len(x)
    return x
def features(x,t,delay):
    j=np.searchsorted(x[:,1+delay],t,side="right")-1; ix=np.maximum(j,0)
    date_age=t-x[ix,0];age=t-x[ix,1+delay]
    days_gap=x[ix,0]-x[np.maximum(ix-1,0),0]
    active=(j>0)&(age>=0)&(date_age<=3*tr.DAY)&(days_gap<=7*tr.DAY)
    clock=np.c_[date_age/(3*tr.DAY),age<tr.DAY]
    prior=np.maximum(ix-1,0);d=x[ix,3:8]-x[prior,3:8]
    return j,active,clock,np.c_[clock,d[:,:2]],np.c_[clock,d[:,:3]],np.c_[clock,d],np.c_[clock,x[ix,3:8]]
def one(root,t0,v0,ed,daily):
    step=tr.DAY if daily else tr.H1
    dt,base=tr.daily_record(root,38) if daily else tr.hourly(root,54)
    t,y,p,q=[dt[k] for k in ("t","y","prior","additive" if daily else "cut")]
    assert len(t)==(1826 if daily else 43800) and max(t)<tr.END
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=t0[(t0>=stamp("2015-01-01"))&(t0%step==0)]
    hist,valid=gather(t0,np.log(v0[:,3]),ts,step,1)
    yy=hist[:,-1]>hist[:,0];ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    id0,ok,clock,slope,bend,local,level=features(ed,ts,0)
    id1,ok1,lateclock,lateslope,latebend,latelocal,_=features(ed,ts,1)
    common=valid&ok&ok1
    train=common&(ts<stamp("2017-01-01")-20*step)
    mon=common[ii];ev=ii[mon]
    assert len(set(id0[train]))>=350 and len(set(id0[ev]))>=950
    pp={"base":q.copy()}
    for name,x,e in [("cross",local,id0),("clock",clock,id0),("slope",slope,id0),("bend",bend,id0),("level",level,id0),("delay",latelocal,id1),("delay_clock",lateclock,id1)]:
        pp[name]=q.copy()
        pp[name][mon]=np.clip(q[mon]+.5*fit(x,yy,train,ev,e),0,1)
    return dict(train=int(train.sum()),matched=int(mon.sum()),distinct_train=len(set(id0[train])),distinct_monitor=len(set(id0[ev])),score=summary(t,y,p,pp),reference_sha256=base)
def main():
    root=Path(".");a=releases()
    assert sha256(tr.files(root/"input","H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    t,v=read("H1",root/"input",tr.H1)
    print(json.dumps(dict(H1=one(root,t,v,a,False),D1=one(root,t,v,a,True),sessions=len(a),curve_pins=PINS,script_sha256=sha256(Path(__file__).read_bytes()).hexdigest()),indent=2,sort_keys=True))
if __name__=="__main__":main()


