"""Audit change in two frozen paired D1 runs without selecting another rule."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.token_grammar import curvfine_d1_915 as fine
from research.token_grammar import ternarycurv_d1_914 as coarse
from research.trame_parallel.valid_midnight_marker import check_midnight
def run():
    check_midnight(1577836800)
    x=np.load('experiments-local/curvfine_d1_915/a/private_predictions.npz')
    z=np.load('experiments-local/ternarycurv_d1_914/a/private_predictions.npz')
    for k in ('t','y','prior','base'):np.testing.assert_equal(x[k],z[k])
    tr=fine.tr;t=x['t'];assert len(t)==1826 and t.max()<tr.END
    f=Path('input');assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,h=fine.read('H1',f,tr.H1);end=t-2*tr.DAY
    aa,ok=fine.words(ts,h,end);bb,ok2=coarse.words(ts,h,end);assert ok.all() and ok2.all()
    m=fine.cuts(aa)[:,0]!=coarse.cuts(bb)[:,0]
    y=x['y'].astype(bool);p=x['cross']>x['prior'];q=z['cross']>x['prior']
    out={}
    for name,b in (('changed',m),('same',~m),('all',m|~m)):
        gained=b&(p==y)&(q!=y);lost=b&(p!=y)&(q==y)
        budget=(gained.astype(int)-lost.astype(int))*.5/np.where(y,y.sum(),(~y).sum())
        out[name]=dict(rows=int(b.sum()),directions_changed=int((b&(p!=q)).sum()),corrected=int(gained.sum()),lost=int(lost.sum()),balanced_delta=float(budget.sum()))
    assert np.isclose(out['all']['balanced_delta'],out['changed']['balanced_delta']+out['same']['balanced_delta'])
    assert np.isclose(out['all']['balanced_delta'],.0005086469989826758) and out['all']['rows']==1826
    return dict(groups=out,source=tr.SOURCE)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
