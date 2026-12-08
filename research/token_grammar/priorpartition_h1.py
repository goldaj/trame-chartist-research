"""H1-724: decompose out-of-fold Brier gain without retuning."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
PROTOCOL="14c2a2676c387e87e7e90548b9bf0f8b83ca6d1f"
OOF="3503b24d8cf317747c573d68e1611e99f043141a62ab2131df1ddf0f4af2c55e"
def stats(t,y,p,q):
    mm=tr.month(t);z=q-p;r=y-p
    N=len(t);offset=within=0.
    for m in np.unique(mm):
        i=mm==m;v=z[i];w=r[i]
        offset+=2*len(v)*v.mean()*w.mean()/N
        within+=2*((v-v.mean())*(w-w.mean())).sum()/N
    power=float(np.square(z).mean());brier=np.square(q-y).mean();gain=np.square(p-y).mean()-brier
    np.testing.assert_allclose(offset+within-power,gain,atol=1e-14)
    clipped=np.clip(q,1e-6,1-1e-6)
    return dict(n=N,ba=float(tr.ba(tr.confusion(y,q,p).sum(0))),brier=float(brier),
        log_loss=float(-np.mean(y*np.log(clipped)+(1-y)*np.log1p(-clipped))),
        gain=float(gain),drift_alignment=float(offset),within_month_covariation=float(within),
        squared_adjustment=power,prior_mean=float(p.mean()),outcome_mean=float(y.mean()))
def check():
    t=np.arange(4)*3600;p=np.full(4,.25);y=np.array([0,1,1,0])
    a=stats(t,y,p,p+.1);assert abs(a["within_month_covariation"])<1e-14 and a["drift_alignment"]>0
    b=stats(t,y,p,p+.1*(2*y-1))
    assert abs(b["drift_alignment"])<1e-14 and b["within_month_covariation"]>0
def run(out):
    check();p=Path("exotic719/a/private_predictions.npz");assert sha256(p.read_bytes()).hexdigest()==OOF
    with np.load(p,allow_pickle=False) as a:
        t,y,prior=(a[k] for k in ("t_train","y_train","prior_train"));v={k:a[k] for k in ("block","equal","prior_only","ranks","typed","volume")}
    assert len(t)==34320 and np.all(np.diff(t)>0) and t.max()<int(np.datetime64("2017-01-01","s").astype("int64"))
    years=t.astype("datetime64[s]").astype("datetime64[Y]")
    grouped={str(a):{k:stats(t[i],y[i],prior[i],q[i]) for k,q in v.items()} for a in np.unique(years) for i in [years==a]}
    r=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),archive=OOF,
      pooled={k:stats(t,y,prior,q) for k,q in v.items()},years=grouped)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(r,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    import sys
    run(Path(sys.argv[1]))
