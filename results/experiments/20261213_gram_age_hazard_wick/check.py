from pathlib import Path
from hashlib import sha256
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickveto_d1 import state,gather
from research.token_grammar.wickchoir import read
PIN="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
def cut(x,q):
    hits=x>q
    return np.where(hits.any(1),hits.argmax(1),3)
def fit(x):
    thresholds=[]
    for j,p in enumerate((.75,2/3,.5)):
        q=np.quantile(x[:,j],p,method="linear")
        thresholds.append(float(q))
        x=x[x[:,j]<=q]
    return thresholds
def feature(h,t):
    b,w,_=state(h)
    assert h.shape[1]==24
    return -(b*w)[:,5:8]
def hist(x):
    return np.bincount(x,minlength=4)
ht,h=read("H1",Path("input"),tr.H1);i=np.searchsorted(ht,tr.END);ht,h=ht[:i],h[:i]
assert sha256(ht.astype("<i8").tobytes()+h.astype("<f8").tobytes()).hexdigest()==PIN
start=int(np.datetime64("2014-01-01","s").astype(int))
t=np.arange(start,tr.END,tr.DAY)
end=t-tr.H1
assert end.max()<tr.END and t.max()<tr.END
p,a=gather(ht,h,end); z,b=gather(ht,h,end-7*tr.DAY)
mask=a&b; t=t[mask]
x=feature(p[mask],t); w=feature(z[mask],t)
y=t.astype("datetime64[s]").astype("datetime64[Y]").astype(int)+1970
assert np.sum(y<2017)>90
q=fit(x[y<2017]); P=cut(x,q); F=cut(x,[q[0]]*3); W=cut(w,q)
for j in range(3):
    v=x.copy(); v[:,j+1:]=1e20
    assert np.array_equal(cut(v,q)[P<=j],P[P<=j])
m=hist(P[y<2017]); prior=m/m.sum()
print("train",m.tolist(),q)
for y1 in range(2017,2022):
    k=y==y1; a=hist(P[k]);f=hist(F[k]);w=hist(W[k])
    assert np.sum(k)>0
    tv=lambda a:float(np.abs(a/a.sum()-.25).sum()/2)
    print(y1,k.sum(),a.tolist(),f.tolist(),w.tolist(),*[round(v,5) for v in (tv(a),tv(f),float((P[k]!=W[k]).mean()),1-a@prior/a.sum())])
