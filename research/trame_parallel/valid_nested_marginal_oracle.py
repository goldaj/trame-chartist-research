"""Paired marginal repairs from typed nesting on both horizons."""
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar.triscope import END
def run(path,horizon):
    d=np.load(path);t,y,p,q=[d[k] for k in ("t","y","prior","base")]
    assert len(t)==(43800 if horizon=='H1' else 1826) and t.max()<END
    arms=("cross","histogram_long","duration_long","no_type_check_long")
    pred=np.stack([d[k]>p for k in arms]);ref=q>p;wrong=ref!=y
    w=np.where(y,.5/y.sum(),.5/(~y).sum())
    changes=pred!=ref;repairs=changes&wrong
    desc=lambda z:[int((z&~y).sum()),int((z&y).sum())]
    baseline=w[~wrong].sum();combo=repairs.any(0)
    assert np.allclose(w.sum(),1)
    summary={}
    for k,i in zip(arms,range(len(arms))):
        exclusive=repairs[i]&~np.any(np.delete(repairs,i,axis=0),axis=0)
        summary[k]=dict(changes=desc(changes[i]),repairs=desc(repairs[i]),new_errors=desc(changes[i]&~wrong),exclusive_repairs=desc(exclusive))
    delta=w[combo].sum()
    return dict(n=len(t),baseline=float(baseline),arms=summary,oracle=float(baseline+delta),
                all_repairs=desc(combo),all_changes=desc(changes.any(0)),
                type_additional_repairs_vs_duration=desc(repairs[0]&~repairs[2]),type_lost_repairs_vs_duration=desc(repairs[2]&~repairs[0]),type_changed_vs_duration=desc(pred[0]!=pred[2]),
                max_necessary=int(np.ceil((.60-baseline)/w.max())),
                prediction_sha256=sha256(Path(path).read_bytes()).hexdigest())
if __name__=="__main__":print(json.dumps(dict(H1=run(sys.argv[1],'H1'),D1=run(sys.argv[2],'D1')),sort_keys=True,indent=2))
