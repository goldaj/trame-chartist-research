from pathlib import Path
from hashlib import sha256
from fractions import Fraction as F
import numpy as np
import json

def get(p):
    assert sha256(p.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
    with np.load(p) as z:
        t,y,a,q=(z[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<1640995200 and (t%3600==0).all()
    return (t-3600).astype("datetime64[s]"),y,q>=a

def main():
    o,y,q=get(Path("exotic54/private_predictions.npz"))
    m=o.astype("datetime64[M]")
    begin=m.astype("datetime64[D]")
    delta=(o-begin).astype("timedelta64[h]").astype(int)
    ok=(m>=np.datetime64("2019-07","M"))&(m<=np.datetime64("2021-12","M"))&(delta<24)&(delta>=0)
    assert len(np.unique(m[ok]))==30
    errors=(q!=y)
    n=tuple(int(np.sum(y==c)) for c in (False,True))
    def benefit(mask):
        r=tuple(int(np.sum(mask&(y==c))) for c in (False,True))
        return r,sum(F(a,2*b) for a,b in zip(r,n))
    e,loss=benefit(errors)
    base=1-loss
    assert abs(float(base)-.5571427244616225)<1e-12
    pool=F("0.5719749426775407")
    print("base",float(base))
    for k,s in (("generous",ok),("interior",ok&(delta>=1)&(delta<=22))):
        assert s.sum()==(720 if k=="generous" else 660)
        r,d=benefit(s&errors)
        upper=pool+d
        print(json.dumps(dict(k=k,eligible=int(s.sum()),repairable=r,delta_pp=float(100*d),
                              alone=float(base+d),combined_disjoint=float(upper),
                              remaining_pp=float(100*(F(".60")-upper)))))
if __name__=="__main__":
    main()
