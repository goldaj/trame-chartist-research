"""Audit decision diversification in ten predeclared daily archives."""
from hashlib import sha256
from itertools import combinations
from pathlib import Path
import json
import numpy as np
from research.token_grammar import triscope as tr
P="cecdfce7d40a484789532da87b527f09200742d9"
IDS=(384,385,388,390,393,394,395,396,398,399)
def jaccard(x,y):
    return int((x&y).sum())/max(1,int((x|y).sum()))
def check():
    a=np.array([0,1,1,0],bool);b=np.array([1,1,0,0],bool)
    assert jaccard(a,b)==1/3 and jaccard(a,a)==1
def run():
    check();d,ref=tr.daily_record(Path("."),38)
    t,y,p,q=(d[k] for k in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    base=(q>p)==y;changes=[];rows={}
    for i in IDS:
        f=Path(f"daily{i}/a/private_predictions.npz")
        with np.load(f) as a:
            for k,v in (("t",t),("y",y),("prior",p),("base",q)):np.testing.assert_equal(a[k],v)
            x=a["cross"]
        w=(x>p)!=(q>p);changes.append(w)
        rows[str(i)]=dict(archive_sha256=sha256(f.read_bytes()).hexdigest(),changed=int(w.sum()),
          repaired=int((w&~base).sum()),harmed=int((w&base).sum()),
          ba=float(tr.ba(tr.confusion(y,x,p).sum(0))))
    a=np.stack(changes)
    union=a.any(0)
    return dict(protocol=P,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      base_ba=float(tr.ba(tr.confusion(y,q,p).sum(0))),reference_sha256=ref,
      n=len(t),cycles=len(IDS),changed_union=int(union.sum()),changed_intersection=int(a.all(0).sum()),
      eligible_repairs=int((union&~base).sum()),eligible_harms=int((union&base).sum()),
      pairwise_change_jaccard_median=float(np.median([jaccard(x,y) for x,y in combinations(a,2)])),
      changed_median=float(np.median(a.sum(1))),higher_than_base=sum(v["ba"]>float(tr.ba(tr.confusion(y,q,p).sum(0))) for v in rows.values()),
      arms=rows)
if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2))
