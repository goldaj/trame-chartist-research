"""H1-797: out-of-lot Bitstamp quote qualification with explicit missing windows."""
import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar.eurhour_h1_796 import epoch
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PROTOCOL="3aa4035e6b5a493493810e76ce2f356ca592cb38"
DATES=("2017-01-02","2017-07-03","2019-07-01","2021-01-04","2021-07-05")
def load(path,pair,grid):
    b=path.read_bytes()
    assert len(b)<=27000
    obj=json.loads(b)["data"]
    assert obj["pair"]==pair
    a={}
    for k in obj["ohlc"]:
        t=int(k["timestamp"]); v=[float(k[w]) for w in ("open","high","low","close","volume")]
        o,h,l,c,n=v
        assert t not in a and t%tr.H1==0 and 0<l<=min(o,c)<=max(o,c)<=h and n>=0 and np.isfinite(v).all()
        a[t]=v
    assert sorted(a)==[*grid,int(grid[-1]+tr.H1)]
    return np.array([a[t] for t in grid]),sha256(b).hexdigest(),len(b)
def measures(r,s,mask):
    return dict(n=int(mask.sum()),opposite=int(np.sum(mask&(r*s<0))),
      implied_median_bps=float(1e4*np.median(abs(r[mask]-s[mask]))),
      usd_median_bps=float(1e4*np.median(abs(r[mask]))))
def audit(root,out):
    folder=Path("input");assert sha256(tr.files(folder,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=read("H1",folder,tr.H1);res={};bytes_=0;shas={}
    for d in DATES:
        tape={}
        g=epoch(d)+np.arange(168)*tr.H1
        for p in ("BTC/USD","BTC/EUR"):
            f=f"{p.lower().replace('/','')}-{d}.json"
            if not (root/f).exists():continue
            tape[p],shas[f],n=load(root/f,p,g);bytes_+=n
        if len(tape)<2:
            res[d]=dict(missing=list(sorted({"BTC/USD","BTC/EUR"}-tape.keys())))
            continue
        a,b=tape["BTC/USD"],tape["BTC/EUR"]
        ix=np.searchsorted(ht,g+tr.H1)
        assert np.array_equal(ht[ix],g+tr.H1)
        eq=np.isclose(a,hx[ix],rtol=0,atol=1e-8).sum(0).tolist()
        u=np.round(np.diff(np.log(a[:,3])),12);v=np.round(np.diff(np.log(b[:,3])),12)
        traded=(a[:,4]>0)&(b[:,4]>0);good=traded[1:]&traded[:-1]
        day=(g[1:]//tr.DAY+3)%7
        wk=day>=5;control=(day==0)|(day==4)
        assert all((good&m).sum()>0 for m in (wk,~wk,control,~control))
        res[d]=dict(positive_volume_paired_hours=int(traded.sum()),same_usd_fields=eq,
                 weekends=measures(u,v,wk&good),weekdays=measures(u,v,~wk&good),
                 friday_monday=measures(u,v,control&good),other_days=measures(u,v,~control&good))
    assert bytes_<300000
    full=[x for x in res.values() if "weekends" in x]
    frac=lambda a,b:a["opposite"]/a["n"]>b["opposite"]/b["n"]
    med=lambda a,b:a["implied_median_bps"]>b["implied_median_bps"]
    counts={}
    for k,l in (("weekends","weekdays"),("friday_monday","other_days")):
        counts[k]=dict(opposite_more=int(sum(frac(x[k],x[l]) for x in full)),median_more=int(sum(med(x[k],x[l]) for x in full)))
    obj=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      prior_cache_sha256=tr.SOURCE,bytes=bytes_,response_shas=shas,verified_windows=len(full),comparisons=counts,windows=res)
    out.write_text(json.dumps(obj,indent=2,sort_keys=True)+"\n")
if __name__=="__main__":
    import sys
    audit(Path(sys.argv[1]),Path(sys.argv[2]))
