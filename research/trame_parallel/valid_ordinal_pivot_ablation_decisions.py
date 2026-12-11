"""Distinguish equal decision counts from equal individual decisions."""
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.token_grammar.triscope import END
def run(path):
    d=np.load(path);t,y,p,q=[d[k] for k in ("t","y","prior","base")]
    assert len(t) in (43800,1826) and t.max()<END
    arms=("cross","histogram_long","duration_long","lengths_long","fixed_long")
    pred={k:d[k]>p for k in arms};ref=q>p
    def row(a,b):
        x,z=pred[a],pred[b];a0,a1=d[a],d[b]
        return dict(decisions=int((x!=z).sum()),a_only_repairs=int(((x==y)&(z!=y)&(ref!=y)).sum()),
            b_only_repairs=int(((z==y)&(x!=y)&(ref!=y)).sum()),mean_score_change=float(np.abs(a0-a1).mean()),
            allowed_probs_equal=bool(np.array_equal(a0,a1)),sig_changed=int(((x!=ref)!=(z!=ref)).sum()))
    result={a+"__"+b:row(a,b) for i,a in enumerate(arms) for b in arms[i+1:]}
    return dict(n=len(t),pair=result,counts_vs_reference={k:int((v!=ref).sum()) for k,v in pred.items()},
                prediction_sha256=sha256(Path(path).read_bytes()).hexdigest())
if __name__=="__main__":print(json.dumps(dict(H1=run(sys.argv[1]),D1=run(sys.argv[2])),sort_keys=True,indent=2))
