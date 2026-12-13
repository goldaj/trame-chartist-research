from pathlib import Path
from datetime import datetime, date, time, timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal
import hashlib, json, sys
import numpy as np

def decompose(file, col, step, size, sha, cutoff, active, sign):
    f=Path(file)
    assert hashlib.sha256(f.read_bytes()).hexdigest()==sha
    with np.load(f,allow_pickle=False) as z:
        t,y,q,p=(z[k] for k in ("t","y",col,"prior"))
    assert len(t)==size and np.all(t%step==0) and np.all(np.diff(t)>0)
    assert t.max()<1640995200 and set(y)=={0,1}
    y=y.astype(bool); base=q>p; origin=t-step
    w=np.where(y,50/y.sum(),50/(~y).sum())
    a=origin[:,None]-cutoff[None,:]
    cells=(a>=0)&(a<7*86400)&active
    assert (cells.sum(1)<=1).all() and np.array_equal(cells.any(0),active)
    gains=((sign==y[:,None]).astype(int)-(base==y).astype(int)[:,None])
    mass=((w[:,None]*gains*cells).sum(0))[active]
    alt=np.where(cells.any(1),sign[cells.argmax(1)],base)
    base_score=float(w@(base==y)); score=float(w@(alt==y))
    assert abs(mass.sum()-(score-base_score))<1e-10
    return mass,dict(n=size,base=base_score,rolling=score,delta_pp=float(mass.sum()),
                     origins=int(cells.sum()),top3_absolute_share=float(np.sort(abs(mass))[-3:].sum()/abs(mass).sum()))

def run(h,d,r):
    rows=json.loads(Path(r).read_text(),parse_float=Decimal)["rows"]
    assert len(rows)==20 and all(rows[i]["next"]==rows[i+1]["previous_for_current"] for i in range(19))
    tz=ZoneInfo("America/New_York")
    cut=np.array([int(datetime.combine(date.fromisoformat(x["release_date_ny"])+timedelta(days=1),time(0),tz).timestamp()) for x in rows])
    assert set(cut%86400)=={14400,18000}
    cur=np.array([float(x["current"]-x["previous_for_current"]) for x in rows])
    glide=np.r_[np.nan,np.diff([float(x["next"]) if x["next"] is not None else np.nan for x in rows])]
    prior=np.r_[np.nan,cur[:-1]]
    active=np.isfinite(glide)&np.isfinite(prior)&(glide!=0)&(prior!=0)&(cur!=0)
    assert active.sum()==17
    H,hstats=decompose(h,"cut",3600,43800,"ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546",cut,active,glide<0)
    D,dstats=decompose(d,"additive",86400,1826,"2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383",cut,active,glide<0)
    q=np.array([x["survey_quarter"] for x in rows])[active]
    syms=["+" if v>1e-12 else "-" if v< -1e-12 else "0" for v in H]
    symd=["+" if v>1e-12 else "-" if v< -1e-12 else "0" for v in D]
    joint={a+b:sum(x==a and y==b for x,y in zip(syms,symd)) for a in "+-0" for b in "+-0"}
    yr=[dict(year=s,n=sum(x.startswith(s) for x in q),h_pp=float(sum(v for x,v in zip(q,H) if x.startswith(s))),d_pp=float(sum(v for x,v in zip(q,D) if x.startswith(s)))) for s in sorted({x[:4] for x in q})]
    print(json.dumps(dict(H=hstats,D=dstats,joint=joint,years=yr),indent=2))
if __name__=="__main__":
    run(*sys.argv[1:])
