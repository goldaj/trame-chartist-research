"""Contrast joint encoding versus combining the frozen single-channel heads."""
import json
import sys
import numpy as np
from research.token_grammar.wickchoir import summary

def audit(path,original):
    z=np.load(path);o=np.load(original)
    t,y,p,q=[z[k] for k in ("t","y","prior","base")]
    assert len(t)==1826 and np.all(np.diff(t)==86400)
    assert str(t[0].astype("datetime64[s]")).startswith("2017") and str(t[-1].astype("datetime64[s]")).startswith("2021")
    assert all(np.array_equal(z[k],o[k]) for k in ("t","y","prior","base"))
    h,s,a,m=[z[k] for k in ("hour_long","minutesign_long","minuteamp_long","cross")]
    assert np.array_equal(h,o["cross"])
    d=np.clip(s+a-h,0.,1.);avg=(s+a)/2
    the={"base":q,"cross":m,"symbol_hour":h,"symbol_sign":s,"symbol_amp":a,"additive":d,"average":avg}
    scored=summary(t,y,p,the)
    scored["differs_from_joint"]={k:int(((v>p)!=(m>p)).sum()) for k,v in the.items()}
    scored["abs_interaction_mean"]=float(np.abs(m-(s+a-h)).mean())
    return scored

if __name__=="__main__":print(json.dumps(audit(*sys.argv[1:]),sort_keys=True,indent=2))
