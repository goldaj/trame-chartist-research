from pathlib import Path
from datetime import datetime,date,time,timedelta
from zoneinfo import ZoneInfo
from decimal import Decimal
import hashlib,json,sys,numpy as np
def run(ref,reg):
    f=Path(ref)
    assert hashlib.sha256(f.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(f,allow_pickle=False) as z:t,y,q,p=[z[k] for k in ("t","y","cut","prior")]
    assert len(t)==43800 and (t%3600==0).all() and (np.diff(t)>0).all() and t.max()<1640995200
    z=json.loads(Path(reg).read_text(),parse_float=Decimal)["rows"]
    assert len(z)==20 and all(z[i]["next"]==z[i+1]["previous_for_current"] for i in range(19))
    cutoffs=[int(datetime.combine(date.fromisoformat(r["release_date_ny"])+timedelta(days=1),time(0),ZoneInfo("America/New_York")).timestamp()) for r in z]
    assert set(a%86400 for a in cutoffs)<={14400,18000}
    origin=t-3600; y=y.astype(bool);base=q>p
    cur=np.array([r["current"]-r["previous_for_current"] for r in z],float)
    idx=np.array([float(r["next"]) if r["next"] is not None else np.nan for r in z])
    glide=np.r_[np.nan,np.diff(idx)];prev=np.r_[np.nan,cur[:-1]]
    # T1 2017 and T4 2021 cannot produce a comparable gliding change;
    # remove exact zero from each of the three diagnostic inputs on that support.
    active=(cur!=0)&(glide!=0)&(prev!=0)&np.isfinite(glide)&np.isfinite(prev)
    assert active.sum()<=18 and not active[0] and not active[-1]
    def comp(s,b,m,y):
        w=np.where(y,.5/y.sum(),.5/(~y).sum())*100
        ok=s==y; good=b==y
        def by(v):return [int((v&(y==k)).sum()) for k in (0,1)]
        return dict(n=len(y),support=int(m.sum()),base=float(w@good),score=float(w@ok),
              repairs=by(ok&~good),harms=by(~ok&good),oracle=float(w@(good|m)))
    out={"usable_releases":int(active.sum()),"excluded":[z[i]["survey_quarter"] for i in range(20) if not active[i]],"windows":{}}
    cutoff=np.array(cutoffs);age=origin[:,None]-cutoff[None,:]
    early=t<1577836800
    for N in (6,24,168,720):
        cells=(age>=0)&(age<N*3600)&active[None,:]
        assert (cells.sum(1)<=1).all()
        m=cells.any(1); ix=cells.argmax(1); obs={'editions_with_origin':int(cells.any(0).sum())}
        for k,r in (("current",cur),("rolling",glide),("stale",prev),("always_up",-np.ones(20))):
            s=np.where(m,r[ix]<0,base)
            obs[k]=comp(s,base,m,y)
            if k=="current":
                obs["current_early"]=comp(s[early],base[early],m[early],y[early])
                obs["current_late"]=comp(s[~early],base[~early],m[~early],y[~early])
        out["windows"][N]=obs
    print(json.dumps(out,indent=2))
if __name__=="__main__":run(*sys.argv[1:])
