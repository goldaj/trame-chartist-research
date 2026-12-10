"""Label-aware ceiling, never an actual router."""
from pathlib import Path
import numpy as np
import json,sys
KEYS=("cross","negate_long","any_long","palindrome_long","simple_long")
def audit(path):
    ref=json.loads(path.with_name("metrics.json").read_text())["pooled"]["scores"]
    with np.load(path) as a:
        t,y,prior=(a[n] for n in ("t","y","prior"))
        year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
        assert set(year)==set(range(2017,2022)) and len(t)==1826
        base=(a["base"]>prior)==y
        long={k:(a[k]>prior)==y for k in KEYS}
        short={k:(a["front_short" if k=="cross" else k.replace("_long","_short")]>prior)==y for k in KEYS}
        mean=(np.array([a[k] for k in KEYS]).mean(0)>prior)==y
        def ba(a0,s):
            return float(.5*(a0[s&(y==0)].mean()+a0[s&(y==1)].mean()))
        all0=np.ones(len(t),bool)
        assert abs(ba(base,all0)-ref["base"]["ba"])<1e-12
        cases={"base":base,"mean_long":mean,"oracle_long":np.logical_or.reduce(list(long.values())),
            "oracle_with_twin":np.logical_or.reduce([base,*long.values()]),
            "oracle_both_train_lengths":np.logical_or.reduce([base,*long.values(),*short.values()])}
        return {str(k):{n:ba(v,all0 if k=="all" else year==k) for n,v in cases.items()}
                for k in ["all",*range(2017,2022)]}
if __name__=="__main__":
    print(json.dumps(audit(Path(sys.argv[1])),sort_keys=True,indent=2))
