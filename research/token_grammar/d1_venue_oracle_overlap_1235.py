import json,sys,itertools,hashlib
from pathlib import Path
from fractions import Fraction as F
def run(p):
 raw=Path(p).read_bytes();j=json.loads(raw)
 n0,n1=j["class_counts"];s=j["pooled"]["scores"]["base"]["ba"]
 C=j["changes_by_arm"]
 a,b,e,f=[C[k]["corrected_by_class"] for k in ("stamp","cross","only_stamp","only_bitfinex")]
 ns=[n0,n1]
 upper=[min(x-u,y-v) for x,y,u,v in zip(a,b,e,f)]
 feasible=set();bases=[]
 for k0 in range(n0+1):
  k1=round((2*s-k0/n0)*n1)
  if not(0<=k1<=n1) or abs((k0/n0+k1/n1)/2-s)>1e-12:continue
  if any(k>n-max(x,y) for k,n,x,y in zip((k0,k1),ns,a,b)):continue
  if any(k<max(C[u]["lost_by_class"][i] for u in ("stamp","cross")) for i,k in enumerate((k0,k1))):continue
  bases.append((k0,k1))
  low=[max(0,x+y-(n-k)) for x,y,n,k in zip(a,b,ns,(k0,k1))]
  for h,l in itertools.product(range(low[0],upper[0]+1),range(low[1],upper[1]+1)):
   c0=a[0]+b[0]-h;c1=a[1]+b[1]-l
   score=(F(k0+c0,n0)+F(k1+c1,n1))/2
   check=(F(k0,n0)+F(k1,n1)+F(c0,n0)+F(c1,n1))/2
   assert score==check
   feasible.add((h,l,score))
 assert feasible and bases
 accepted=[(h,l) for h,l,s in sorted(feasible) if s>=F(3,5)]
 return dict(n=sum(ns),base=s,base_classes=bases,min_oracle=float(min(s for _,_,s in feasible)),
             max_oracle=float(max(s for _,_,s in feasible)),overlap_candidates=len(feasible),candidates_at_60=len(accepted),
             max_total_overlap_with_60=max(sum(z) for z in accepted) if accepted else None,
             pins=hashlib.sha256(raw).hexdigest(),region_at_60=accepted)
if __name__=="__main__":print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
