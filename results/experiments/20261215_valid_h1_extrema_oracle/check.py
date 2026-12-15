import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
anchor=Path(sys.argv.pop(1))
raw=anchor.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="6fac7eb46fede50a718112f592cdcff4311d2e35a17e8e267a99356e6d1e9dfc"
z={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(raw.decode(),str(anchor),'exec'),z)
R={}
for yr in (2020,2021):
    m=z['years']==yr
    y=z['y'][m]
    p=z['p'][m]
    w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w.sum(),1)
    Q={k:(v[m]>p)==y for k,v in z['arms'].items()}
    core=Q['CUT']|Q['ohlc']; controls=core|Q['halves']|Q['matched']
    R[yr]=dict(n=len(y),core=float(w@core),union=float(w@(controls|Q['dates'])),
        incremental={k:dict(n=int(sum(v&~core)),pp=float(100*(w@(v&~core)))) for k,v in Q.items() if k not in ('CUT','ohlc')},
        exact_exclusive=int(sum(Q['dates']&~controls)),exact_exclusive_pp=float(100*(w@(Q['dates']&~controls))))
print(json.dumps(R,indent=2))
