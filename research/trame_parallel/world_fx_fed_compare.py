"""Date-matched BoC CHF/USD triangular mean vs Fed H.10 direct rate."""
from pathlib import Path
from hashlib import sha256
from datetime import date
import io,csv,json
import numpy as np
from research.trame_parallel.world_boc_fx import LO,HI

BOC="78524a74e8a92c48a1512a563596fd4878dadbbc4ea36fb712d7cd3212ddfbcd"

def scores(z,w,tol):
    a=np.where(z>tol,1,np.where(z < -tol,-1,0))
    b=np.where(w>tol,1,np.where(w < -tol,-1,0))
    m=(a!=0)&(b!=0)
    return dict(n=len(z),class_agreement=int((a==b).sum()),
                both_non_neutral=int(m.sum()),agreement_when_both_non_neutral=int(((a==b)&m).sum()))

def main():
    s=scores(np.array([0,2,-2.]),np.array([.1,2,2.]),.2)
    assert (s['class_agreement'],s['both_non_neutral'])==(2,2)
    root=Path('experiments-local/world_boc_fx')
    data=(root/'boc-private.json').read_bytes()
    assert sha256(data).hexdigest()==BOC
    c={}
    for o in json.loads(data)['observations']:
        d=date.fromisoformat(o['d']);assert LO<=d<=HI and d not in c
        a,b=[float(o[k]['v']) for k in ('FXUSDCAD','FXCHFCAD')]
        assert a>0 and b>0
        c[d]=a/b
    data=(root/'fed-private.csv').read_bytes()
    f={}
    for o in csv.DictReader(io.StringIO(data.decode('utf-8-sig'))):
        datekey='observation_date' if 'observation_date' in o else 'DATE'
        d=date.fromisoformat(o[datekey]);assert LO<=d<=HI and d not in f
        q=o['DEXSZUS']
        if q in ("","."):continue
        f[d]=float(q);assert f[d]>0
    d=sorted(c.keys()&f.keys())
    x=np.log([c[i] for i in d]);y=np.log([f[i] for i in d])
    a,b=np.diff(x),np.diff(y)
    print(json.dumps(dict(boc_n=len(c),fed_n=len(f),matched=len(d),first=str(d[0]),last=str(d[-1]),
                          strict=scores(a,b,0),deadband=scores(a,b,.0005),
                          return_corr=float(np.corrcoef(a,b)[0,1]),
                          abs_diff_levels_bp_median=float(10000*np.median(abs(x-y))),
                          abs_diff_levels_bp_q95=float(10000*np.quantile(abs(x-y),.95)),
                          boc_sha256=BOC,fed_sha256=sha256(data).hexdigest()),indent=2))


if __name__=="__main__":
    main()
