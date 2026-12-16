from urllib.request import urlopen
import csv, json
from hashlib import sha256
from pathlib import Path
from datetime import datetime
from collections import Counter

URL="https://cdn.cboe.com/data/us/futures/market_statistics/historical_data/cfevoloi.csv"
cols={
"VX":("VOLATILITY INDEX VOLUME","VOLATILITY INDEX OI"),
"VXM":("CBOE Mini-VIX VOLUME","CBOE Mini-VIX OI"),
"TYVIX_futures":("CBOE/CBOT 10YR US TREASURY NOTE VOLATILITY INDEX VOLUME","CBOE/CBOT 10YR US TREASURY NOTE VOLATILITY INDEX OI"),
"GVZ_futures":("CBOE GOLD ETF VOLATILITY INDEX VOLUME","CBOE GOLD ETF VOLATILITY INDEX OI"),
"VXN_futures":("Nasdaq-100 Volatility Index VOLUME","Nasdaq-100 Volatility Index OI"),
"credit_HY":("Corporate Bond High Yield Volume","Corporate Bond High Yield OI"),
"credit_IG":("Corporate Bond Liquid Investment Grade Volume","Corporate Bond Liquid Investment Grade OI"),
"old_BIT_COIN":("BIT COIN VOLUME","BIT COIN OI")}
with urlopen(URL,timeout=10) as f:
 assert f.status==200 and f.geturl()==URL
 f.readline(10000)
 head=[k.strip() for k in next(csv.reader([f.readline(10000).decode()]))]
 assert head[0]=="Date"
 ix={k:tuple(head.index(n) for n in pair) for k,pair in cols.items()}
 data={}; last=None
 for r in csv.reader((line.decode() for line in f)):
  if not r or not r[0].strip():continue
  t=datetime.strptime(r[0],"%m/%d/%Y").date()
  assert last is None or t>last
  last=t
  if t.year<2017:continue
  if t.year>=2022:break
  data[t]={k:tuple(int(r[i]) if i<len(r) and r[i].strip() else None for i in vi) for k,vi in ix.items()}
  assert all(q is None or q>=0 for row in data[t].values() for q in row)
vx="\n".join(f"{t.isoformat()},{r['VX'][0]},{r['VX'][1]}" for t,r in data.items())+"\n"
assert len(data)==1260 and sha256(vx.encode()).hexdigest()=="54484e830a7f7cd318ca7efb2bc5347953914a6727dda2f8ad3a23343c412e7e"
out={}
for k in cols:
 z=[(t,r[k]) for t,r in data.items()]
 zz=[t for t,(a,b) in z if a is not None and b is not None and a>0 and b>0]
 v=[t for t,(a,b) in z if a is not None and a>0]
 o=[t for t,(a,b) in z if b is not None and b>0]
 def stats(xs):
  return dict(n=len(xs),first=xs[0].isoformat() if xs else None,last=xs[-1].isoformat() if xs else None,years=Counter(t.year for t in xs))
 out[k]=dict(volume=stats(v),oi=stats(o),both=stats(zz),vol_zero=sum(a==0 for t,(a,b) in z),oi_zero=sum(b==0 for t,(a,b) in z),
   vol_missing=sum(a is None for t,(a,b) in z),oi_missing=sum(b is None for t,(a,b) in z))
root=Path("world_cfe_vx_volume")
root.mkdir(exist_ok=True)
table="date,"+",".join(k+s for k in cols for s in ("_volume","_oi"))+"\n"
table+="\n".join(t.isoformat()+","+",".join("" if a is None else str(a) for k in cols for a in r[k]) for t,r in data.items())+"\n"
(root/"cfe_cross_2017_2021.csv").write_text(table)
print(json.dumps(dict(pre2022_sha256=sha256(table.encode()).hexdigest(),series=out),indent=2))
