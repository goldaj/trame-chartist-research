"""D1-685: Census inventory contrast, fixed one-slope pilot."""
from datetime import datetime
from hashlib import sha1,sha256
import csv,json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="bce927265505788551a4e3797750ae3064355bdd"
CORPUS="56ef9f1192a90ed4a7550ff3d009e602a694457c"
SOURCE=Path("results/experiments/20261209_s3r_exotic_inventoryseam/corpus.json")
LIMIT=1483228800
def pos(t,desired):
    i=np.searchsorted(t,desired);assert np.all(i<len(t)) and np.array_equal(t[i],desired)
    return i
def ts(s):return int(datetime.fromisoformat(s.replace("Z","+00:00")).timestamp())
def encode(r):
    dates=[];spread=[];total=[]
    for v in r:
        pub=ts(v["utc"]);o=ts(v["first_d1_utc"]+"T00:00:00Z")
        assert pub<o<=pub+tr.DAY and o%tr.DAY==0
        dates.append(o);spread.append(v["auto_minus_ex_auto_pp"]);total.append(v["current_pct"][1])
    val=np.clip(np.array(spread)/2,-1,1)
    return np.array(dates),dict(cross=val[:,None],signed=np.sign(val)[:,None],
       total=np.clip(np.array(total)/2,-1,1)[:,None],lag=np.r_[0.,val[:-1]][:,None])
def fit(x,y):
    m=x.mean(0);a=x-m;n=len(a)
    coef=np.linalg.solve(a.T@a/n+np.eye(x.shape[1]),a.T@(y-y.mean())/n)
    return m,coef
def stat(y,q,p):
    return float(np.mean([(q[y==j]>p[y==j]).mean() if j else (q[y==j]<=p[y==j]).mean() for j in (0,1)]))
def small(t,y,p,q,a):
    periods=(t.astype("datetime64[s]").astype("datetime64[M]").astype(int))//3
    grains=[np.flatnonzero(periods==j) for j in np.unique(periods)]
    rng=np.random.default_rng(685);boot=[]
    for _ in range(2000):
        s=np.concatenate([grains[i] for i in rng.integers(len(grains),size=len(grains))])
        z=y[s]
        if z.all() or not z.any():continue
        boot.append(stat(z,a[s],p[s])-stat(z,q[s],p[s]))
    return dict(n=len(t),up=int(y.sum()),blocks=len(grains),base_ba=stat(y,q,p),score=stat(y,a,p),
      brier=float(np.square(a-y).mean()),base_brier=float(np.square(q-y).mean()),ci95=np.quantile(boot,[.025,.975]).tolist(),
      repaired=int(np.sum(((a>p)==y)&((q>p)!=y))),harmed=int(np.sum(((a>p)!=y)&((q>p)==y))))
def run(out):
    x=SOURCE.read_bytes()
    assert sha1(f"blob {len(x)}\0".encode()+x).hexdigest()==CORPUS
    r=json.loads(x)["rows"];dates,feats=encode(r);assert len(dates)==63 and (dates<LIMIT).sum()==6
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);ht0=ht[ht<LIMIT];close=hx[:len(ht0),3]
    csv_path=folder/"daily_prefix.csv"; daily={}
    if csv_path.is_file():
        for row in csv.DictReader(csv_path.open()):
            end=ts(row["datetime_utc"])+tr.DAY
            if end<LIMIT:daily[end]=float(row["close"])
    audit={}
    train=dates<LIMIT;ev=~train;models={}
    for delay in (0,tr.DAY):
        eligible=train&(dates+delay+tr.DAY<LIMIT)
        o=dates[eligible]+delay
        y=close[pos(ht0,o+tr.DAY)]>close[pos(ht0,o)]
        assert len(y)==(6 if delay==0 else 5)
        proof=[(u,z) for u,z in zip(o,y) if int(u) in daily and int(u+tr.DAY) in daily]
        audit[str(delay)]=[len(proof),sum(bool(z)!=(daily[int(u+tr.DAY)]>daily[int(u)]) for u,z in proof)]
        models[delay]={k:fit(x[eligible],y) for k,x in feats.items()}
    out.mkdir(parents=True,exist_ok=True)
    (out/"selection.json").write_text(json.dumps({d:{k:[a.tolist() for a in v] for k,v in m.items()} for d,m in models.items()},sort_keys=True,indent=2)+"\n")
    dt,ref=tr.daily_record(Path("."),38);t,y,p,q=(dt[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.min()>=LIMIT and t.max()<tr.END
    pred=dict(base=q.copy());observations={}
    for delay in (0,tr.DAY):
        eligible=ev&(dates+delay+tr.DAY<tr.END)
        a=pos(t,dates[eligible]+delay+tr.DAY);assert len(a)==(57 if delay==0 else 56)
        observations[str(delay)]={}
        for k,f in feats.items():
            mu,b=models[delay][k]
            z=np.clip(q[a]+np.clip(.25*((f[eligible]-mu)@b),-.05,.05),0,1)
            observations[str(delay)][k]=small(t[a],y[a],p[a],q[a],z)
            pred[k if delay==0 else k+"_lag1d"]=q.copy()
            pred[k if delay==0 else k+"_lag1d"][a]=z
    z=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),corpus_blob=CORPUS,coverage_addendum="5a69ba3943d843eb82af7ced05d9aba84c90b9ab",addendum="3a0959b1a56c7553bffdd2b3171e5974e25f5327",h1_sha256=tr.SOURCE,reference_sha256=ref,
      seal=sha256((out/"selection.json").read_bytes()).hexdigest(),observation=observations,train_daily_file_agreement_audit=audit,pooled=summary(t,y,p,pred))
    (out/"metrics.json").write_text(json.dumps(z,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
