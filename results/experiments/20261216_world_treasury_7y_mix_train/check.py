from decimal import Decimal as D
from pathlib import Path
import numpy as np
from hashlib import sha256
import json,sys
def read(name,sha,n):
 p=Path(sys.argv[1])/name
 raw=p.read_bytes()
 assert sha256(raw).hexdigest()==sha
 d=sorted((r for r in json.loads(raw)["data"] if (r["original_security_term"],r["security_type"],r["inflation_index_security"],r["reopening"])==("7-Year","Note","No","No")),key=lambda x:x["auction_date"])
 assert len(d)==n==len({r["auction_date"][:7] for r in d})
 z=[]
 for r in d:
  firm,direct,indirect,comp,cover=map(D,(r[k] for k in ("primary_dealer_accepted","direct_bidder_accepted","indirect_bidder_accepted","comp_accepted","bid_to_cover_ratio")))
  assert firm+direct+indirect==comp>0
  z.append([r["auction_date"],float(100*firm/comp),float(cover)])
 return z
train=read("7y2015_19.json","2bb1c48c14082ebda609b5f64191c22e85fdbfc1dd5ac323a40e9943504c8cef",60)
test=read("7y2020_21.json","779a2653d2688ee482430176ba3001a32bf18a86c1a3a45b7029c9644f6307d9",24)
def shape(x):
 a=np.array([i[1:] for i in x]);da=np.diff(a,axis=0);s=np.prod(np.sign(np.round(da,8)),axis=1)
 return dict(n=len(x),d_cover_mean=float(a[:,1].mean()),dealer_mean=float(a[:,0].mean()),inversion=int((s<0).sum()),coincident=int((s>0).sum()),flat=int((s==0).sum()))
d75=float(np.quantile([r[1] for r in train],.75))
c25=float(np.quantile([r[2] for r in train],.25))
box={}
for y in ("2015–2019","2020","2021"):
 a=train if y=="2015–2019" else [r for r in test if r[0].startswith(y)]
 d={r[0] for r in a if r[1]>d75}
 c={r[0] for r in a if r[2]<c25}
 box[y]={**shape(a),"dealer_only":len(d-c),"cover_only":len(c-d),"both":len(c&d),"neither":len(a)-len(c|d)}
 assert sum(box[y][k] for k in ("dealer_only","cover_only","both","neither"))==len(a)
print(json.dumps(dict(dealer75=d75,cover25=c25,box=box),indent=2))
