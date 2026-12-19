from collections import Counter
from decimal import Decimal
from pathlib import Path
from datetime import datetime,timezone
import csv,hashlib,io,json,sys,zipfile

def token(bs, lo, hi):
    for o,h,l in bs:
        if o>=hi:return "U"
        if o<=lo:return "D"
        up=h>=hi; down=l<=lo
        if up and down:return "?"
        if up:return "U"
        if down:return "D"
    return "N"
fixtures=[([(5,6,4)],"N"), ([(5,10,5)],"U"), ([(5,6,0)],"D"), ([(5,10,0)],"?"), ([(10,11,0)],"U"), ([(0,11,0)],"D")]
for x,v in fixtures:assert token(x,0,10)==v
def groups(q,k):
    return [(x[0][0],max(a[1] for a in x),min(a[2] for a in x))
            for x in (q[i:i+k] for i in range(0,len(q),k))]
from bisect import bisect_right
import numpy as np
from sklearn.preprocessing import StandardScaler
from scipy.special import expit,logit
from scipy.optimize import minimize
out={}; B={}; C={};H=3600
def dt(s):return int(np.datetime64(s,"s").astype(int))
for m,end in [("2019-11","2019-12"),("2019-12","2020-01")]:
    p=Path(sys.argv[1])/f"BTCUSDT-1m-{m}.zip"
    out[m]=[hashlib.sha256(p.read_bytes()).hexdigest()]
    assert out[m][0]==p.with_suffix(".zip.CHECKSUM").read_text().split()[0]
    start,stop=1000*dt(m),1000*dt(end)
    with zipfile.ZipFile(p) as z, z.open(p.with_suffix(".csv").name) as stream:
        X={};last=-1
        for row in csv.reader(io.TextIOWrapper(stream)):
            t=int(row[0]);assert start<=t<stop and t%60000==0 and t>last and int(row[6])-t==59999
            o,h,l,c,v=map(Decimal,row[1:6])
            assert all(j.is_finite() for j in (o,h,l,c,v)) and 0<l<=min(o,c)<=max(o,c)<=h and v>=0
            X[t]=(o,h,l,c,v);last=t
    for t in range(start,stop,3600000):
        times=range(t,t+3600000,60000)
        if not all(j in X for j in times):continue
        bars=[X[j] for j in times]; src=t//1000+H; o=bars[0][0]; f=Decimal(".002")
        L=[b[:3] for b in bars]
        coarse=token(groups(L,60),o*(1-f),o*(1+f))
        fine=token(groups(L,5),o*(1-f),o*(1+f))
        assert coarse=="?" or fine==coarse
        active=coarse=="?" and fine in ("U","D")
        s=(1 if fine=="U" else -1) if active else 0
        xs=[np.log(float(bars[-1][3]/o)),np.log(float(max(b[1] for b in bars)/min(b[2] for b in bars))),np.log1p(float(sum(b[4] for b in bars)))]
        B[src]=([*xs,*(float(coarse==c) for c in ("U","D","?")),float(active)],s)
    q=Path(sys.argv[2])/(m+".json"); raw=q.read_bytes();out[m].append(hashlib.sha256(raw).hexdigest())
    x=json.loads(raw)["data"]; assert x["pair"]=="BTC/USD"
    assert [int(r["timestamp"]) for r in x["ohlc"]]==list(range(dt(m),dt(end),H))
    for e in x["ohlc"]:
        t=int(e["timestamp"])+H;v=Decimal(e["close"]);assert v.is_finite() and v>0 and t not in C;C[t]=v
labels=Path(sys.argv[3]);digest=hashlib.sha256(labels.read_bytes()).hexdigest()
assert digest=="a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"
with np.load(labels,allow_pickle=False) as z:
    t=z["t"];assert t.max()<dt("2022-01-01")
    bank={int(t):(bool(y),float(p),float(b)) for t,y,p,b in zip(t,z["y"],z["prior"],z["cut"]) if dt("2019-11")<t<dt("2020-01")}
S=sorted(k for k,(_,s) in B.items() if s);assert len(S)>0
times=[];Y=[];raw=[];v=[];v24=[];offset=[];baseline=[]
for t,(y,p,b) in sorted(bank.items()):
    origin=t-H; src=t-2*H; m=dt("2019-12")
    if origin<m<=t or src not in B or t not in C or t-H not in C:continue
    ix=bisect_right(S,src-24*H)-1
    if ix<0:continue
    assert S[ix]<=src-24*H and src<=origin-H and y==(C[t]>C[t-H])
    x,s=B[src];times.append(t);Y.append(y);raw.append(x);v.append(s);v24.append(B[S[ix]][1] if s else 0)
    offset.append(float(logit(np.clip(b,1e-6,1-1e-6))-logit(np.clip(p,1e-6,1-1e-6))))
    baseline.append(b>p)
times=np.array(times);y=np.array(Y); X=np.array(raw); O=np.array(offset);tr=times<dt("2019-12");dv=~tr
assert np.array_equal(np.array(v)!=0,np.array(v24)!=0) and np.array_equal(X[:,-1]>0,np.array(v)!=0)
def fit(A):
    sc=StandardScaler().fit(A[tr]); A=sc.transform(A);Z=np.c_[np.ones(len(A)),A]; W=Z[tr]; q=y[tr]
    def loss(w):
        logits=W@w+O[tr]
        return (np.mean(np.logaddexp(0,logits)-q*logits)+.0015*(w[1:]@w[1:]),W.T@(expit(logits)-q)/len(q)+.003*np.r_[0,w[1:]])
    m=minimize(loss,np.zeros(Z.shape[1]),method="L-BFGS-B",jac=True,options={"ftol":1e-12});assert m.success
    return Z[dv]@m.x+O[dv]>0
P={"CUT":np.array(baseline)[dv],"envelope":fit(X),"order":fit(np.c_[X,v]),"stale":fit(np.c_[X,v24])}
q=y[dv]; n=len(q)
assert np.all(np.diff(times[dv])==H)  # all December paired origins in this bounded chart
def ba(c,y):
    return .5*((c*y).sum(axis=-1)/y.sum(axis=-1)+(c*~y).sum(axis=-1)/(~y).sum(axis=-1))
rng=np.random.default_rng(12193)
I=((rng.integers(n,size=(2000,(n+23)//24,1))+np.arange(24))%n).reshape(2000,-1)[:,:n]
def cmp(k):
    x=P["order"]==q; o=P[k]==q
    return {"repairs":int((x&~o).sum()),"harms":int((o&~x).sum()),"lower95_pp":float(100*np.quantile(ba(x[I],q[I])-ba(o[I],q[I]),.05))}
print(json.dumps({"sha256_binance_bitstamp":out,"bank":digest,"n_fit":int(tr.sum()),"n_dev":n,"n_resolved_fit":int(np.count_nonzero(np.array(v)[tr])),"n_resolved_dev":int(np.count_nonzero(np.array(v)[dv])),
 "ba_pct":{k:float(100*ba(p==q,q)) for k,p in P.items()},"against":{k:cmp(k) for k in ("CUT","envelope","stale")}},indent=2))
