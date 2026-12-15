import sys,hashlib
from pathlib import Path
import numpy as np,json
s=Path(sys.argv.pop(1)).read_bytes()
assert hashlib.sha256(s).hexdigest()=="29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6"
z={}
exec(compile(s.decode().split('\ndef parse(',1)[0],"pinned_m5_reader","exec"),z)
b,pins=z['read']()
t=np.array(sorted(b));H=3600
ends=t[t%H==0]
def blocks(yr):
    start=np.datetime64(str(yr),'s').astype(int);stop=np.datetime64(str(yr+1),'s').astype(int)
    a=[int(x) for x in ends if start<x<=stop]
    F=[range(x-11*300,x+1,300) for x in a]
    R=np.array([[b[h] for h in y] for y in F if all(h in b for h in y)])
    assert np.isfinite(R).all() and R.shape[1]==12
    return R
U=blocks(2019);TH=np.quantile(abs(U),[.95,.99,.999,1])
O=dict(sources=pins,n_train=len(U),threshold=TH.tolist(),years={})
for yr in (2020,2021):
    P=blocks(yr);X=np.c_[np.zeros(len(P)),np.cumsum(P,axis=1)]
    H0=X.argmax(1);L0=X.argmin(1)
    out={}
    for k in (6,8,10):
        A=X[:,:k+1];pos=X[:,k];h=A.argmax(1);l=A.argmin(1)
        stable=(h==H0)&(l==L0)
        row=dict(naive=int(sum(stable)),arms=[])
        for T in TH:
            m=(A.max(1)-pos)>(12-k)*T
            n=(pos-A.min(1))>(12-k)*T
            q=m&n
            fail=(abs(P[:,k:])>T).any(1)
            assert not np.any(~fail&((m&(h!=H0))|(n&(l!=L0))))
            row['arms'].append(dict(high=int(m.sum()),low=int(n.sum()),pair=int(q.sum()),
                wrong_high=int(sum(m&(h!=H0))),wrong_low=int(sum(n&(l!=L0))),
                wrong_pair=int(sum(q&~stable)),breach=int(fail.sum()),pair_breach=int(sum(q&fail))))
        out[k]=row
    O['years'][yr]=dict(n=len(P),rows=out)
print(json.dumps(O,indent=2))
