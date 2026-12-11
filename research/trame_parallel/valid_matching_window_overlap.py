from pathlib import Path
import json,numpy as np
from research.token_grammar import disjoint_match_obstruction_h1_1122 as h,disjoint_match_obstruction_d1_1022 as d
stamp=lambda s:int(np.datetime64(s,"s").astype(int))
def counts(t,unit,width):
    gap=np.diff(t);take=[];last=-10**12
    for v in t:
        if v-last>=width*unit:take.append(v);last=v
    return dict(raw=len(t),consecutive_runs=int((gap>unit).sum()+bool(len(t))),disjoint_greedy=len(take))
def one(m,period,offset):
  ht,hx=m.read("H1",Path("input"),m.tr.H1)
  t=ht[(ht%period==0)&(ht>=stamp("2012-01-01"))&(ht<stamp("2022-01-01"))]
  _,valid,active=m.make(ht,hx,t-offset*period)
  out={}
  for n,a,b in [('early','2012-01-01','2017-01-01'),('long','2013-01-01','2017-01-01'),('short','2015-01-01','2017-01-01'),('monitor','2017-01-01','2022-01-01')]:
    end=stamp(b)-(20*period if n!='monitor' else 0)
    ts=t[valid&active&(t>=stamp(a))&(t<end)]
    out[n]={str(w):counts(ts,period,w) for w in (14,38)}
  return out
print(json.dumps(dict(H1=one(h,3600,3),D1=one(d,86400,2)),indent=2,sort_keys=True))
