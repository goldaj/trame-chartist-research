"""Retrospective audit of the GCD-only witness, with no fitting."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
def run(path):
    with np.load(path,allow_pickle=False) as x:
        t,y,p,q=[x[k] for k in ("t","y","prior","base")]
        assert len(t)==43800 and t.max()<tr.END
        h,_=tr.hourly(Path("."),54)
        for k,a in (("t",t),("y",y),("prior",p),("cut",q)):np.testing.assert_equal(a,h[k])
        year=t.astype("datetime64[s]").astype("datetime64[Y]").astype(str)
        out={}
        for k in ("long","short"):
            a=x["alt_"+k];b=x["simple_"+k];z=dict(base=q,cross=a,marginal=b)
            res=summary(t,y,p,z)
            yr={}
            for v in np.unique(year):
                s=year==v
                oy={key:float(tr.ba(tr.confusion(y[s],pred[s],p[s]).sum(0))) for key,pred in z.items()}
                yr[v]=oy
            out[k]=dict(pooled=res,years=yr)
    return dict(arms=out,sha256=sha256(path.read_bytes()).hexdigest())
if __name__=="__main__":print(json.dumps(run(Path(sys.argv[1])),sort_keys=True,indent=2))
