"""WORLD: conservative daily auction phase pilot, 2012–21 only."""
from pathlib import Path
from datetime import datetime,date,time,timedelta
from hashlib import sha256
import json
import numpy as np
from research.trame_parallel.world_auction_phase_clock import SOURCES as S,PINS as P,NY
SOURCES=("experiments-local/world_auction_ladder_2012_14/sources/body.json",*S)
PINS=("e8275de1668412c0901555575ce44b2fdf664222fc31bb02e2561428a1fbd9da",*P)
from research.trame_parallel.world_kc_labor_pilot import fit
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather
def releases():
    data=[]
    for path,pin in zip(SOURCES,PINS):
        raw=Path(path).read_bytes();assert sha256(raw).hexdigest()==pin
        data.extend((date.fromisoformat(x["auction_date"]),x["reopening"]=="Yes",float(x["bid_to_cover_ratio"]))
          for x in json.loads(raw)["data"] if x["original_security_term"]=="10-Year")
    data.sort();z=[]
    for i,(d,r,v) in enumerate(data):
        assert 2012<=d.year<=2021
        pr=[x for x in data[:i] if 2<=(d-x[0]).days<=100];same=[x for x in pr if x[1]==r]
        stamp=lambda u,h,mm:int(datetime.combine(u,time(h,mm),NY).timestamp())
        a=pr[-1] if pr else (d,False,v);b=same[-1] if same else (d,False,v)
        z.append((stamp(d,0,0),stamp(d+timedelta(days=2),23,59),stamp(d+timedelta(days=3),23,59),bool(same),r,v-a[2],v-b[2],(d-a[0]).days,(d-b[0]).days))
    assert len(set(q[0] for q in z))==len(z)==122
    return np.array(z)
def features(x,t,lag):
    idx=np.searchsorted(x[:,1+lag],t,side="right")-1; ix=np.maximum(idx,0)
    age=t-x[ix,0];active=(idx>=0)&(age>=0)&(age<=35*tr.DAY)&(x[ix,3]>0)
    blind=np.c_[age/(35*tr.DAY),x[ix,4],x[ix,7:9]/100]
    return idx,active,blind,np.c_[blind,x[ix,5]],np.c_[blind,x[ix,6]],np.c_[blind,np.sign(x[ix,6])]
def main():
    root=Path(".");ed=releases();dt,base=tr.daily_record(root,38)
    assert sha256(tr.files(root/"input","H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    t,y,p,q=[dt[k] for k in ("t","y","prior","additive")]
    assert len(t)==1826 and max(t)<tr.END
    ht,hv=read("H1",root/"input",tr.H1);step=tr.DAY
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%step==0)]
    hist,valid=gather(ht,np.log(hv[:,3]),ts,step,1)
    yy=hist[:,-1]>hist[:,0];ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    id0,ok,clock,naive,phase,sign=features(ed,ts,0)
    id1,ok1,lateclock,_,latephase,_=features(ed,ts,1)
    common=valid&ok&ok1
    train=common&(ts<stamp("2017-01-01")-20*step)
    mon=common[ii];ev=ii[mon]
    n,m=len(set(id0[train])),len(set(id0[ev]))
    assert n>=20 and m>=55
    pp={"base":q.copy()}
    for name,x,e in [("cross",phase,id0),("clock",clock,id0),("naive",naive,id0),("sign",sign,id0),("delay",latephase,id1),("delay_clock",lateclock,id1)]:
        pp[name]=q.copy();pp[name][mon]=np.clip(q[mon]+.5*fit(x,yy,train,ev,e),0,1)
    print(json.dumps(dict(train=int(train.sum()),matched=int(mon.sum()),distinct_train=n,distinct_monitor=m,score=summary(t,y,p,pp),reference_sha256=base),sort_keys=True,indent=2))
if __name__=="__main__":main()

