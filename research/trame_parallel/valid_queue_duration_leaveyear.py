"""VALID: leave-year sensitivity for the fixed, nominal daily duration uplift."""
import sys,json
import numpy as np
from research.token_grammar.wickchoir import summary
def main(which):
    with np.load(f"experiments-local/queue_dispersion_d1_1037/{which}/private_predictions.npz",allow_pickle=False) as z:
        t,y,p=[z[k] for k in ("t","y","prior")]
        assert len(t)==1826 and np.max(t)<1640995200
        yy=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
        assert set(yy)==set(range(2017,2022))
        pred=dict(base=z["base"],cross=z["duration_long"],short=z["duration_short"],early=z["duration_early"],dispersion=z["cross"])
        def one(mask):return summary(t[mask],y[mask],p[mask],{k:v[mask] for k,v in pred.items()})
        print(json.dumps(dict(full=one(np.ones(len(t),bool)),minus={i:one(yy!=i) for i in range(2017,2022)}),sort_keys=True,indent=2))
if __name__=="__main__":main(sys.argv[1])
