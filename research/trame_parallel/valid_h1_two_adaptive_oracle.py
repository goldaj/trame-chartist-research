"""Report aggregate decision-coverage ceilings; no per-case data leaves the workspace."""
import json,sys,numpy as np
from hashlib import sha256
from pathlib import Path
def run(path_a,path_b):
    a=np.load(path_a,allow_pickle=False);b=np.load(path_b,allow_pickle=False)
    for k in ("t","y","prior","base"):np.testing.assert_array_equal(a[k],b[k])
    y=a["y"].astype(bool); p=a["prior"]; o=a["base"]>p; qa=a["cross"]>p;qb=b["cross"]>p
    assert len(y)==43800 and (a["t"]<1640995200).all()
    z=o==y;ua=qa==y;ub=qb==y
    fa=(~z)&ua; fb=(~z)&ub; win=fa|fb;ma=qa!=o;mb=qb!=o;mu=ma|mb
    ba=lambda good:float(.5*(good[y].mean()+good[~y].mean()))
    by=lambda mask:[int((mask&~y).sum()),int((mask&y).sum())]
    n=by(np.ones(len(y),bool))
    k=dict(cases=len(y),classes=n,baseline=ba(z),oracle_exact=ba(z|win),no_data_sha=sha256(a["t"].tobytes() + p.tobytes()).hexdigest(),
      a_changes=int(ma.sum()),b_changes=int(mb.sum()),a_fixes=int(fa.sum()),b_fixes=int(fb.sum()),
      changes_union=int(mu.sum()),changes_intersection=int((ma&mb).sum()),changes_by_class=by(mu),
      good_union=int(win.sum()),good_intersection=int((fa&fb).sum()),good_by_class=by(win),
      uniform_perfect_budget_ceiling=ba(z)+mu.sum()/(2*min(n)),
      fixed_class_perfect_budget_ceiling=ba(z)+sum(d/(2*m) for d,m in zip(by(mu),n)),
      necessary_maximal_perfect_flips=int(np.ceil((.60-ba(z))*2*min(n))))
    assert k["changes_union"]==1163 and k["good_union"]==552
    print(json.dumps(k,sort_keys=True,indent=2))
if __name__=="__main__":run(sys.argv[1],sys.argv[2])
