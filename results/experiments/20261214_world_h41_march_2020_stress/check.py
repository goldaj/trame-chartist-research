import csv,sys,json,hashlib
from pathlib import Path
from collections import defaultdict,Counter
p=Path(sys.argv[1]);out=defaultdict(dict)
for r in csv.DictReader(p.open()):
 out[r['archive']][r['field']]=tuple(int(r[k]) for k in ('weekly_average_usd_mn','weekly_change_usd_mn','wednesday_usd_mn'))
assert len(out)==4
counts=Counter()
for old,new in zip(sorted(out),sorted(out)[1:]):
 for k,(a,g,b) in out[new].items():
  z=out[old][k]
  assert a-z[0]==g
  counts[k]+=g*(b-z[2])<0
start,end=out[min(out)],out[max(out)]
print(json.dumps(dict(sign=counts,delta={k:[100*(end[k][j]/start[k][j]-1) for j in (0,2)] for k in start},sha256=hashlib.sha256(p.read_bytes()).hexdigest())))
