import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.trame_parallel.world_kc_labor_pilot import load,features,fit,gather,tr,read,summary
def run():
  root=Path('.');folder=root/'input'
  h=sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest();assert h==tr.SOURCE
  ed,pins=load();assert len(ed)==89
  d,pin=tr.daily_record(root,38)
  t,y,p,q=[d[k] for k in ("t","y","prior","additive")]
  step=tr.DAY;assert len(t)==1826 and max(t)<tr.END
  ht,hx=read("H1",folder,tr.H1)
  stamp=lambda x:int(np.datetime64(x,"s").astype(int))
  ts=ht[(ht>=stamp("2014-01-01"))&(ht%step==0)]
  hist,good=gather(ht,np.log(hx[:,3]),ts,step,1)
  labels=hist[:,-1]>hist[:,0];ii=np.searchsorted(ts,t)
  assert np.array_equal(ts[ii],t) and np.array_equal(labels[ii],y)
  o=ts-step
  idx,ok,clk,value,sgn=features(ed,o,0)
  lg,lgok,lgclk,lgval,lgsign=features(ed,o,step)
  legacy,legacyok,*_=features(ed,ts,0)
  avail=np.array([int(e[1].timestamp()) for e in ed])
  assert np.all(avail[idx[ok]]<=o[ok]) and np.all(avail[lg[lgok]]+step<=o[lgok])
  touched=legacyok[ii]&(avail[np.maximum(legacy[ii],0)]>o[ii])
  co=good&ok&lgok; train=co&(ts<stamp("2017-01-01")-20*step)
  mon=co[ii]; ev=ii[mon]; assert train.sum()>600
  pp={"base":q.copy()}
  for k,x,e in [("cross",value,idx),("clock",clk,idx),("sign",sgn,idx),("delay",lgval,lg),("delay_clock",lgclk,lg)]:
    pp[k]=q.copy();pp[k][mon]=np.clip(q[mon]+.5*fit(x,labels,train,ev,e),0,1)
  return dict(reference_sha256=pin,input_sha256=h,source_pins=pins,train=int(train.sum()),matched=int(mon.sum()),
   editions_train=len(set(idx[train])),editions_test=len(set(idx[ev])),changed_editions=int((legacy[ii]!=idx[ii]).sum()),
   unavailable_origin_legacy=int(touched.sum()),score=summary(t,y,p,pp))
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))
