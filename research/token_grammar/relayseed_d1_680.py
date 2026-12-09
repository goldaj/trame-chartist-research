"""Pre-2017 daily pair archive for a coarse-erasure relay."""
import csv,gzip
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.oofseed_d1 import estimate
from research.token_grammar.coarsenerasure_d1_666 import fields
from research.token_grammar.rotationshelter_d1 import gather
PROTOCOL="a9bfebc97f63636d80d7d180bc0833a6799fbc59"
LIMIT=int(np.datetime64("2017-01-01","s").astype("int64"))
def pack(t,x):
    end=np.flatnonzero((t%tr.DAY==0)&(t<LIMIT));end=end[end>=tr.DAY//tr.H1]
    obs=t[end]-tr.DAY-2*tr.H1;close=x[:,3]
    b,ok=gather(t,close,obs,17);prev=end-24
    ok&=t[end]-t[prev]==tr.DAY;k=end[ok];b=b[ok]
    ranks=np.column_stack([np.sign(b[:,-1,None]-b[:,np.arange(-n-1,-1)]).mean(1)/2 for n in (1,4,8,15)])
    f=fields(b)
    return t[k],close[k]>close[k-24],ranks,f["cross"],np.c_[ranks[:,-1],f["cross"][:,:3].mean(1),f["cross"][:,3]]
def check():
    t=np.arange(1,151)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));cut=120
    a=pack(t,x);x[cut-1:,:4]*=10;b=pack(t,x)
    ok=a[0]<=t[cut-1]
    assert ok.any()
    for f,g in zip(a[2:],b[2:]):np.testing.assert_equal(f[ok],g[ok])
def run(out):
    check();p=tr.files(Path("input"),"H1")[0];source_sha=sha256(p.read_bytes()).hexdigest();assert source_sha==tr.SOURCE
    ts=[];z=[]
    with gzip.open(p,"rt",encoding="utf-8",newline="") as f:
        r=csv.reader(f)
        assert next(r)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in r:
            h=int(datetime.fromisoformat(row[0]).timestamp())
            if h+tr.H1>=LIMIT:break
            assert row[0].endswith("+00:00") and h%tr.H1==0 and (not ts or h>ts[-1])
            ts.append(h);z.append([float(v) for v in row[1:6]])
    tt,y,ranks,erasure,factors=pack(np.asarray(ts)+tr.H1,np.asarray(z))
    p=np.full(len(tt),np.nan);sel=np.zeros(len(tt),bool);months=tr.month(tt);gaps=[];led=[]
    pred={k:np.full(len(tt),np.nan) for k in ("erasure","ranks")}
    for month in np.unique(months):
        start=int(month.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(tt<start-20*tr.DAY)[-730:];ev=months==month
        if len(hist)<365:continue
        train=np.zeros(len(tt),bool);train[hist]=True
        assert tt[train].max()<start-20*tr.DAY<=tt[ev].min()
        gaps.append(int(tt[ev].min()-tt[train].max())//tr.DAY)
        led.append((str(month),int(train.sum()),int(ev.sum())))
        pred["erasure"][ev]=estimate(erasure,y,train,ev)
        pred["ranks"][ev]=estimate(ranks,y,train,ev)
        p[ev]=y[train].mean();sel|=ev
    assert sel.any() and tt[sel].max()<LIMIT and np.isfinite(factors[sel]).all()
    t,y,p=tt[sel],y[sel],p[sel]
    pred={k:q[sel] for k,q in pred.items()}
    pred["equal"]=(pred["erasure"]+pred["ranks"])/2
    dr=pred["ranks"]>p;di=pred["erasure"]>p;dis=dr!=di
    def date(a):return str(np.datetime64(int(a),"s"))
    stats={k:dict(ba=float(tr.ba(tr.confusion(y,v,p).sum(0))),brier=float(np.square(v-y).mean())) for k,v in pred.items()}
    yrs=t.astype("datetime64[s]").astype("datetime64[Y]")
    by_year={str(j):[int((yrs==j).sum()),int(((yrs==j)&dis).sum()),int(((yrs==j)&dis&(di==y)).sum())] for j in np.unique(yrs)}
    out.mkdir(parents=True,exist_ok=True)
    o=out/"private_predictions.npz";np.savez_compressed(o,t_train=t,y_train=y,prior_train=p,factors=factors[sel],**pred)
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=source_sha,archive_sha256=sha256(o.read_bytes()).hexdigest(),folds=len(led),n=len(t),
      first=date(t[0]),last=date(t[-1]),minimum_gap_days=min(gaps),minimum_fit_targets=min(fit for m,fit,ev in led),
      by_year=by_year,disagree=int(dis.sum()),erasure_wins=int((dis&(di==y)).sum()),statistics=stats)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

