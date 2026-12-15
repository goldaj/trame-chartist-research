import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='170cd0b3fd5f67097d3059883c1c845105dbe35c1e0bdbba608f198c3afa7f99'
s=raw.decode()
p=s[:s.index('pin={};rejected={}')]
exec(compile(p,str(src),'exec'))
def profile(r):
    y=np.cumsum(r);v=np.sign(y)*(np.abs(y)>=.005)
    a=np.flatnonzero(v)
    if not len(a):return [0,0,0]
    f=v[a[0]]
    j=np.flatnonzero(v[a[0]+1:]==-f)+a[0]+1
    return [f,(1+a[0])/6,int(len(j)>0 and np.any(v[j[0]+1:]==f))]
q=np.r_[.007,-.014,.014,0,0,0]
assert profile(q)==[1,1/6,1] and profile(np.r_[q[0],np.roll(q[1:-1],-1),q[-1]])!=profile(q)
def token(t,b):
    keys=list(range(t-23*H,t+H,H))
    assert len(keys)==24 and keys[-1]==t
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j][0] for j in keys]).reshape(4,6)
    F=np.array([profile(a) for a in r]);S=np.array([profile(np.r_[a[0],np.roll(a[1:-1],-1),a[-1]]) for a in r])
    return np.r_[r.sum(1),np.abs(r).sum(1), F[:,:2].ravel(),F.ravel(),S.ravel(),np.any(F!=S)]
z={k*H:(float(k)/100,1,1) for k in range(1,25)}
np.testing.assert_equal(token(24*H,z),token(24*H,{**z,25*H:(99,1,1)}))
assert token(24*H,{k:v for k,v in z.items() if k!=24*H}) is None
q=s[s.index('b,pins=read()'):]
q=q.replace('token(k,b,G) if z>=2020','token(k,b) if z>=2019').replace('(years==2020)&(t<1609459200)','(years==2019)&(t<1577836800)').replace('np.zeros(21)','np.zeros(41)')
q=q.replace("('returns',[]),('central',range(8,12)),('certified',range(12,16)),('lag',range(16,20))","('returns',[]),('prefix',range(8,16)),('confirmation',range(16,28)),('matched',range(28,40))").replace('pins|pin','pins')
q=q.replace("[('year',years==2021),('pre',(years==2021)&(o-H<=cut)),('post',(years==2021)&(o-25*H>=cut))]","[('2020',years==2020),('2021',years==2021)]").replace('X[:,20]','X[:,40]').replace('X[m,20]','X[m,40]')
exec(compile(q,str(src),'exec'))
