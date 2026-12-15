import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
a=raw.decode()
a=a.replace('if min(o,cl,v,n)>0: book[t]=(np.log(cl/o),v,n)','ag=float(q[10]);assert 0<=ag<=v+1.e-6\n                    if min(o,cl,v,n)>0: book[t]=(np.log(cl/o),2*ag/v-1)')
assert 'ag=float(q[10])' in a
exec(compile(a.split('\ndef token(',1)[0],str(src),'exec'))
def first(x):
    z=np.cumsum(x);i=np.flatnonzero(abs(z)>=2)
    return (int(i[0]+1),int(np.sign(z[i[0]]))) if len(i) else (0,0)
def pair(a,b):
    if not(a[0] and b[0]):return [0,0,0]
    return [(b[0]-a[0])/6,a[1]*b[1],1]
x=np.array([2.4,0.,0.,0.,0.,0.]);xr=np.roll(x,2)
assert np.isclose(x.sum(),xr.sum()) and pair(first(x),first(x))!=pair(first(x),first(xr))
def token(t,b):
    keys=list(range(t-48*H,t,H))
    assert len(keys)==48 and keys[-1]==t-H
    if not all(q in b for q in keys):return None
    r,f=np.array([b[q] for q in keys]).T
    p=np.clip(r[24:]/max(1e-8,np.median(abs(r[:24]))),-8,8).reshape(4,6)
    a=np.clip(f[24:]/max(1e-8,np.median(abs(f[:24]))),-8,8).reshape(4,6)
    L=[first(v) for v in p];M=[first(v) for v in a];N=[first(np.roll(v,2)) for v in a]
    marks=np.r_[[[i/6,d] for i,d in L],[[i/6,d] for i,d in M]].ravel()
    return np.r_[p.sum(1),a.sum(1),marks,np.array([pair(x,y) for x,y in zip(L,M)]).ravel(),np.array([pair(x,y) for x,y in zip(L,N)]).ravel()]
z={k*H:(.002,float(k%8-4)/8) for k in range(1,49)}
np.testing.assert_equal(token(49*H,z),token(49*H,{**z,49*H:(2,1)}))
assert token(49*H,{k:v for k,v in z.items() if k!=48*H}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(48)').replace("('returns',[]),('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('sums',range(8)),('marks',range(24)),('joint',range(36)),('matched',[*range(24),*range(36,48)])").replace('Z=X[:,[*range(4),*i]]','Z=X[:,i]').replace('np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)','np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)')
assert "datetime64[M]" in a
exec(compile(a,str(src),'exec'))
