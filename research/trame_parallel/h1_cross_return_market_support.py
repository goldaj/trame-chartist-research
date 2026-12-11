import json
from collections import Counter
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.triangleecho_h1_864 import tape
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
H=3600
def encode(xs,ys):
 x=y=lo=hi=fixed=0;closed=[]
 for u,v in zip(map(int,xs),map(int,ys)):
  if not (u or v):continue
  m=x*v-y*u;a=abs(u*v)
  lo+=m-a;hi+=m+a;fixed+=m+u*v
  x+=u;y+=v
  if x==0 and y==0:
   z="plus" if lo>0 else "minus" if hi<0 else "zero" if lo==hi==0 else "unknown"
   closed.append((z,fixed))
   lo=hi=fixed=0
 return closed
def main():
 f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
 ht,hx=read("H1",f,H);p=dict(zip(ht[hx[:,4]>0],np.log(hx[hx[:,4]>0,3])))
 btc,bpins,_=tape(Path("."),"ETHBTC");usd,upins,_=tape(Path("."),"ETHUSDT")
 assert len([z for z in bpins if z[:4]=="2021"])==12 and len([z for z in upins if z[:4]=="2021"])==12
 assert upins["2021-07"]=="7048eb9eec2a091a3550f16870b93165eb21885ba6e217dac28682aebf248241"
 documented=json.loads(Path("research/s3r_exotic/ethphase_pins.json").read_text())
 assert all(documented[k]==v for k,v in bpins.items())
 start=int(np.datetime64("2021-01-01","s").astype(int))
 def inputs(m,t,lag):
  end=t-H-lag
  seq=[m.get(end-i*H) for i in range(8,-1,-1)]
  if any(x is None for x in seq):return None
  d=np.diff(seq);return np.where(abs(d)<.0001,0,np.sign(d)).astype(int)
 def fixture():
  assert encode([1,0,-1,0],[0,1,0,-1])==[("plus",2)]
  assert encode([1,-1],[1,-1])==[("unknown",2)]
 fixture()
 names=("ethbtc","ethusdt","ethbtc_delayed")
 out={k:Counter() for k in names};bymonth={};pairs=Counter()
 for t in range(start,tr.END,H):
  x=inputs(p,t,0);y=inputs(btc,t,0);z=inputs(usd,t,0);w=inputs(btc,t,3*H)
  if any(k is None for k in (x,y,z,w)):continue
  month=str(np.datetime64(t,"s"))[:7];monthly=bymonth.setdefault(month,{k:Counter() for k in names})
  labels=[]
  for name,k in zip(names,(y,z,w)):
   v=encode(x,k)
   for c in (out[name],monthly[name]):
    c["n"]+=1;c["with_closure"]+=bool(v);c["closures"]+=len(v)
    c["with_known_signed_closure"]+=any(z in ("plus","minus") for z,_ in v)
    c["invented_nonzero_in_fixed_order"]+=sum(z=="unknown" and value!=0 for z,value in v)
    c.update(z for z,_ in v)
   labels.append(v[-1][0] if v else "open")
  pairs["ethbtc_versus_usdt_last_token_diff"]+=labels[0]!=labels[1]
  pairs["ethbtc_versus_lag_last_token_diff"]+=labels[0]!=labels[2]
 return dict(cohort=out,by_month=bymonth,paired=pairs,ethbtc_2021_pins={k:v for k,v in bpins.items() if k[:4]=="2021"},
             ethusdt_2021_pins={k:v for k,v in upins.items() if k[:4]=="2021"}, btc_pin=tr.SOURCE,no_labels=True)
if __name__=="__main__":print(json.dumps(main(),indent=2,sort_keys=True))
