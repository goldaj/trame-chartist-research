"""Pre-registered union of BLS/FOMC calendar edit masks; diagnostic only."""
import runpy
from pathlib import Path
import sys,json
import numpy as np
from datetime import datetime
core=runpy.run_path(str(Path(__file__).parent.parent/"20261218_cpi_causal_event_edit_capacity"/"run.py"))
load,lo,hi=core["load"],core["lo"],core["hi"]
def event(s,h):
    return int(datetime.fromisoformat("2021-"+s+"T"+h).replace(tzinfo=core["NY"]).timestamp())
calendar={
 "cpi":core["release"],
 "nfp":[event(s,"08:30:00") for s in "01-08 02-05 03-05 04-02 05-07 06-04 07-02 08-06 09-03 10-08 11-05 12-03".split()],
 "fomc":[event(s,"14:00:00") for s in "01-27 03-17 04-28 06-16 07-28 09-22 11-03 12-15".split()]
}
assert len({x for seq in calendar.values() for x in seq})==32
def run(origin,y,guess,step,windows,variant):
 n=[int(np.sum(y==k)) for k in (0,1)]
 base=.5*sum(np.mean(guess[y==k]==k) for k in (0,1))
 out={}
 for w in windows:
  for shift in (-7,0,7):
   def grid(times,delay):
    anchors=[((r+shift*86400+delay+step-1)//step)*step for r in times]
    return {t+i*step for t in anchors for i in range(w) if lo<=t+i*step<hi}
   sets={k:grid(v,3600 if k=="fomc" and variant else 0) for k,v in calendar.items()}
   comb=set().union(*sets.values())
   def score(s):
    mask=np.isin(origin,sorted(s))
    c=[int(np.sum(mask&(y!=guess)&(y==k))) for k in (0,1)]
    gain=50*sum(x/d for x,d in zip(c,n))
    return dict(origins=int(mask.sum()),repairs=c,gain_pp=gain,ceiling_pct=100*base+gain)
   union=score(comb)
   out[f"{w}x{shift:+d}"]={k:score(s) for k,s in sets.items()}|{"union":union}
   out[f"{w}x{shift:+d}"]["marginal"]={}
   for k in sets:
    other=set().union(*(s for k2,s in sets.items() if k2!=k))
    out[f"{w}x{shift:+d}"]["marginal"][k]=score(comb-other)
 return dict(n=len(y),class_n=n,baseline_pct=100*base,rows=out)
if __name__=="__main__":
 h,d=map(Path,sys.argv[1:3])
 H=load(h,1,"cut","a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01")
 D=load(d,24,"additive","9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0",True)
 print(json.dumps({"H1":run(*H,3600,(6,24),False),"H1_FOMC_PLUS1":run(*H,3600,(6,24),True),"D1":run(*D,86400,(1,),False)},indent=2))
