"""VALID: two nominal anchor controls, frozen without refit."""
import sys,json
import numpy as np
from research.token_grammar.wickchoir import summary
def one(folder,n,key):
    with np.load(f"experiments-local/{folder}/{sys.argv[1]}/private_predictions.npz",allow_pickle=False) as z:
        t,y,p=[z[k] for k in ("t","y","prior")]
        assert len(t)==n and np.max(t)<1640995200
        yy=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
        assert set(yy)==set(range(2017,2022))
        pred=dict(base=z["base"],cross=z[key+"_long"],short=z[key+"_short"],early=z[key+"_early"],conflict=z["cross"])
        def one(mask):return summary(t[mask],y[mask],p[mask],{k:v[mask] for k,v in pred.items()})
        return dict(full=one(np.ones(len(t),bool)),minus={i:one(yy!=i) for i in range(2017,2022)})
print(json.dumps(dict(H1=one("anchor_conflict_h1_1138",43800,"lag"),D1=one("anchor_conflict_d1_1038",1826,"equal")),sort_keys=True,indent=2))
