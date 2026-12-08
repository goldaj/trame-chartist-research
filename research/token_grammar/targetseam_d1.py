"""Audit auxiliary open-close signs without altering the official BTC target."""
import csv,json
from hashlib import sha256
from pathlib import Path
from datetime import datetime
import numpy as np
from research.token_grammar import triscope as tr
P="45c9c26be38e572e35f8a4d001392da1d1a420c4"
def parts(previous,opening,closing):
    return np.sign(closing-previous),np.sign(closing-opening),np.sign(opening-previous)
def check():
    a=np.array([100.,100.,99.]);b=np.array([102.,98.,99.]);c=np.array([101.,99.,99.])
    np.testing.assert_equal(parts(a,b,c),([1,-1,0],[-1,1,0],[1,-1,0]))
    np.testing.assert_equal(parts(4*a,4*b,4*c),parts(a,b,c))
def daily(f):
    v={}
    with f.open(newline="") as s:
        for a in csv.DictReader(s):
            ds=datetime.fromisoformat(a["datetime_utc"]);d=int(ds.timestamp())+tr.DAY
            assert d<=tr.END and d%tr.DAY==0 and d not in v
            o,c=(float(a[k]) for k in ("open","close"));assert min(o,c)>0
            v[d]=(o,c)
    return v
def run():
    check();d,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(d[k] for k in ("t","y","prior","additive"));assert len(t)==1826 and t.max()<tr.END
    f=Path("input/daily_prefix.csv");v=daily(f)
    o,c=np.array([v[k] for k in t]).T;pr=np.array([v[k-tr.DAY][1] for k in t])
    main,other,gap=parts(pr,o,c)
    np.testing.assert_equal(main>0,y)
    bad=(other>0)!=y
    delta=np.abs(np.log(c/pr));gabs=np.abs(np.log(o/pr))
    return dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      data_sha256=sha256(f.read_bytes()).hexdigest(),reference_sha256=ref,n=len(y),fits=0,
      sign_counts={k:{str(i):int((a==i).sum()) for i in (-1,0,1)} for k,a in
                   (("close_close",main),("open_close",other),("gap",gap))},
      binary_mismatch=int(bad.sum()),ternary_mismatch=int((main!=other).sum()),
      median_move_bps={k:float(1e4*np.median(delta[m])) if m.any() else None for k,m in (("matching",~bad),("different",bad))},
      median_gap_bps={k:float(1e4*np.median(gabs[m])) if m.any() else None for k,m in (("matching",~bad),("different",bad))},
      perfect_aux_binary_ba=float(tr.ba(tr.confusion(y,(other>0).astype(float),p).sum(0))),
      off_diagonal_binary_counts=dict(body_up_close_not_up=int(((other>0)&~y.astype(bool)).sum()),
                                    body_not_up_close_up=int(((other<=0)&y.astype(bool)).sum())))
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
