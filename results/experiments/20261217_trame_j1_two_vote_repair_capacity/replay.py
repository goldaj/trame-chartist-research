from fractions import Fraction
from pathlib import Path
import contextlib, hashlib, io, json, sys

replay, scripts, root = map(Path, sys.argv[1:4])
b = replay.read_bytes()
assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\x00"+b).hexdigest()=="44e513d601288373f95d129aa77c1465020fec4c"
sys.argv = [str(replay),str(scripts),str(root)]
ns={"__name__":"__main__"}
with contextlib.redirect_stdout(io.StringIO()) as buf:
    exec(compile(b,str(replay),"exec"),ns)
d=json.loads(buf.getvalue())
assert d["n"]==[365,363] and abs(d["baseline"]-.5571059823868812)<1e-12
assert [(d["arms"][k]["repairs"],d["arms"][k]["harms"]) for k in ("two_votes","online_four_cells")]==[(35,34),(20,21)]
y,p,h=ns["yt"],ns["pt"],ns["half"]
sizes=[int((y==i).sum()) for i in (0,1)]
weights=[Fraction(1,2*k) for k in sizes]
baseline=sum((weights[i]*int(((y==i)&(p==y)).sum()) for i in (0,1)),Fraction(0))
target=Fraction(3,5)
def audit(f):
 r=[]
 for partition in (h,~h):
  r.append([dict(n=int((partition&(y==i)).sum()), repairs=int((partition&(y==i)&f&(p!=y)).sum()),
                 harms=int((partition&(y==i)&f&(p==y)).sum())) for i in (0,1)])
 reps=[sum(g[i]["repairs"] for g in r) for i in (0,1)]
 gains=[w for w,n in zip(weights,reps) for _ in range(n)]
 def threshold(seq):
  q=baseline
  for i,w in enumerate(seq,1):
   q+=w
   if q>=target:return i
 return dict(halves=r,ceiling=float(baseline+sum(gains)),min_best=threshold(sorted(gains,reverse=True)),
             min_worst=threshold(sorted(gains)))
print(json.dumps(dict(n_class=sizes,base=float(baseline),fixed=audit(ns["vv"]>=2),
                      online=audit(ns["gate"](True,True))),indent=2))
