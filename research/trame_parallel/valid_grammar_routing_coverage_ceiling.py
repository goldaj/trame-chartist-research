"""Historical routing ceilings; does not fit a router or read the reserve."""
import json
from pathlib import Path
import numpy as np
H=["experiments-local/pareto_chronology_gap_h1_1185","experiments-local/periodic_landing_collision_h1_1186","experiments-local/bounded_normal_form_split_h1_1187","experiments-local/single_vertex_bypass_h1_1188","experiments-local/latent_period_joint_conflict_h1_1189","experiments-local/local_equal_cost_parse_h1_1190","experiments-local/automaton_reset_orientation_h1_1191","experiments-local/transient_gain_under_stability_h1_1192","experiments-local/checker_balance_domino_failure_h1_1193"]
D=["experiments-local/pareto_chronology_gap_d1_1085","experiments-local/periodic_landing_collision_d1_1086","experiments-local/bounded_normal_form_split_d1_1087","experiments-local/single_vertex_bypass_d1_1088","experiments-local/latent_period_joint_conflict_d1_1089","experiments-local/local_equal_cost_parse_d1_1090","experiments-local/automaton_reset_orientation_d1_1091","experiments-local/transient_gain_under_stability_d1_1092","experiments-local/checker_balance_domino_failure_d1_1093"]
F=("cross","duration_long","wick_long","route_front")
def inspect_union(arms,base,y,w):
    changes=np.logical_or.reduce([v!=base for v in arms])
    repaired=changes&(base!=y)
    spoiled=changes&(base==y)
    b=float(w[base==y].sum());R=float(w[repaired].sum());C=float(w[changes].sum())
    return dict(arms=len(arms),n_different=int(changes.sum()),n_repairable=int(repaired.sum()),
     n_exposed_correct=int(spoiled.sum()),base=b,oracle=b+R,coverage=C,repair_mass=R,
     exposure=float(w[spoiled].sum()),repair_share_of_disagreement=R/C if C else None,
     min_share_capture_to_60=(.6-b)/R if R else None,coverage_bound=b+C,
     needed_repair_fraction_at_10_percent=.5+(.6-b)/.2)
def run(paths,N):
    x0=np.load(Path(paths[0])/"a/private_predictions.npz")
    t,y,p,b=(x0[k] for k in ("t","y","prior","base"))
    assert len(t)==N and t.max()<1640995200 and np.all(np.diff(t)>0)
    y=y.astype(bool);base=b>p
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    main=[];expanded=[]
    for path in paths:
        x=np.load(Path(path)/"a/private_predictions.npz");v=np.load(Path(path)/"b/private_predictions.npz")
        for k,r in zip(("t","y","prior","base"),(t,y,p,b)):
            np.testing.assert_equal(x[k],r);np.testing.assert_equal(v[k],r)
        for k in F:
            np.testing.assert_equal(x[k],v[k]);z=x[k]>p
            expanded.append(z)
            if k=="cross":main.append(z)
            flip=z!=base
            direct=w[z==y].sum()-w[base==y].sum()
            np.testing.assert_allclose(direct,w[flip&(z==y)].sum()-w[flip&(z!=y)].sum(),atol=1e-12)
    return dict(n=N,main=inspect_union(main,base,y,w),expanded=inspect_union(expanded,base,y,w))
if __name__=="__main__":
 print(json.dumps(dict(H1=run(H,43800),D1=run(D,1826),fit=False),indent=2,sort_keys=True))
