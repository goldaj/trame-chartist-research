"""Audit the grille fixe RANKVETO, without refitting."""
import json,sys
import numpy as np
from pathlib import Path
from research.token_grammar import triscope as tr
def main(data,meta):
    d=np.load(data)
    yr=d["t"].astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
    assert len(yr)==43800 and len(np.unique(d["t"]))==43800
    base=d["base"]>d["prior"]
    y=d["y"]
    assert set(yr)==set(range(2017,2022))
    ans={}
    months,inv=np.unique(tr.month(d["t"]),return_inverse=True)
    draws=np.random.default_rng(20261207).integers(len(months),size=(2000,len(months)))
    def boot(k):
        rows=tr.confusion(y,d[k],d["prior"])
        blocks=np.array([rows[inv==i].sum(0) for i in range(len(months))])
        return tr.ba(blocks[draws].sum(1))
    stats=json.loads(Path(meta).read_text())["pooled"]["paired_month"]
    for k in ("cross","fixed_long","fixed_short"):
        cmp=d[k]>d["prior"];scores={}
        for year in sorted(set(yr)):
            ii=yr==year
            bb=base[ii]==y[ii];cc=cmp[ii]==y[ii];yy=y[ii]
            delta=.5*((cc[yy].mean()-bb[yy].mean())+(cc[~yy].mean()-bb[~yy].mean()))
            scores[str(year)]=dict(delta=float(delta),repairs=int((cc&~bb).sum()),losses=int((~cc&bb).sum()),brier_delta=float(np.mean((d[k][ii]-yy)**2)-np.mean((d["base"][ii]-yy)**2)))
        z=boot(k)-boot("base")
        ans[k]=dict(annual=scores,delta=float(tr.ba(tr.confusion(y,d[k],d["prior"]).sum(0))-tr.ba(tr.confusion(y,d["base"],d["prior"]).sum(0))),ci95=np.quantile(z,[.025,.975]).tolist(),lower_corrected=float(np.quantile(z,.05/10)))
        if k=="cross":assert np.allclose(ans[k]["ci95"],stats["cross-base"]["ci95"])
    print(json.dumps(ans,indent=2,sort_keys=True))
if __name__=="__main__":main(*sys.argv[1:])
