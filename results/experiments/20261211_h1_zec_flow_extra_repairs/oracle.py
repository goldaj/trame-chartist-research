from pathlib import Path
import sys,json
import numpy as np
def capture(path):
 source=Path(path).read_text()
 needle=" return out\nif __name__"
 assert source.count(needle)==1
 source=source.replace(needle," return out,allarms,t,y,base,i,g\nif __name__")
 ns={"__name__":"capture"}
 exec(compile(source,str(path),"exec"),ns)
 return ns["main"]()
baseout,a,t,y,c,ix,g=capture(sys.argv[3])
out,b,t2,y2,c2,_,_=capture(sys.argv[4])
assert all(np.array_equal(x,z) for x,z in [(t,t2),(y,y2),(c,c2)])
assert baseout["full"]["scores"]["zec_now"]["fixes"]==650 and out["full"]["scores"]["flow"]["fixes"]==1140
old=(~(c==y))&np.logical_or.reduce([a[k]==y for k in ("zec_now","zec_lag3","btc6")])
assert old.sum()==1567
gate=np.zeros(len(t),bool); gate[ix]=g
def ba(p):return float(.5*(p[y].mean()+(~p[~y]).mean()))
base=ba(c)
z={"old_oracle_ba":ba(c^old),"n":len(t),"rows":{}}
for k in ("flow","body","lag_flow"):
 r=(b[k]==y)&(c!=y)
 new=r&~old
 other=np.logical_or.reduce([a[key]!=c for key in ("zec_now","zec_lag3","btc6")])
 z["rows"][k]={"fixes":int(r.sum()),"overlap":int((r&old).sum()),"new":int(new.sum()),
  "new_inside_old_disagreement":int((new&other).sum()),"new_outside_old_coverage":int((new&~gate).sum()),
  "oracle_ba":ba(c^(old|r)), "extra_class_up":int((new&y).sum()),"extra_class_down":int((new&~y).sum())}
print(json.dumps(z,indent=2))
