"""Verify Binance aggTrade flow fields against minute bars; no prediction."""
import csv, io, json, zipfile, hashlib, sys, collections
from pathlib import Path
from datetime import datetime, timezone
from decimal import Decimal
root=Path(sys.argv[1])
dirs=[Path(x) for x in sys.argv[2:]]
days=("2019-08-12","2019-09-09","2019-11-11","2019-12-09")
tol=Decimal("1e-8")
def source(s):
 b=s.read_bytes();actual=hashlib.sha256(b).hexdigest()
 assert actual==s.with_suffix(s.suffix+".CHECKSUM").read_text().split()[0]
 return actual
def csv_rows(p):
 with zipfile.ZipFile(p) as z:
  assert z.namelist()==[p.stem+".csv"]
  with z.open(z.namelist()[0]) as f:
   yield from csv.reader(io.TextIOWrapper(f,encoding="utf-8",newline=""))
out={}
for d,r in zip(days,dirs):
 lo=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())*1000
 hi=lo+86400000; expected=set(range(lo,hi,60000))
 trades=root/f"BTCUSDT-aggTrades-{d}.zip"; c=r/f"BTCUSDT-1m-{d[:7]}.zip"
 t_hash=source(trades);c_hash=source(c)
 sumall=collections.defaultdict(Decimal);sumbuy=collections.defaultdict(Decimal)
 lastid=-1; lasttime=-1; rows=0; gaps=0
 for line in csv_rows(trades):
  i=int(line[0]);f,l,t=map(int,line[3:6]); side=line[6].strip().lower(); v=Decimal(line[2])
  assert f<=l and lo<=t<hi and lasttime<=t and lastid<i and side in ("true","false") and v.is_finite() and v>0
  if lastid>=0: gaps+=i-lastid-1
  lastid=i;lasttime=t;rows+=1;m=t//60000*60000;sumall[m]+=v
  if side=="false":sumbuy[m]+=v
 bars={}
 for line in csv_rows(c):
  x=int(line[0])
  if lo<=x<hi:
   assert x in expected and x not in bars and int(line[6])-x==59999
   a,b=Decimal(line[5]),Decimal(line[9]);assert a.is_finite() and b.is_finite() and 0<=b<=a
   bars[x]=(a,b)
 pair=bars.keys()&sumall.keys()
 A=[abs(bars[x][0]-sumall[x]) for x in pair]
 B=[abs(bars[x][1]-sumbuy[x]) for x in pair]
 out[d]={"rows":rows,"aggregate_id_gaps":gaps,"matched_minutes":len(pair),
  "trade_minutes_missing":len(expected-sumall.keys()),"bar_minutes_missing":len(expected-bars.keys()),
  "unpaired_bar_zero":sum(bars[i]==(0,0) for i in bars.keys()-sumall.keys()),
  "unpaired_bar_nonzero":sum(bars[i]!=(0,0) for i in bars.keys()-sumall.keys()),
  "exact_total":sum(v==0 for v in A),"exact_taker_buy":sum(v==0 for v in B),
  "within_tol_total":sum(v<=tol for v in A),"within_tol_taker_buy":sum(v<=tol for v in B),
  "trades_sha256":t_hash,"candles_sha256":c_hash}
assert len(out)==4
print(json.dumps(out,indent=2))
