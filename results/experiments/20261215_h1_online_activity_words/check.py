import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
a=raw.decode()
exec(compile(a.split('\ndef token(',1)[0],str(src),'exec'))
def parse(r,m,theta):
    i=0;z=0.;E=[]
    for j,d in enumerate(m,1):
        z+=d
        if z>=theta:
            q=r[i:j];E.append((float(q.sum()),float(np.abs(q).sum()),len(q)))
            i=j;z=0.
    q=r[i:];pending=(float(q.sum()),float(np.abs(q).sum()),len(q))
    assert sum(v[2] for v in E)+pending[2]==len(r)
    assert abs(sum(v[0] for v in E)+pending[0]-r.sum())<1e-10
    return E,pending
def feat(r,m,h):
    E,P=parse(r,m,h);E=E[-4:]
    return np.r_[np.array([(0,0,0)]*(4-len(E))+E).ravel(),P]
def token(t,b):
    keys=list(range(t-72*H,t,H))
    assert len(keys)==72 and keys[-1]==t-H
    if not all(q in b for q in keys):return None
    r,v,n=np.array([b[q] for q in keys]).T
    rv=r[48:];vv=v[48:];nv=n[48:]
    V=6*np.median(v[:48]);N=6*np.median(n[:48])
    return np.r_[rv.sum(),np.abs(rv).sum(),feat(rv,np.ones(24),6),feat(rv,nv,N),feat(rv,vv,V),feat(rv,np.roll(vv,7),V)]
r=np.linspace(-.04,.04,24);x=np.ones(24);y=x.copy();y[0]=6
assert parse(r,x,6)[0][0][2]==6 and parse(r,y,6)[0][0][2]==1
assert parse(r[:10],y[:10],6)[0]==parse(r,y,6)[0][:2]
Z={k*H:(r[(k-1)%24],100.,10.) for k in range(1,73)}
np.testing.assert_equal(token(73*H,Z),token(73*H,{**Z,73*H:(-20,1,1)}))
assert token(73*H,{k:v for k,v in Z.items() if k!=72*H}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(62)').replace("('returns',[]),('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('clock',range(2,17)),('trades',range(17,32)),('turnover',range(32,47)),('matched',range(47,62))").replace('Z=X[:,[*range(4),*i]]','Z=X[:,[*range(2),*i]]').replace('np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)','np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)')
assert "datetime64[M]" in a
exec(compile(a,str(src),'exec'))
