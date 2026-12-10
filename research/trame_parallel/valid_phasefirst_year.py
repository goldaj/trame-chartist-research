"""Decompose a frozen daily directional comparison by UTC year."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json,sys
def run(path):
    x=np.load(path);t=x['t'];y=x['y'].astype(bool);p=x['prior']
    assert len(t)==1826 and (np.diff(t)==86400).all()
    years=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
    assert (years.min(),years.max())==(2017,2021)
    b=x['base']>p;weights=.5/np.where(y,y.sum(),(~y).sum());out={}
    for k in ('first_long','first_short'):
        a=x[k]>p
        z=(a==y).astype(int)-(b==y).astype(int)
        out[k]={}
        for yr in np.unique(years):
            m=years==yr
            out[k][int(yr)]=dict(n=int(m.sum()),changed=int((z[m]!=0).sum()),won=int((z[m]>0).sum()),lost=int((z[m]<0).sum()),local_delta=float(.5*(z[m&y].mean()+z[m&~y].mean())),global_contribution=float((z[m]*weights[m]).sum()))
        q=float((z*weights).sum())
        assert np.isclose(q,sum(v['global_contribution'] for v in out[k].values()))
        if k=='first_long':assert np.isclose(q,.0038139474265358464) and (z!=0).sum()==43
    return dict(results=out,d1_aggregate_sha=sha256(Path('experiments-local/coupephasefour_d1_918/a/metrics.json').read_bytes()).hexdigest())
if __name__=='__main__':print(json.dumps(run(sys.argv[1]),sort_keys=True,indent=2))
