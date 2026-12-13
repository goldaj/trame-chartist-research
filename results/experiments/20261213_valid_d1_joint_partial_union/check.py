import hashlib,json,runpy,math,sys
from pathlib import Path
import numpy as np
x=Path(sys.argv[1])
assert hashlib.sha256(x.read_bytes()).hexdigest()==sys.argv[2]
r=runpy.run_path(str(x))
P,E,d,w,when=(r[k] for k in ('P','E','d','w','when'))
assert len(d)==1826 and when.max()<1640995200 and P.sum()==38 and E.sum()==150
only_p=P&~E;only_e=E&~P;both=P&E
errors={k:int((m&~d).sum()) for k,m in [('real_only',only_p),('permuted_only',only_e),('overlap',both)]}
assert errors['real_only']==9 and errors['overlap']==4
U=P|E; score=sum(w*(d|U));err=sum(errors.values())
assert err==int((~d&U).sum())
print(json.dumps(dict(union=int(U.sum()),errors=errors,oracle=score,min_additional=math.ceil(max(0,.60-score)/w.max())),sort_keys=True))
