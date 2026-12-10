"""Sensitivity of the fixed time-aware curvature frontier to price rounding."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.token_grammar import ternarycurv_h1_1002 as e
from research.trame_parallel.valid_midnight_marker import check_midnight
SCALES=(.1,1,5,10,20)
def audit(t,h,end):
    tr=e.tr
    grid=end[:,None]-tr.H1*np.arange(e.W-1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=h[ix,3]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all(1)&(p>0).all(1)
    returns=np.diff(np.log(p[ok]),axis=1)*10000
    r={s:e.cuts(np.rint(returns/s).astype(int)) for s in SCALES}
    np.testing.assert_array_equal(e.cuts(e.words(t,h,end)[0]),r[10])
    out={}
    for s,(a,b,_) in ((s,q.T) for s,q in r.items()):
        ref=r[.1][:,0];d=r[10][:,0]
        out[s]=dict(closes=int((a>0).sum()),different_from_fine=int((a!=ref).sum()),different_from_10bp=int((a!=d).sum()),retimed=int((a!=b).sum()),lost_vs_fine=int(((a==0)&(ref>0)).sum()))
    return dict(n=len(end),ok=int(ok.sum()),bands=out)
def run():
    check_midnight(1577836800);e.check();tr=e.tr
    root=Path('input');assert sha256(tr.files(root,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
    t,h=e.read('H1',root,tr.H1);a,_=tr.hourly(Path('.'),54);b,_=tr.daily_record(Path('.'),38)
    assert max(a['t'].max(),b['t'].max())<tr.END
    return dict(h1=audit(t,h,a['t']-3*tr.H1),d1=audit(t,h,b['t']-2*tr.DAY),h1_sha256=tr.SOURCE)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2))
