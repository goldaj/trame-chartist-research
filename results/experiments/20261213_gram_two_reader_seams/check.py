from pathlib import Path
from hashlib import sha256
import json
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
EPS=1e-12
def sign(x):return np.where(abs(x)>EPS,np.sign(x),0).astype(np.int8)
def part(op,cl):
    g=np.log(op/cl[:,:-1]).reshape(-1,12,5)
    b=np.log(cl[:,1:]/op).reshape(-1,12,5).sum(-1)
    in0=g[:,:,0]; in1=g[:,:,1:].sum(-1)
    v=np.log(cl[:,5::5]/cl[:,:-1:5])
    return b,in0,in1,v
o=np.array([[101.]*60]); cl=np.array([[100.]+[102.]*60]); r=part(o,cl)
assert np.allclose(sum(r[:3]),r[3],rtol=0,atol=EPS)
assert sign(r[0])[0,1]==1 and sign(r[3])[0,1]==0
p=Path('exotic54/private_predictions.npz')
assert sha256(p.read_bytes()).hexdigest()=='ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546'
with np.load(p) as n: t=n['t']
assert len(t)==43800 and t.max()<tr.END
folder=Path('input'); tr.validate_minute_sources(folder,Path('input-manifest.json'))
ht,hx=read('M1',folder,60)
times=(t-tr.H1-120)[:,None]-60*np.arange(60,-1,-1)
i=np.searchsorted(ht,times)
assert np.array_equal(ht[i],times)
b,g0,g1,v=part(hx[i[:,1:],0],hx[i,3])
e=b+g0+g1-v
assert abs(e).max()<EPS
A,Z=sign(b),sign(v)
O=A*Z<0
B=sign(b+g0); C=sign(b+g1)
f=B[O]==Z[O]; k=C[O]==Z[O]
stats=dict(total=int(b.size),conflict=int(O.sum()),only_entry=int((f&~k).sum()),
  only_internal=int((k&~f).sum()),either=int((k&f).sum()),neither=int((~(f|k)).sum()),
  near_zero_A=int((A==0).sum()),near_zero_B=int((Z==0).sum()),
  max_error=float(np.max(abs(e))),n_o_same=float(np.mean(abs(g0[O])>EPS)),
  n_i_same=float(np.mean(abs(g1[O])>EPS)))
print(json.dumps(stats,sort_keys=True))
