"""D1-634: construct strictly pre-2017 out-of-fold pilot predictions."""
import csv,gzip
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.typedstack_d1 import word
PROTOCOL="7863fbf7965bd01c2b9352ff69f117569c0cf19d"
LIMIT=int(np.datetime64("2017-01-01","s").astype("int64"))
def block(x):
    logs=np.log(x[...,:4])
    a=logs.reshape(-1,4,6,4)
    d=a[:,:,:,1].max(2)-a[:,:,:,2].min(2)
    b=a[:,:,5,3]-a[:,:,0,0]
    v=x[:,:,4].reshape(-1,4,6).sum(2)
    tv=v.sum(1,keepdims=True)
    s,w=word(logs[:,-16:]).transpose(1,0,2)
    return dict(block=np.divide(b,d,out=np.zeros_like(b),where=d>0),
       typed=np.c_[s.mean(1),abs(s).mean(1),w.mean(1),abs(w).mean(1)],
       volume=np.divide(v,tv,out=np.full_like(v,.25),where=tv>0))
def generate(d,x,limit):
    k=np.arange(21,len(d));k=k[(d[k]-d[k-21]==21*tr.DAY)&(d[k]<limit)]
    close=x[:,:,3][:,-1]
    y=close[k]>close[k-1]
    f=block(x[k-1])
    f["ranks"]=np.column_stack([np.sign(close[k-1,None]-close[k[:,None]-np.arange(2,n+2)]).mean(1)/2 for n in (1,5,10,20)])
    return d[k],y,f
def estimate(z,y,train,ev):
    u=z[train];mean=u.mean(0);disp=np.maximum(1,u.std(0));u=(u-mean)/disp
    p=y[train].mean();n=len(u)
    w=np.linalg.solve(u.T@u/n+.1*np.eye(u.shape[1]),u.T@(y[train]-p)/n)
    return np.clip(p+(z[ev]-mean)/disp@w,0,1)
def check():
    x=np.tile([10.,14.,8.,12.,1.],(24,24,1))
    d=(1+np.arange(len(x)))*tr.DAY
    t,y,f=generate(d,x,d[-1]);e=x.copy();e[22:,:,:4]*=10
    u,v,g=generate(d,e,d[-1])
    assert len(t)==2 and np.array_equal(t,u)
    for k in f:np.testing.assert_equal(f[k],g[k])
    assert not y[-1] and v[-1]
    np.testing.assert_equal(f["volume"],.25*np.ones((2,4)))
def run(out):
    check();p=tr.files(Path("input"),"H1")[0];source=sha256(p.read_bytes()).hexdigest();assert source==tr.SOURCE
    ts=[];z=[]
    with gzip.open(p,"rt",encoding="utf-8",newline="") as f:
        r=csv.reader(f)
        assert next(r)[:6]==["datetime_utc","open","high","low","close","volume"]
        for row in r:
            h=int(datetime.fromisoformat(row[0]).timestamp())
            if h>=LIMIT:break
            assert row[0].endswith("+00:00") and h%tr.H1==0 and (not ts or h>ts[-1])
            ts.append(h);z.append([float(v) for v in row[1:6]])
    t=np.asarray(ts);x=np.asarray(z)
    end=np.flatnonzero((t+tr.H1)%tr.DAY==0);end=end[end>=23]
    ix=end[:,None]-np.arange(23,-1,-1)
    ok=np.all(t[ix]==t[end,None]-tr.H1*np.arange(23,-1,-1),axis=1)
    tt,y,f=generate(t[end[ok]]+tr.H1,x[ix[ok]],LIMIT)
    assert len(tt)==1805
    pred={k:np.full(len(tt),np.nan) for k in f};p=np.full(len(tt),np.nan);sel=np.zeros(len(tt),bool);months=tr.month(tt);gaps=[];led=[]
    for month in np.unique(months):
        start=int(month.astype("datetime64[s]").astype(int))
        train=tt<start-20*tr.DAY;ev=months==month
        if train.sum()<365:continue
        assert tt[train].max()<start-20*tr.DAY
        gaps.append(int(tt[ev].min()-tt[train].max())//tr.DAY)
        led.append((str(month),int(train.sum()),int(ev.sum())))
        for k,v in f.items():pred[k][ev]=estimate(v,y,train,ev)
        p[ev]=y[train].mean();sel|=ev
    assert sel.sum()==1402 and len(led)==46
    t,y,p=tt[sel],y[sel],p[sel]
    pred={k:q[sel] for k,q in pred.items()}
    pred["equal"]=np.mean(list(pred.values()),axis=0);pred["prior_only"]=p
    def date(a):return str(np.datetime64(int(a),"s"))
    stats={k:dict(ba=float(tr.ba(tr.confusion(y,v,p).sum(0))),brier=float(np.square(v-y).mean()),
            differing_from_ranks=int(((v>p)!=(pred["ranks"]>p)).sum())) for k,v in pred.items()}
    out.mkdir(parents=True,exist_ok=True)
    o=out/"private_predictions.npz";np.savez_compressed(o,t_train=t,y_train=y,prior_train=p,**pred)
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      h1_sha256=source,archive_sha256=sha256(o.read_bytes()).hexdigest(),folds=len(led),n=len(t),
      first=date(t[0]),last=date(t[-1]),minimum_gap_days=min(gaps),minimum_fit_targets=min(fit for m,fit,ev in led),statistics=stats)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
