"""Retrospective cross-venue label audit; no fitted or deployable forecast."""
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
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<date("2022-01-01")
 idx=np.array([i for i,v in enumerate(t) if date("2019-11-01")<=v<date("2020-01-01") and int(v) in A and int(v)-3600 in A])
 t=t[idx];y=z["y"][idx];cut=z["cut"][idx]>z["prior"][idx]
 now=np.array([A[int(v)] for v in t]); prev=np.array([A[int(v)-3600] for v in t])
 alt=now>prev; mag=np.abs(np.log(now/prev))*1e4
 def measure(p):
  return {"accuracy":float(np.mean(p==y)),"balanced":float(.5*(np.mean(p[y])+np.mean(~p[~y]))),
   "confusion_true_down_up_pred_down_up":[[int(((y==i)&(p==j)).sum()) for j in (0,1)] for i in (0,1)]}
 out=[]
 for a,b in [(0,5),(5,10),(10,25),(25,np.inf)]:
  j=(mag>=a)&(mag<b)
  out.append({"lower_bps":a,"upper_bps":None if b==np.inf else b,"count":int(j.sum()),
      "disagreements":int((j&(alt!=y)).sum()),"fraction":float(np.mean((alt!=y)[j]))})
 assert sum(v["count"] for v in out)==len(y)
 print(json.dumps({"count":len(y),"ties":int((now==prev).sum()),"bank_sha256":bh,"archive_sha256":expected,
       "agreement":measure(alt),"paired_CUT":measure(cut),"strata":out},indent=2))
