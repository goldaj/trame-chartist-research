import json
from datetime import date
from collections import Counter,defaultdict
from pathlib import Path
from research.trame_parallel.world_vix_curve import read,PINS
def s(x,y,r):
 u=x/y-1
 return int(u>r)-int(u< -r)
def main():
 p=Path("experiments-local/world_vix_curve")
 a,b=[read(p,k) for k in ("VIXCLS","VXVCLS")]
 prev=None;out=defaultdict(Counter)
 for t in sorted(a.keys()&b.keys()):
  x,y=a[t],b[t]
  if prev and t>="2017":
   date0,k,l=prev; age=(date.fromisoformat(t)-date.fromisoformat(date0)).days
   for r in (0,.01,.03):
    truth=s(x,y,r)
    for name,z in (("short",s(k,y,r)),("long",s(x,l,r)),("both",s(k,l,r))):
     for key in ("all","one" if age==1 else "gap"):
      c=out[f"{r}/{name}/{key}"];c["n"]+=1;c["match"]+=truth==z;c["opposite"]+=truth*z<0
      c["nonzero"]+=truth!=0;c["neutralized"]+=truth!=0 and z==0;c["spurious"]+=truth==0 and z!=0
  prev=(t,x,y)
 assert len(out)==27 and all(out[f"{r}/short/all"]["n"]==out[f"{r}/short/one"]["n"]+out[f"{r}/short/gap"]["n"] for r in (0,.01,.03))
 print(json.dumps({"pins":PINS,"metrics":out},sort_keys=True,indent=2))
if __name__=="__main__":main()
