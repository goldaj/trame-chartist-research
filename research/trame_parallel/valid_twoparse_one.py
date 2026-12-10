"""Audit the incidental single-parse result, without refitting."""
import json,sys
import numpy as np
from pathlib import Path
from research.token_grammar import triscope as tr
def main(data,meta):
    d=np.load(data)
    yr=d["t"].astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(yr)==1826 and len(np.unique(d["t"]))==1826
    base=d["base"]>d["prior"]
    y=d["y"]
    assert np.array_equal(d["base"],d["cross"]) and set(yr)==set(range(2017,2022))
    ans={}
    months,inv=np.unique(tr.month(d["t"]),return_inverse=True)
    draws=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
    def boot(k):
        rows=tr.confusion(y,d[k],d["prior"])
        blocks=np.array([rows[inv==i].sum(0) for i in range(len(months))])
        return tr.ba(blocks[draws].sum(1))
    stats=json.loads(Path(meta).read_text())["pooled"]["paired_month"]
    for k in ("one_long","one_short"):
        cmp=d[k]>d["prior"];scores={}
        for year in sorted(set(yr)):
            ii=yr==year
            bb=base[ii]==y[ii];cc=cmp[ii]==y[ii];yy=y[ii]
            delta=.5*((cc[yy].mean()-bb[yy].mean())+(cc[~yy].mean()-bb[~yy].mean()))
            scores[str(year)]=dict(delta=float(delta),repairs=int((cc&~bb).sum()),losses=int((~cc&bb).sum()))
        s=stats["cross-"+k]
        z=boot(k)-boot("base")
        ci=[-v for v in s["ci95"][::-1]]
        assert np.allclose(ci,np.quantile(z,[.025,.975]))
        ans[k]=dict(annual=scores,delta=-s["delta"],ci95=ci,lower_corrected=float(np.quantile(z,.05/8)))
    print(json.dumps(ans,indent=2,sort_keys=True))
if __name__=="__main__":main(*sys.argv[1:])
