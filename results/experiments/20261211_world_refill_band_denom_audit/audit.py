"""Fit-free observed block/mempool replay; input arguments are private local paths."""
import bisect,csv,hashlib,json,sys
from pathlib import Path
from statistics import median
a=Path(sys.argv[1])
assert hashlib.sha256(a.read_bytes()).hexdigest()=="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
b=sorted((int(r[2]),int(r[0])) for r in csv.reader(a.open()))
bt=[x[0] for x in b]
out={}
idx=int(sys.argv[2])
for p in sys.argv[3:]:
 p=Path(p)
 raw=p.read_text().strip()
 x=json.JSONDecoder().raw_decode(raw[5:])[0]
 dates=[t*1000 for t,*_ in x]
 vals=[(sum(v),sum(v[idx:])) for _,_,v,_ in x]
 steps=[]; share=[]; prior=[]; reversed_order=0; post_zero=0; negatives=0; over_one=0; residual=[]
 for i in range(1,len(b)-1):
  t,height=b[i]
  if b[i-1][1]!=height-1 or b[i+1][1]!=height+1: continue
  ci=bisect.bisect_left(dates,t)-1
  pi=bisect.bisect_left(dates,t+60000)
  fi=bisect.bisect_left(dates,t+1200000)
  if not (0<=ci<pi<fi<len(dates)):continue
  if t-dates[ci]>720000 or dates[pi]-t>720000 or dates[fi]-t>1800000:continue
  if dates[ci]<=bt[i-1] or dates[fi]>=bt[i+1]:continue
  total0,hi0=vals[ci]; total1,hi1=vals[pi]; total2,hi2=vals[fi]
  if not (total0>total1>0 and total2>total1):continue
  st=(hi2-hi1)/(total2-total1); base=hi1/total1; pre=hi0/total0
  post_zero+=hi1==0; negatives+=st<0; over_one+=st>1; residual.append(base)
  steps.append(st);share.append((hi2*total1>hi1*total2)-(hi2*total1<hi1*total2))
  prior.append((hi2*total0>hi0*total2)-(hi2*total0<hi0*total2))
  reversed_order+=bool((hi1*total0-hi0*total1)*share[-1]<0)
  assert (st>base)==(share[-1]>0)
 out[p.stem]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"n":len(steps),
 "higher_share":share.count(1),"unchanged_share":share.count(0),"lower_share":share.count(-1),
 "share_higher_than_pre":prior.count(1),"post_empty":post_zero,"incremental_below_zero":negatives,"incremental_above_one":over_one,"median_post_share":median(residual) if residual else None,"direction_reversals":reversed_order,
 "incremental_share_median":median(steps) if steps else None}
print(json.dumps(out,indent=2,sort_keys=True))
