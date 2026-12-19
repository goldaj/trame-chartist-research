from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import hashlib,json,sys
def metrics(c):
 tp,fn,tn,fp=c
 return (F(tp,tp+fn)+F(tn,tn+fp))/2
def change(c,m,r,side):
 tp,fn,tn,fp=c
 if side=="up":return tp-(m-r),fn+m-r,tn+r,fp-r
 return tp+r,fn-r,tn-m+r,fp+m-r
def bound(c,m,side):
 tp,fn,tn,fp=c
 good,bad=(fp,tp) if side=="up" else (fn,tn)
 return [(r,metrics(change(c,m,r,side))) for r in range(max(0,m-bad),min(m,good)+1)]
y=(1,0,1,0,0);p=(1,1,0,0,1); c=(1,1,1,2)
for m in (1,2):
 for side,flag in (("up",1),("not_up",0)):
  vals=set()
  for subset in combinations([i for i in range(len(p)) if p[i]==flag],m):
   edit=[v if i not in subset else 1-v for i,v in enumerate(p)]
   tp=sum(a==b==1 for a,b in zip(y,edit));tn=sum(a==b==0 for a,b in zip(y,edit))
   vals.add(F(tp,4)+F(tn,6))
  assert vals=={b for _,b in bound(c,m,side)}
out={}
for name,side,exp,path in [
 ("H+1","up","fe88a0f51dc0d96c69d1133b84bef7b5d53d8d43ccd5d2878dc1b004c0062c06",sys.argv[1]),
 ("J+1","not_up","980e6bd7eb103180ac9d320823c6693d73734010040ecf841f580f1ddfa00136",sys.argv[2])]:
 raw=Path(path).read_bytes();assert hashlib.sha256(raw).hexdigest()==exp
 r=json.loads(raw)["rows"];assert set(r)=={"2020","2021"}
 c=tuple(sum(v[k] for v in r.values()) for k in ("tp","fn","tn","fp"))
 n=sum(c);assert n==(17520 if name=="H+1" else 731)
 vals=[]
 for budget in (1,5,10):
  m=n*budget//100; possible=bound(c,m,side)
  ceiling=max(v for _,v in possible)
  winner=next((k for k,v in possible if v>=F(3,5)),None)
  vals.append({"budget_pct":budget,"edits":m,"min_repairs":winner,"min_precision_pct":None if winner is None else 100*winner/m,"oracle_BA":float(100*ceiling)})
 out[name]={"n":n,"side_edited":side,"baseline":float(100*metrics(c)),"available_errors_in_side":c[3 if side=="up" else 1],"table":vals}
print(json.dumps(out,indent=2))
