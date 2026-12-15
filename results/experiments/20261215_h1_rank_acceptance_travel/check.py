import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6'
s=raw.decode()
i=s.index('def parse(');j=s.index("\na=a[a.index",i)
s=s[:i]+"""
def prefix(x):
    y=np.cumsum(x);v=np.sign(y)*(np.abs(y)>=.0012)
    a=np.flatnonzero(v)
    if not len(a):return [0,0,0]
    f=v[a[0]]
    b=np.flatnonzero(v[a[0]+1:]==-f)+a[0]+1
    return [f,(a[0]+1)/12,int(len(b)>0 and np.any(v[b[0]+1:]==f))]
q=np.r_[.003,-.006,.006,np.zeros(9)]
assert prefix(q)==[1,1/12,1] and prefix(np.r_[q[0],np.roll(q[1:-1],-1),q[-1]])!=prefix(q)
def token(t,b):
    keys=list(range(t-H-35*300,t-H+1,300))
    assert len(keys)==36 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j] for j in keys]);P=np.array([prefix(z) for z in r.reshape(3,12)])
    Q=np.array([prefix(np.r_[z[0],np.roll(z[1:-1],1),z[-1]]) for z in r.reshape(3,12)])
    return np.r_[r.sum(),r[-12:].sum(),np.abs(r).sum(),np.sign(r).sum(),P[:,:2].ravel(),P.ravel(),Q.ravel(),np.any(P!=Q)]
z={k*300:((-1)**k)*.01 for k in range(1,37)};t0=36*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:-100}))
assert token(t0,{k:v for k,v in z.items() if k!=36*300}) is None
"""+s[j:]
s=s.replace("np.zeros(17)","np.zeros(29)").replace("('lifo',range(4,8)),('fifo',range(8,12)),('matched',range(12,16))","('prefix',range(4,10)),('confirmation',range(10,19)),('matched',range(19,28))").replace("X[:,16]","X[:,28]").replace("('lifo',","('prefix',")
exec(compile(s,str(src),'exec'))
