from pathlib import Path
import json,numpy as np,sys
from hashlib import sha256
from implementation_link import inspect
from static_threshold_wiring import run
from collections import defaultdict
root,manifest,manual,out=map(Path,sys.argv[1:])
assert sha256(manifest.read_bytes()).hexdigest()=="872f6e8dc634bf26e3ef6e6a770524109b8059d4f73fedc3c414a9cb666a441e"
R,M=(json.loads(p.read_bytes()) for p in (manifest,manual))
L=inspect(root,R); S={}
for h,stem in (("H","exotic"),("D","daily")):
    groups=defaultdict(list)
    for row in R[h]["candidates"]:
        i=row["id"]; f=root/f"{stem}{i:02d}"/"a/private_predictions.npz"
        assert sha256(f.read_bytes()).hexdigest()==row["sha256"]
        with np.load(f) as z:
            fields=tuple(sorted(k for k in z.files if "prior" in k.lower()))
        groups[fields].append(i)
    S[h]={"signatures":[{"fields":list(k),"ids":v} for k,v in groups.items()]}
assert sum(len(s["ids"]) for h in S for s in S[h]["signatures"] if s["fields"]==["prior"])==511
A=run(root,L,S,M)
N={h:A[h]["mapping"]|M[h] for h in ("H","D")}
assert [len(N[h]) for h in ("H","D")]==[257,234]
out.write_text(json.dumps(N,indent=2,sort_keys=True)+"\n")
print({h:len(v) for h,v in N.items()})
