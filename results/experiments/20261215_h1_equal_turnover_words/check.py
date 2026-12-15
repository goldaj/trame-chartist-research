import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
a=raw.decode()
exec(compile(a.split('\ndef token(',1)[0],str(src),'exec'))
def partition(r,m):
    m=np.asarray(m,float);z=np.r_[0,np.cumsum(m)]
    edges=np.linspace(0,z[-1],5)
    w=np.maximum(0,np.minimum(edges[1:,None],z[1:])-np.maximum(edges[:-1,None],z[:-1]))/m
    np.testing.assert_allclose(w.sum(0),1,atol=1e-10)
    np.testing.assert_allclose(w@m,m.sum()/4,atol=1e-8,rtol=1e-10)
    s=w@r
    assert abs(sum(s)-sum(r))<1e-9
    return np.r_[s,w@np.abs(r)]
def token(t,b):
    keys=list(range(t-24*H,t,H))
    assert len(keys)==24 and keys[-1]==t-H
    if not all(q in b for q in keys):return None
    r,v,n=np.array([b[q] for q in keys]).T
    return np.r_[partition(r,np.ones(24)),partition(r,n),partition(r,v),partition(r,np.roll(v,7))]
r=np.linspace(-.04,.04,24);z={k*H:(r[k-1],100.,10.) for k in range(1,25)}
z2={**z,10*H:(r[9],900.,10.)}
q=token(25*H,z);s=token(25*H,z2)
np.testing.assert_equal(q,token(25*H,{**z,25*H:(-20,1,1)}))
np.testing.assert_equal(q[:16],s[:16])
assert np.max(np.abs(q[16:24]-s[16:24]))>.001
assert token(25*H,{k:v for k,v in z.items() if k!=24*H}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(32)').replace("('returns',[]),('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('clock',range(8)),('trades',range(8,16)),('turnover',range(16,24)),('matched',range(24,32))").replace('Z=X[:,[*range(4),*i]]','Z=X[:,i]').replace('np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)','np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)')
assert "datetime64[M]" in a
exec(compile(a,str(src),'exec'))
