"""D1-694: fixed TIC pilot at the next UTC day or a day later."""
from datetime import datetime, time, date, timedelta
import csv
from zoneinfo import ZoneInfo
from hashlib import sha1,sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
PROTOCOL="2777644e588506350870fa92c244581be81d60c5"
CORPUS="f42dc97a2ddf06af07f0ecede15e7292be4bc120"
SOURCE=Path("results/experiments/20261209_s3r_exotic_ticrelease/corpus.json")
LIMIT=1483228800
def pos(t,desired):
    i=np.searchsorted(t,desired);assert np.all(i<len(t)) and np.array_equal(t[i],desired)
    return i
def ts(s):return int(datetime.fromisoformat(s.replace("Z","+00:00")).timestamp())
def encode(rows):
    dates=[];seq=[]
    for r in rows:
        day=r["date"]
        local=datetime.combine(date.fromisoformat(day),time(16),ZoneInfo("America/New_York"))
        pub=int(local.timestamp())
        nominal=datetime.fromtimestamp(pub,ZoneInfo("UTC")).strftime("%H:%M")
        assert nominal==r["nominal_utc"] and "revised" not in r and day<"2022-01-01"
        first=(pub//tr.DAY+1)*tr.DAY
        next_local=datetime.combine(local.date()+timedelta(days=1),time(0),local.tzinfo)
        prudent=(int(next_local.timestamp())//tr.DAY+1)*tr.DAY
        assert prudent==first+tr.DAY
        dates.append(first);seq.append(r["first"])
    n,u,v=np.array(seq,dtype=float).T
    denom=abs(u)+abs(v)
    assert np.all(denom>0) and np.all(abs(n-u-v)<.11)
    net=np.clip(n/denom,-1,1);asym=np.clip((u-v)/denom,-1,1)
    comp=np.clip(1-abs(n)/denom,0,1)
    return np.array(dates),dict(cross=np.c_[net,asym,comp],net=net[:,None],
        anonymous=np.c_[net,comp],bounded=np.clip(n/100,-1,1)[:,None])
def check():
    rows=[dict(date="2021-10-18",nominal_utc="20:00",first=[1,3,-2]),
          dict(date="2021-11-16",nominal_utc="21:00",first=[1,-2,3])]
    t,f=encode(rows)
    np.testing.assert_array_equal(t,[ts("2021-10-19T00:00:00Z"),ts("2021-11-17T00:00:00Z")])
    np.testing.assert_equal(f["anonymous"][0],f["anonymous"][1])
    np.testing.assert_equal(f["cross"][:,1],[1.,-1.])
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
    check()
    x=SOURCE.read_bytes()
    assert sha1(f"blob {len(x)}\0".encode()+x).hexdigest()==CORPUS
    r=json.loads(x)["rows"];dates,feats=encode(r);assert len(dates)==52 and len(np.unique(dates))==52 and (dates<LIMIT).sum()==22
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
        assert len(y)==22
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
        a=pos(t,dates[eligible]+delay+tr.DAY);assert len(a)==30
        observations[str(delay)]={}
        for k,f in feats.items():
            mu,b=models[delay][k]
            z=np.clip(q[a]+np.clip(.25*((f[eligible]-mu)@b),-.05,.05),0,1)
            observations[str(delay)][k]=small(t[a],y[a],p[a],q[a],z)
            pred[k if delay==0 else k+"_lag1d"]=q.copy()
            pred[k if delay==0 else k+"_lag1d"][a]=z
    z=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),corpus_blob=CORPUS,h1_sha256=tr.SOURCE,reference_sha256=ref,
      seal=sha256((out/"selection.json").read_bytes()).hexdigest(),observation=observations,train_daily_file_agreement_audit=audit,pooled=summary(t,y,p,pred))
    (out/"metrics.json").write_text(json.dumps(z,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
