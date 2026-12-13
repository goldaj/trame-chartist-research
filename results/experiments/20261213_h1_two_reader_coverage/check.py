from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
TOL=1e-12
def signs(v):return np.where(abs(v)>TOL,np.sign(v),0).astype(np.int8)
def classify(x,mask):
    # Rows correspond to 61 minute endings, including the previous closing endpoint.
    assert x.shape[1]==61
    body=np.log(x[:,1:,3]/x[:,1:,0]).reshape(-1,12,5)
    a=signs(body.sum(-1)); ka=mask[:,1:].reshape(-1,12,5).all(-1)
    cl=x[:,::5,3]; b=signs(np.log(cl[:,1:]/cl[:,:-1])); kb=mask[:,::5][:,1:]&mask[:,::5][:,:-1]
    wait=ka&kb
    short=(ka&(a==0))|(kb&(b==0))
    val=a*b
    out=np.where(wait,val,np.where(short,0,9))
    return a,b,ka,kb,out
def stats(a,b,ka,kb,out):
    wait=ka&kb
    known=(out!=9)
    repeats=known[:,1:]&known[:,:-1]&(out[:,1:]==out[:,:-1])
    safe=known&~wait
    return dict(blocks=a.size,origins=len(a),a_missing=int((~ka).sum()),b_missing=int((~kb).sum()),
      both=int(wait.sum()),known=int(known.sum()),opposed=int((wait&(a*b<0)).sum()),
      added_origins=int(safe.any(1).sum()),added_zero_a=int((safe&ka&(a==0)).sum()),
      added_zero_b=int((safe&kb&(b==0)).sum()),repeated_neighbors=int(repeats.sum()))
p=Path('exotic54/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(p) as z: t=z['t']
assert len(t)==43800 and t.max()<tr.END
folder=Path('input'); tr.validate_minute_sources(folder,Path('input-manifest.json'))
ht,hx=read('M1',folder,60)
safe_end=t-tr.H1-120
want=safe_end[:,None]-60*np.arange(60,-1,-1)
assert np.all(want[:,-1]+120==t-tr.H1)
assert want.max()<tr.END
i=np.minimum(np.searchsorted(ht,want),len(ht)-1)
x=hx[i]; valid=ht[i]==want
assert np.all(x[valid,:4]>0)
# Missing rows contain a dummy positive numerical value, never admitted to a leg.
x[~valid]=1
full=classify(x,valid)
sel=(np.arange(len(t))%16==0)&valid.all(1)
xm=x[sel].copy(); injured=valid[sel].copy(); injured[:,3::5]=False
inj=classify(xm,injured)
truth=full[-1][sel]
assert np.all(truth!=9) and np.all(inj[-1][inj[-1]!=9]==truth[inj[-1]!=9])
assert np.array_equal(inj[1],full[1][sel])
print(json.dumps(dict(real=stats(*full),injected=stats(*inj)),sort_keys=True))
