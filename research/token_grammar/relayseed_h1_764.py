"""Pre-2017 pair archive with disjoint lexical and directional fitting."""
import csv,gzip
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.oofseed_h1 import estimate
from research.token_grammar.grammarinnovation_h1_752 import feature,recover
from research.token_grammar.cancelwall_h1 import source
PROTOCOL="32911890254478215dc778f7659588c393dca8e6"
LIMIT=int(np.datetime64("2017-01-01","s").astype("int64"))
def pack(t,x):
    end=t-2*tr.H1;k=np.arange(42,len(t));k=k[t[k]<LIMIT];close=x[:,3]
    b,ok=source(t,x,end[k]);o,ok2=source(t,x,end[k]-24*tr.H1)
    contiguous=(t[k]-t[k-41]==41*tr.H1)
    k=k[ok&ok2&contiguous];b=b[ok&ok2&contiguous];o=o[ok&ok2&contiguous]
    a,g=feature(b,o)
    ranks=np.column_stack([np.sign(close[k-2,None]-close[k[:,None]-np.arange(3,n+3)]).mean(1)/2 for n in (1,4,8,15)])
    amp=b[:,:,1].max(1)-b[:,:,2].min(1)
    return t[k],close[k]>close[k-1],a,g,ranks,amp
def check():
    t=np.arange(1,111)*tr.H1;x=np.tile([10.,14.,8.,12.,1.],(len(t),1));cut=67
    a=pack(t,x);x[cut-1:,:4]*=10;b=pack(t,x)
    ok=a[0]<t[cut]+tr.H1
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
    tt,y,a,g,ranks,amp=pack(np.asarray(ts)+tr.H1,np.asarray(z))
    p=np.full(len(tt),np.nan);sel=np.zeros(len(tt),bool);months=tr.month(tt);gaps=[];led=[]
    pred={k:np.full(len(tt),np.nan) for k in ("innovation","ranks")}
    factors=np.zeros((len(tt),3))
    for month in np.unique(months):
        start=int(month.astype("datetime64[s]").astype(int))
        hist=np.flatnonzero(tt<start-20*tr.H1)[-1440:];ev=months==month
        if len(hist)<720:continue
        middle=len(hist)//2;lex=hist[:middle];train=np.zeros(len(tt),bool);train[hist[middle:]]=True
        assert tt[lex[-1]]<tt[train].min()<=tt[train].max()<start-20*tr.H1<=tt[ev].min()
        gaps.append(int(tt[ev].min()-tt[train].max())//tr.H1)
        led.append((str(month),int(train.sum()),int(ev.sum())))
        u,_=recover(a,g,lex);innovation=np.clip(g-u,-.5,.5)
        pred["innovation"][ev]=estimate(np.c_[a,innovation],y,train,ev)
        pred["ranks"][ev]=estimate(ranks,y,train,ev)
        factors[ev]=np.c_[ranks[ev,-1],abs(innovation[ev]).mean(1),amp[ev]]
        p[ev]=y[train].mean();sel|=ev
    assert sel.any() and tt[sel].max()<LIMIT and np.isfinite(factors[sel]).all()
    t,y,p=tt[sel],y[sel],p[sel]
    pred={k:q[sel] for k,q in pred.items()}
    pred["equal"]=(pred["innovation"]+pred["ranks"])/2
    dr=pred["ranks"]>p;di=pred["innovation"]>p;dis=dr!=di
    def date(a):return str(np.datetime64(int(a),"s"))
    stats={k:dict(ba=float(tr.ba(tr.confusion(y,v,p).sum(0))),brier=float(np.square(v-y).mean())) for k,v in pred.items()}
    yrs=t.astype("datetime64[s]").astype("datetime64[Y]")
    by_year={str(j):[int((yrs==j).sum()),int(((yrs==j)&dis).sum()),int(((yrs==j)&dis&(di==y)).sum())] for j in np.unique(yrs)}
    out.mkdir(parents=True,exist_ok=True)
    o=out/"private_predictions.npz";np.savez_compressed(o,t_train=t,y_train=y,prior_train=p,factors=factors[sel],**pred)
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=source_sha,archive_sha256=sha256(o.read_bytes()).hexdigest(),folds=len(led),n=len(t),
      first=date(t[0]),last=date(t[-1]),minimum_gap_hours=min(gaps),minimum_fit_targets=min(fit for m,fit,ev in led),
      by_year=by_year,disagree=int(dis.sum()),innovation_wins=int((dis&(di==y)).sum()),statistics=stats)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))

