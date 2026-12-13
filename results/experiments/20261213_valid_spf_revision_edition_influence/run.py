from pathlib import Path
from datetime import datetime,date,time,timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal
import hashlib,json,sys,numpy as np
def run(ref,reg):
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y","additive","prior")]
    assert len(t)==1826 and (t%86400==0).all() and (np.diff(t)==86400).all() and t.max()<1640995200
    z=json.loads(Path(reg).read_text(),parse_float=Decimal)["rows"]
    assert len(z)==20 and all(z[i]["next"]==z[i+1]["previous_for_current"] for i in range(19))
    cutoffs=[int(datetime.combine(date.fromisoformat(r["release_date_ny"])+timedelta(days=1),time(0),ZoneInfo("America/New_York")).timestamp()) for r in z]
    assert set(a%86400 for a in cutoffs)<={14400,18000}
    origin=t-86400; y=y.astype(bool);base=q>p
    cur=np.array([r["current"]-r["previous_for_current"] for r in z],float)
    idx=np.array([float(r["next"]) if r["next"] is not None else np.nan for r in z])
    glide=np.r_[np.nan,np.diff(idx)];prev=np.r_[np.nan,cur[:-1]]
    # T1 2017 and T4 2021 cannot produce a comparable gliding change;
    # remove exact zero from each of the three diagnostic inputs on that support.
    active=(cur!=0)&(glide!=0)&(prev!=0)&np.isfinite(glide)&np.isfinite(prev)
    assert active.sum()<=18 and not active[0] and not active[-1]
    w=np.where(y,.5/y.sum(),.5/(~y).sum())*100
    cells=((origin[:,None]-np.array(cutoffs)[None,:])>=0)&((origin[:,None]-np.array(cutoffs)[None,:])<7*86400)&active[None,:]
    assert (cells.sum(1)<=1).all() and int(cells.sum())==119 and active.sum()==17
    m=cells.any(1); ix=cells.argmax(1); good=(base==y)
    calendar=np.where(m,True,base)
    crisis=np.array([r["release_date_ny"].startswith("2020") for r in z])[active]
    def comp(cand,ref):
        good2=(ref==y)
        d=((cand==y).astype(int)-good2.astype(int))*w
        by=d@cells[:,active].astype(float)
        total=float(d.sum());assert abs(by.sum()-total)<1e-10
        leave=total-by
        return dict(total_gain=total,positive=int((by>1e-12).sum()),negative=int((by<-1e-12).sum()),
            zero=int((abs(by)<=1e-12).sum()),leave_min=float(leave.min()),leave_max=float(leave.max()),
            crisis_contribution=float(by[crisis].sum()),skip_crisis=float(by[~crisis].sum()),
            crisis_editions=int(crisis.sum()),noncrisis_editions=int((~crisis).sum()))
    result={}
    for k,r,expected in (("current",cur,54.114368945863816),("rolling",glide,54.64781474871151)):
        s=np.where(m,r[ix]<0,base)
        assert abs(float(w@(s==y))-expected)<1e-8
        result[k]={"vs_twin":comp(s,base),"vs_calendar":comp(s,calendar)}
    print(json.dumps(result,indent=2))
if __name__=="__main__":run(*sys.argv[1:])
