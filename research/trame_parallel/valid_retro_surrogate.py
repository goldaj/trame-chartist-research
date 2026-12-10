"""Squared-loss effect of replacing TWIN with a 0.5 baseline."""
from pathlib import Path
import numpy as np
import sys,json

def audit(path):
    with np.load(path) as a:
        t,y,q,l,s=(a[k] for k in ("t","y","base","long","short"))
        assert len(t)==1826 and len(t)==len(set(t.tolist())) and t.max()<1640995200
        assert np.array_equal(a["cross"],l)
        on=(l>0)&(l<1)&(s>0)&(s<1)
        l0=.5+(l-q);s0=.5+(s-q)
        d=(l-y)**2-(s-y)**2
        d0=(l0-y)**2-(s0-y)**2
        np.testing.assert_allclose((d-d0)[on],(2*(q-.5)*(l-s))[on],rtol=0,atol=2e-15)
        sg=lambda x:np.sign(np.round(x,14))
        flip=sg(d)!=sg(d0)
        classes={}
        for name,mask in (("all",on),("down",on&(y==0)),("up",on&(y==1))):
            classes[name]=dict(n=int(mask.sum()),brier_short_preferred=int((sg(d[mask])>0).sum()),
                surrogate_short_preferred=int((sg(d0[mask])>0).sum()),
                preference_changes=int(flip[mask].sum()),real_gain=float(d[mask].mean()),
                surrogate_gain=float(d0[mask].mean()))
        return dict(clipped_excluded=int((~on).sum()),classes=classes,
                    flat_outside_unit=int((on&((l0<0)|(l0>1)|(s0<0)|(s0>1))).sum()))
if __name__=="__main__":
    print(json.dumps(audit(Path(sys.argv[1])),sort_keys=True,indent=2))
