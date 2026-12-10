"""Pairwise class-specific attribution on already frozen predictions."""
import sys,json
import numpy as np
from pathlib import Path
CANDS=("cross","simple_long","single_long","skip_long","front_short")
def audit(path):
    ref=json.loads(path.with_name("metrics.json").read_text())["pooled"]["scores"]
    with np.load(path) as a:
        t,y,prior=(a[n] for n in ("t","y","prior"))
        assert len(t)==1826 and len(t)==len(set(t.tolist())) and t.max()<1640995200
        base=a["base"]>prior
        models={}
        for k in ("base",*CANDS):
            pred=a[k]>prior
            shifts={}
            for alt in ("base","simple_long"):
                b=a[alt]>prior
                classes={}
                for y0 in (0,1):
                    mask=y==y0; now=pred[mask]==y0;old=b[mask]==y0
                    classes[y0]=dict(n=int(mask.sum()),wins=int((now&~old).sum()),
                            losses=int((~now&old).sum()),recall=float(now.mean()),
                            delta=float(now.mean()-old.mean()))
                shifts[alt]=classes
            assert abs(sum(c["recall"] for c in shifts["base"].values())/2-ref[k]["ba"])<1e-12
            models[k]=dict(shifts=shifts,accuracy=float((pred==y).mean()),
                         up_rate=float(pred.mean()))
        return models
if __name__=="__main__":
    print(json.dumps(audit(Path(sys.argv[1])),sort_keys=True,indent=2))
