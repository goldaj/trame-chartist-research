from itertools import product
from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar.phaseconsensus_h1_940 import make_tokens

def audit(alphabet,n):
    x=np.array(list(product(alphabet,repeat=n)),dtype=np.int8)
    d=np.rint(make_tokens(x)["event"][:,1]*12).astype(int)
    eligible=(d==0)|(d==n)
    buckets={}
    for s,k in zip(x[eligible],d[eligible]):
        buckets.setdefault(tuple(s[-5:]),set()).add(int(k))
    return dict(n=len(x),eligible=int(eligible.sum()),at_n=int((d==n).sum()),buckets=len(buckets),
                conflict_buckets=sum(len(u)==2 for u in buckets.values()))
out={"binary":{k:audit((-1,1),k) for k in range(5,13)},
     "ternary":{k:audit((-1,0,1),k) for k in (8,9)},
     "published_fit":False,
     "protocol_sha256":sha256(Path(__file__).with_name("PROTOCOL.md").read_bytes()).hexdigest()}
print(json.dumps(out,indent=2,sort_keys=True))
