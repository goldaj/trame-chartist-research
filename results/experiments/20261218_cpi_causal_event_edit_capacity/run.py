"""Frozen 2021 BLS edit-capacity diagnostic; no price or reserve reads."""
from pathlib import Path
import hashlib, json, sys
from datetime import datetime, timezone, timedelta
from zoneinfo import ZoneInfo
import numpy as np
DATE = "01-13 02-10 03-10 04-13 05-12 06-10 07-13 08-11 09-14 10-13 11-10 12-10".split()
UTC = timezone.utc
NY = ZoneInfo("America/New_York")
def ts(s): return int(datetime.fromisoformat(s).replace(tzinfo=UTC).timestamp())
lo, hi = ts("2021-01-01"), ts("2022-01-01")
release = [int(datetime.fromisoformat("2021-"+s+"T08:30:00").replace(tzinfo=NY).timestamp()) for s in DATE]
def load(path,hours,key,expected,logical=False):
    if not logical: assert hashlib.sha256(path.read_bytes()).hexdigest()==expected
    with np.load(path,allow_pickle=False) as a:
        if logical:
            digest=hashlib.sha256()
            for k in a.files:
                digest.update(k.encode()); digest.update(a[k].tobytes())
            assert digest.hexdigest()==expected
        t,y,score,prior=(a[k] for k in ("t","y",key,"prior"))
    step=hours*3600
    assert np.max(t)<hi and np.all(t%step==0) and np.all(np.diff(t)>0)
    origin=t-step
    take=(origin>=lo)&(origin<hi)
    assert np.isfinite(score[take]).all() and np.isfinite(prior[take]).all()
    return origin[take],y[take].astype(bool),score[take]>prior[take]
def summarize(origin,y,guess,step,windows):
    class_n=[int(np.sum(y==k)) for k in (0,1)]
    base=.5*sum(np.mean(guess[y==k]==k) for k in (0,1))
    out=[]
    for w in windows:
        for shift in (-7,0,7):
            anchors=[((r+shift*86400+step-1)//step)*step for r in release]
            possible={t+i*step for t in anchors for i in range(w) if lo<=t+i*step<hi}
            mask=np.isin(origin,sorted(possible))
            errs=mask&(y!=guess)
            repairs=[int(np.sum(errs&(y==k))) for k in (0,1)]
            gain=.5*sum(r/n for r,n in zip(repairs,class_n))
            out.append(dict(window=w,shift=shift,eligible=int(mask.sum()),repairs=repairs,
                            coverage_pct=100*mask.mean(),gain_pp=100*gain,ceiling_pct=100*(base+gain)))
    return dict(n=len(y),class_n=class_n,base_pct=100*base,rows=out)
if __name__=="__main__":
    h,d=map(Path,sys.argv[1:3])
    print(json.dumps({
        "H1":summarize(*load(h,1,"cut","a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01"),3600,(1,3,6,24)),
        "D1":summarize(*load(d,24,"additive","9b43ac67c01ec84a4d53fdd4f680b07df83ead3fe0014b1d3eb5f09295ceb7a0",True),86400,(1,))
    },indent=2))
