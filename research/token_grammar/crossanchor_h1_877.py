"""Cross anchors on the same BTC/USD hours with frozen Bitstamp predictions."""
from hashlib import sha256
import json
from pathlib import Path
import sys
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.s3r_exotic.reckon import record
from research.s3r_exotic.coinbase_more import YEARS,window,stamp,parse
PROTOCOL="ef53e4711eb37c3299854db3abaaa9ae202ba44c"


def targets(a,b):
    # Each input is log price at previous hour, origin, and arrival.
    future=(a[:,2]+b[:,2])/2
    start=(a[:,1]+b[:,1])/2
    return np.c_[future>a[:,1],future>b[:,1],
                 a[:,2]>start,b[:,2]>start,a[:,2]>a[:,1],b[:,2]>b[:,1]]


def check():
    a=np.array([[0,.01,0],[0,.01,.04]])
    b=np.array([[0,-.01,0],[0,-.01,.04]])
    np.testing.assert_equal(targets(a,b)[:,:2],[[False,True],[True,True]])
    np.testing.assert_equal(targets(a+5,b+5),targets(a,b))


def counts(lab,q):
    # axes: labels, forecasts, [positive hits, negative hits, positive totals, negative totals]
    y=lab[:,:,None];d=q[:,None,:]
    return np.stack(((d&y).sum(0),(~d&~y).sum(0),np.broadcast_to(y.sum(0),(lab.shape[1],q.shape[1])),
        np.broadcast_to((~y).sum(0),(lab.shape[1],q.shape[1]))),-1)


def scores(c):
    return ((c[...,0]/c[...,2]+c[...,1]/c[...,3])/2,(c[...,0]+c[...,1])/(c[...,2]+c[...,3]))


def report(y,d,week):
    stats=np.stack([counts(y[week==k],d[week==k]) for k in np.unique(week)])
    draws=np.random.default_rng(20261209).integers(len(stats),size=(2000,len(stats)))
    point=scores(stats.sum(0));resample=scores(stats[draws].sum(1))
    def diff(s):
        return dict(start=(s[...,0,0]-s[...,0,1])-(s[...,1,0]-s[...,1,1]),
                 finish=(s[...,2,0]-s[...,2,1])-(s[...,3,0]-s[...,3,1]),
                 naive=(s[...,0,2]+s[...,1,3]-s[...,0,3]-s[...,1,2])/2)
    result={}
    for i,k in enumerate(("balanced","accuracy")):
        est=diff(point[i]);boot=diff(resample[i])
        result[k]=dict(matrix=point[i].tolist(),
            contrasts={n:dict(delta=float(v),ci95=np.quantile(boot[n],[.025,.975]).tolist()) for n,v in est.items()})
    same=y[:,0]==y[:,1]
    result["agreement_strata"]={k:dict(n=int(g.sum()),correct_start_table=(
        y[g,:2,None]==d[g,None,:]).sum(0).tolist()) for k,g in (("equal",same),("different",~same))}
    return result


def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,ha=record(root,54);cen,hb=record(root,115)
    for k in ("t","y","prior","cut"):np.testing.assert_equal(dt[k],cen[k])
    t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);a={k:np.log(v) for k,v,w in zip(ht,hx[:,3],hx[:,4]) if w>0}
    folder=root/"crossvenue03";old=json.loads((folder/"analysis/metrics.json").read_text())["weeks"]
    ix=[];u=[];v=[];group=[];week_counts={}
    for year in YEARS:
        raw=(folder/f"coinbase_{year}.json").read_bytes()
        pin=sha256(raw).hexdigest();assert pin==old[year]["sha256"]
        nonzero={r[0]+tr.H1 for r in json.loads(raw) if np.isfinite(r[5]) and r[5]>0}
        cb,ignored=parse(raw,year);b={k:np.log(v0) for k,v0 in cb.items() if k in nonzero}
        lo,hi=map(stamp,window(year));j=np.flatnonzero((t>=lo+3*tr.H1)&(t<hi))
        count=0
        for i in j:
            w=t[i]-tr.H1*np.arange(2,-1,-1)
            if not all(k in a and k in b for k in w):continue
            u.append([a[k] for k in w]);v.append([b[k] for k in w])
            group.append(year);ix.append(i);count+=1
        week_counts[year]=dict(count=count,possible=len(j),sha256=pin,out_of_window=ignored)
    A=np.array(u);B=np.array(v);ix=np.array(ix);week=np.array(group)
    assert len(week_counts)==20 and len(np.unique(ix))==len(ix)
    lab=targets(A,B);np.testing.assert_equal(lab[:,4],y[ix])
    calls=np.c_[q[ix]>p[ix],cen["min5"][ix]>p[ix],A[:,1]<A[:,0],B[:,1]<B[:,0]]
    res=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      bitstamp_sha256=tr.SOURCE,prediction_content_sha256=[ha,hb],n=len(ix),weeks=week_counts,
      label_rows=["start_A","start_B","finish_A","finish_B","native_A","native_B"],
      prediction_columns=["cut","min5","reverse_A","reverse_B"], positives=lab.sum(0).tolist(),
      agreements=[int((lab[:,i]==lab[:,i+1]).sum()) for i in (0,2,4)],
      results=report(lab,calls,week))
    out.write_text(json.dumps(res,sort_keys=True,indent=2,allow_nan=False)+"\n")


if __name__=="__main__":
    run(Path(sys.argv[1]))
