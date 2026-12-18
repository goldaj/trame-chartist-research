"""Retrospective three-venue same-quote conformance, not a forecast."""
from pathlib import Path
import csv, io, json, zipfile, hashlib, sys, collections
import numpy as np

def date(d): return int(np.datetime64(d,"s").astype(int))
expected={
 "2019-11":"6a896c7a603a2c8deb12233e53c3f8fbc2676b8c0b7b85fcf53a3b57fad021d7",
 "2019-12":"bb30eef0f17336dccac395b3ff60df077160548485a3230c6fe62387f48fc79a"
}
bins=collections.defaultdict(list)
for month, h in expected.items():
 p=Path(sys.argv[1])/f"BTCUSDT-1m-{month}.zip"; assert hashlib.sha256(p.read_bytes()).hexdigest()==h
 with zipfile.ZipFile(p) as z, z.open(p.stem+".csv") as f:
  for row in csv.reader(io.TextIOWrapper(f,encoding="utf-8",newline="")):
   ms=int(row[0]); end=int(row[6]); assert end-ms==59999
   assert int(np.datetime64(month,"ms").astype(int))<=ms<int((np.datetime64(month,"M")+1).astype("datetime64[ms]").astype(int))
   s=ms//1000; assert ms%60000==0
   # (open,high,low,close,base-asset volume), plus opening timestamp
   bins[s//3600*3600].append((s,*map(float,row[1:6])))
A={}
for k,b in bins.items():
 if [v[0] for v in b]!=list(range(k,k+3600,60)): continue
 A[k+3600]=b[-1][4] # tuple timestamp, open, high, low, close, volume
assert len(A)==1458 and all(v>0 for v in A.values())
Q={};C={};counts={}
from decimal import Decimal
for k,a,b in (("Nov","2019-11-11","2019-11-18"),("Dec","2019-12-09","2019-12-16")):
 p=Path(sys.argv[2])/(k+".json"); raw=p.read_bytes()
 Q[k]=hashlib.sha256(raw).hexdigest(); xs=json.loads(raw,parse_float=Decimal)
 lo,hi=date(a),date(b); keep=[]
 for x,l,h,o,c,v in xs:
  if not (lo<=x<hi):continue
  assert x%3600==0 and 0<l<=min(o,c)<=max(o,c)<=h and v>=0 and x+3600 not in C
  C[x+3600]=c
  keep.append(x)
 counts[k]={"returned":len(xs),"in_window":len(keep),"missing":int((hi-lo)//3600)-len(keep)}
p=Path(sys.argv[3]);digest=hashlib.sha256(p.read_bytes()).hexdigest()
assert digest=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<date("2022-01-01")
 idx=np.array([i for i,j in enumerate(t) if int(j) in A and int(j)-3600 in A and int(j) in C and int(j)-3600 in C])
 t=t[idx]; y=z["y"][idx];assert len(t)>250 and int(t.min())>=date("2019-11-11") and int(t.max())<=date("2019-12-16")
 alt=np.array([A[int(j)]>A[int(j)-3600] for j in t]);same=np.array([C[int(j)]>C[int(j)-3600] for j in t])
def count(m):
 bi=(y!=alt)&m; coi=(y!=same)&m
 return {"n":int(m.sum()),"binance_disagreement":int(bi.sum()),"coinbase_disagreement":int(coi.sum()),
  "coinbase_binance_disagreement":int(((alt!=same)&m).sum()),"both_differ_from_bitstamp":int((bi&coi).sum()),
  "only_binance":int((bi&~coi).sum()),"only_coinbase":int((coi&~bi).sum())}
out={"aggregate":count(np.ones(len(t),bool)),"november":count(t<date("2019-12-01")),"december":count(t>=date("2019-12-01")),
     "coinbase_source_counts":counts,"coinbase_sha256":Q,"binance_sha256":expected,"frozen_bank_sha256":digest}
assert out["aggregate"]["only_binance"]+out["aggregate"]["only_coinbase"]==out["aggregate"]["coinbase_binance_disagreement"]
print(json.dumps(out,indent=2))
