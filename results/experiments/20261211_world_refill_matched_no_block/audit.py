"""Fit-free observed block/mempool replay; input arguments are private local paths."""
import bisect,csv,hashlib,json,sys,math
from pathlib import Path
from statistics import median
a=Path(sys.argv[1])
assert hashlib.sha256(a.read_bytes()).hexdigest()=="92b0f7347fd67a95fe5bb7473534b1d7194ad509c21b6f51013cbf62ab7d5560"
b=sorted((int(r[2]),int(r[0])) for r in csv.reader(a.open()))
bt=[x[0] for x in b]
out={}
for p in sys.argv[2:]:
 p=Path(p)
 raw=p.read_text().strip()
 x=json.JSONDecoder().raw_decode(raw[5:])[0]
 dates=[t*1000 for t,*_ in x]
 vals=[(sum(v),sum(v[28:])) for _,_,v,_ in x]
 steps=[]; share=[]; prior=[]; reversed_order=0; treated=[]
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
  treated.append((pi,fi))
  st=(hi2-hi1)/(total2-total1); base=hi1/total1; pre=hi0/total0
  steps.append(st);share.append((hi2*total1>hi1*total2)-(hi2*total1<hi1*total2))
  prior.append((hi2*total0>hi0*total2)-(hi2*total0<hi0*total2))
  reversed_order+=bool((hi1*total0-hi0*total1)*share[-1]<0)
  assert (st>base)==(share[-1]>0)
 out[p.stem]={"sha256":hashlib.sha256(p.read_bytes()).hexdigest(),"n":len(steps),
 "higher_share":share.count(1),"unchanged_share":share.count(0),"lower_share":share.count(-1),
 "share_higher_than_pre":prior.count(1),"direction_reversals":reversed_order,
 "incremental_share_median":median(steps) if steps else None}
 candidates=[]
 for pi in range(len(dates)-2):
  j=bisect.bisect_right(bt,dates[pi])-1
  if not 0<=j<len(bt)-1 or dates[pi]-bt[j]<1200000 or vals[pi][0]<=0:continue
  for fi in range(pi+1,min(pi+5,len(dates))):
   if dates[fi]>=bt[j+1]:break
   dt=dates[fi]-dates[pi]
   if 600000<=dt<=1801000 and vals[fi][0]>0:candidates.append((pi,fi))
 used=set(); used_points=set()
 diffs=[];t_ro=0;c_ro=0
 for pi,fi in treated:
  tot,hi=vals[pi]; st=hi/tot
  dur=dates[fi]-dates[pi];clock=(dates[pi]//3600000)%24//6
  eligible=[]
  for p0,p1 in candidates:
   if any(i in used_points for i in range(p0,p1+1)) or (dates[p0]//3600000)%24//6!=clock:continue
   if abs((dates[p1]-dates[p0])-dur)>61000:continue
   tt,hh=vals[p0]; dist=abs(math.log(tt/tot)); ds=abs(hh/tt-st)
   if dist>0.30 or ds>0.015:continue
   eligible.append((dist/0.30+ds/0.015,p0,p1))
  if not eligible:continue
  _,p0,p1=min(eligible)
  used_points.update(range(p0,p1+1))
  tr=vals[fi][1]/vals[fi][0]-st
  co=vals[p1][1]/vals[p1][0]-vals[p0][1]/vals[p0][0]
  diffs.append(tr-co);t_ro+=tr>0;c_ro+=co>0
 out[p.stem].update(matched=len(diffs),treated_share_rise=t_ro,control_share_rise=c_ro,
  percentile_median_diff=median(diffs) if diffs else None,
  paired_win=sum(z>0 for z in diffs),paired_lose=sum(z<0 for z in diffs))
print(json.dumps(out,indent=2,sort_keys=True))
