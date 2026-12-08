"""H1-726: a strictly lagged intercept correction for archived CUT."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import summary
PROTOCOL="3524eb5b420eec654df49b1dd7f7b0a8ec521487"
def lags(t,x,older):
    n=168;right=t-(2+older)*tr.H1;left=right-167*tr.H1
    i=np.searchsorted(t,left);j=np.searchsorted(t,right)
    cs=np.r_[0.,np.cumsum(x)]
    ok=(t[np.minimum(j,len(t)-1)]==right)&(t[np.minimum(i,len(t)-1)]==left)&(j-i==167)
    g=np.zeros(len(t));g[ok]=(cs[j[ok]+1]-cs[i[ok]])/n
    return g,ok
def check():
    t=np.arange(360)*tr.H1;x=np.ones(len(t));a,ok=lags(t,x,0)
    assert ok[169:].all() and not ok[:169].any()
    assert np.all(a[ok]==1.)
    z=x.copy();z[200:]=50
    np.testing.assert_equal(lags(t,z,0)[0][:202],a[:202])
    q=t.copy();q[1:]+=tr.H1
    assert not lags(q,x,0)[1][169]
def run(out):
    check();d,ref=tr.hourly(Path("."),54);t,y,p,q=(d[k] for k in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END and np.all(np.diff(t)>0)
    a,aa=lags(t,y-q,0);b,bb=lags(t,y-q,168);c,cc=lags(t,q-p,0);ok=aa&bb&cc
    pred={k:np.clip(q+.25*np.where(ok,z,0.),0,1) for k,z in dict(cross=a,old=b,unsupervised=-c).items()}
    assert all(np.array_equal(w[~ok],q[~ok]) for w in pred.values())
    pred["base"]=q
    m=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      reference_sha256=ref,coverage=int(ok.sum()),corrections_rms={k:float(np.square(v-q).mean()**.5) for k,v in pred.items()},
      repairs_harms={k:[int(np.sum(((w>p)==y)&((q>p)!=y))),int(np.sum(((w>p)!=y)&((q>p)==y)))] for k,w in pred.items()},
      pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(m,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=ok,**pred)
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
