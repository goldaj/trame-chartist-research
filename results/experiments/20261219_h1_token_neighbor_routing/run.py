"""Fixed Hamming-neighbor reference-error router for ordered tokens."""
from pathlib import Path
import csv, io, json, zipfile, hashlib, sys, collections
import numpy as np

def date(d): return int(np.datetime64(d,"s").astype(int))
expected={
 "2019-08":"367c5ece72129de80347c34bbd24e6f5f868711ce66b0a830c6945c4259e7d33",
 "2019-09":"6bed8bcf250caedf243cd890cdffd93b6266e7f3007a8bb7e6d13b95a15645f1"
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
A={}; raw={}
for k,b in bins.items():
 if [v[0] for v in b]!=list(range(k,k+3600,60)): continue
 a=np.asarray(b)[:,1:]; assert np.isfinite(a).all() and (a[:,:4]>0).all() and (a[:,4]>=0).all()
 rv=np.log(a[:,3]/a[:,0]);raw[k]=rv
 A[k]=[rv.sum(),np.abs(rv).sum(),np.log1p(a[:,4].sum())]
assert len(A)>1300
p=Path(sys.argv[2]); bh=hashlib.sha256(p.read_bytes()).hexdigest()
assert bh=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(p,allow_pickle=False) as z:
 t=z["t"]; assert t.max()<date("2022-01-01")
 idx=np.array([i for i,v in enumerate(t) if date("2019-08-01")<=v<date("2019-10-01") and int(v)-10800 in A])
 t=t[idx];y=z["y"][idx];cut=z["cut"][idx];prior=z["prior"][idx]
o=t-3600
assert np.all(np.diff(o)>0) and (o%3600==0).all()
assert np.all(o>=date("2019-08-01"))
assert np.all((o-7200)+3600<=o-3600)
x=np.array([A[int(v)-7200] for v in o])
R=np.array([raw[int(v)-7200] for v in o])
train=(o<date("2019-09-01"))&(t<date("2019-09-01"))
test=o>=date("2019-09-01")
assert int(train.sum())==733 and int(test.sum())==719
b=R.reshape(-1,12,5).sum(2)
words=np.where(b>.0015,1,np.where(b<-.0015,-1,0))
ref=cut>prior; mistakes=ref!=y
known=[np.flatnonzero(train&(ref==k)) for k in (0,1)]
assert all(len(a)>=31 for a in known)
test_ids=np.flatnonzero(test)
def route(known_words,query_words):
 out=ref[test].copy(); ties=[]; dists=[]
 for q,i in enumerate(test_ids):
  j=known[int(ref[i])]
  dist=(known_words[j]!=query_words[i]).sum(1)
  inds=np.argsort(dist,kind="stable")
  top=j[inds[:31]]; last=dist[inds[30]]
  assert t[top].max()<o[i]
  ties.append(int((dist==last).sum()));dists.append(int(last))
  if int(mistakes[top].sum())>=19: out[q]=~out[q]
 return out,{"median_number_tied_at_K":float(np.median(ties)),"median_K_distance":float(np.median(dists))}
ordered,od=route(words,words)
B=np.sort(words,axis=1);bag,bd=route(B,B)
rot,rd=route(words,np.roll(words,1,axis=1))
uncond=ref[test].copy()
for k,index in enumerate(known):
 if mistakes[index].sum()*31>=19*len(index): uncond[ref[test]==k]^=True
q=y[test]; base=ref[test];day=(o[test]//86400)-(o[test][0]//86400);n=int(day.max())+1
sel=np.random.default_rng(31423).integers(0,n,(2000,n))
def score(p):
 d=p.astype(int)-base.astype(int)
 a=np.array([np.bincount(day,weights=w,minlength=n) for w in [q,~q,d*q,-d*~q]])
 up,dn,ud,dd=a[:,sel].sum(axis=2)
 assert (up>0).all() and (dn>0).all()
 return {"ba":50*(float(np.mean(p[q]))+float(np.mean(~p[~q]))),"overrides":int((p!=base).sum()),
  "repairs":int(((p==q)&(base!=q)).sum()),"harms":int(((p!=q)&(base==q)).sum()),
  "lower95_vs_CUT_pp":float(np.quantile(50*(ud/up+dd/dn),.05))}
res={k:score(a) for k,a in {"CUT":base,"stratum":uncond,"ordered":ordered,"bag":bag,"rotated":rot}.items()}
print(json.dumps({"train":int(train.sum()),"test":int(test.sum()),"results":res,
 "ties_diagnostics":{"ordered":od,"bag":bd,"rotated":rd},"hashes":expected|{"bank":bh}},indent=2))
