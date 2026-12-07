"""Transplant H1-444 confidence/decision accounting to daily forecasts."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.marginledger_h1 import BANDS,check,fitless
from research.token_grammar import marginledger_h1 as shared
PROTOCOL="edf3099158c33b11c8ef8f15e36248388582cfdd"
CANDIDATES=((352,"cross"),(353,"cross"),(353,"cut_mean"),(355,"cross"),(356,"cross"),(358,"cross"))

def run(root):
    check();dt,ref=tr.daily_record(root,38)
    t,y,p,q=(dt[x] for x in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    rows={}
    for i,k in CANDIDATES:
        f=root/f"daily{i}/a/private_predictions.npz"
        with np.load(f) as a:
            for n,v in (("t",t),("y",y),("prior",p),("base",q)):
                np.testing.assert_equal(a[n],v)
            rows[f"{i}:{k}"]=dict(source_sha256=sha256(f.read_bytes()).hexdigest(),
                               **fitless(t,y,p,q,a[k]))
    return dict(cycle="D1-360",analysis_only=True,protocol=PROTOCOL,reference_sha256=ref,
                implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                shared_implementation_sha256=sha256(Path(shared.__file__).read_bytes()).hexdigest(),
                bands=BANDS,candidates=rows)

if __name__=="__main__":
    print(json.dumps(run(Path(".")),indent=2,sort_keys=True))
