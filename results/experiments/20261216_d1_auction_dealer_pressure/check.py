from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
x,p,b,tape=sys.argv[1:]
def run(file,sha):
 frozen=Path(file).read_bytes()
 assert sha1(f"blob {len(frozen)}\0".encode()+frozen).hexdigest()==sha
 s=frozen.decode().replace(' out={}',' capture(t,y,thr,test,avail,pred)\n  return\n out={}',1)
 # Put only the capture/return inside the parent main(), suppress its summary.
 s=s.replace('  return\n out={}',' return\n out={}',1)
 s=s.replace('"hour_features":hour_features}', '"hour_features":hour_features,"capture":capture}')
 got=[]
 def capture(t,y,th,test,av,pred):
  got.append((t,y,th,test,av,pred))
 sys.argv=[file,p,b]
 exec(compile(s,file,"exec"),{"__name__":"__main__","capture":capture})
 assert len(got)==1
 return got[0]
xx=run(x,"06b2f03655e1294c359f96c3c0720851aa746cfa")
t,y,th,test,av,P=xx
from decimal import Decimal as D
from pathlib import Path

from hashlib import sha256
import json,sys
def read(name,sha,n):
 p=Path(tape)/name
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
D0=86400
assert np.all(t%D0==0)
U=train[-1:]+globals()["test"]
# The data reader's test name is local to this block; restore the frozen forecast partition.
test=xx[4-1]
assert test.dtype==np.bool_
ed=np.array([r[0] for r in U],dtype="datetime64[D]")
d=np.array([r[1] for r in U])
c=np.array([r[2] for r in U])
obs=(t//D0-1).astype("datetime64[D]")
j=np.searchsorted(ed+1,obs,side="right")-1
q=np.maximum(j,1)
lag=(obs-ed[q]).astype(int)
events=(j>=1)&(lag>=1)&(lag<=3)&test&av
base=P["twin"]>th
expert=P["pressure"]>th
eligible=events&base&~expert
up=d[q]>d[q-1]
down=c[q]<c[q-1]
S=dict(relative_both=eligible&up&down,relative_dealer=eligible&up,
 relative_ratio=eligible&down,calendar=eligible,absolute_both=eligible&(d[q]>30.153625305291335)&(c[q]<2.44),oracle=eligible&~y)
assert np.all(ed[q[events]]+1<=obs[events])
out={}
for Y in (2020,2021):
 sel=test&av&(t.astype("datetime64[s]").astype("datetime64[Y]")==np.datetime64(str(Y),"Y"))
 yy=y[sel];w=np.where(yy,50./yy.sum(),50./(~yy).sum())
 arms={}
 for k,s in S.items():
  g=((base^s)==y)[sel];ch=s[sel]
  arms[k]=dict(ba=float(w@g),repair=int((ch&g).sum()),harm=int((ch&~g).sum()),event_n=int(len(np.unique(q[s&sel]))))
 out[Y]=dict(n=int(sel.sum()),twin=float(w@(base[sel]==yy)),usable=int((sel&events).sum()),event_n=int(len(np.unique(q[sel&events]))),eligible=int((eligible&sel).sum()),arms=arms)
print(json.dumps(out,indent=2))
