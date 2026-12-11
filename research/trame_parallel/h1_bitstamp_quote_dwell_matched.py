import csv,gzip,json,sys,math
from bisect import bisect_left
from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
PIN={"2020-11-01":"738baf3e990bf46c91a54ef8a3806f7323016f9421a1aca9915bc0a313049eac","2021-11-01":"48ee6b97d4dc57d69ca22803be3ef73d6f8f0fd625f4ecddd7dcdb3c95155e45"}
S=1000000; W=900*S; AGE=30*S
def comp(t,v,s,a,b,age):
 k=bisect_left(t,b);j=max(0,bisect_left(t,a)-1)
 cover=imb=spread=n=msg=0
 for i in range(j,k):
  lo=max(t[i],a);hi=min(b,t[i]+age,t[i+1] if i+1<k else b)
  if v[i] is None:continue
  if t[i]>=a:n+=1;msg+=v[i]
  w=max(0,hi-lo);cover+=w;imb+=w*v[i];spread+=w*s[i]
 c=cover/(b-a);m=imb/max(1,cover)
 return dict(coverage=c,duration=m,message=msg/max(n,1),relative_spread=spread/max(1,cover),
             robust=c*abs(m)>1-c,updates=n)
def test():
 t=[0,600,700,800,900];v=[.8,-.8,-.8,-.8,-.8];s=[0]*5
 a=comp(t,v,s,0,1000,1200)
 assert a==comp(t+[1000,1100],v+[0,1],s+[0,0],0,1000,1200)
 assert a["duration"]>0 and a["message"]<0
 assert comp([0,200,900],[.5,None,-.5],[0]*3,0,1000,500)["coverage"]==.3
def read(p,pin):
 assert sha256(p.read_bytes()).hexdigest()==pin
 t=[];v=[];s=[]
 with gzip.open(p,"rt") as f:
  for x in csv.DictReader(f):
   b,a=[float(x[k]) for k in ("bid_price","ask_price")]
   w,z=[float(x[k]) for k in ("bid_amount","ask_amount")]
   v.append((w-z)/(w+z) if 0<b<a and min(w,z)>0 else None)
   s.append(2*(a-b)/(a+b) if a+b else 0)
   t.append(int(x["local_timestamp"]))
 return t,v,s
def summ(x):
 return dict(n=len(x),median_coverage=median(y["coverage"] for y in x),min_coverage=min(y["coverage"] for y in x),
   median_updates=median(y["updates"] for y in x),median_spread_bp=1e4*median(y["relative_spread"] for y in x),
   median_absolute_mean_difference=median(abs(y["message"]-y["duration"]) for y in x),
   sign_reversals=sum(y["message"]*y["duration"]<0 for y in x),robust=sum(y["robust"] for y in x))
def main(folder):
 test();out={};pool=[[],[]]
 for day,pin in PIN.items():
  tvs=read(folder/(day+".csv.gz"),pin)
  day0=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*S)
  orig=[day0+j*3600*S for j in range(4,24)]
  pairs=[]
  for lag in (300,10800):
   vals=[]
   for o in orig:
    b=o-lag*S;assert day0<=b-W<b<o
    vals.append(comp(*tvs,b-W,b,AGE))
   pairs.append(vals)
  for acc,vals in zip(pool,pairs):acc.extend(vals)
  out[day]=dict(fresh=summ(pairs[0]),lag=summ(pairs[1]),fresh_lag_sign_reversals=sum(a["duration"]*b["duration"]<0 for a,b in zip(*pairs)))
 out["all"]=dict(fresh=summ(pool[0]),lag=summ(pool[1]),fresh_lag_sign_reversals=sum(a["duration"]*b["duration"]<0 for a,b in zip(*pool)))
 print(json.dumps({"pins":PIN,"no_labels":True,"ndates":2,"results":out},sort_keys=True,indent=2))
if __name__=="__main__":main(Path(sys.argv[1]))
