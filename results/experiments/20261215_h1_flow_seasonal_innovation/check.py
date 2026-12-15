import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='80d6ab5ec407c3b1b2e63a8262b54f72a4a41ab8e3fab146641569f8ab0d706b'
s=raw.decode()
i=s.index('def token(t,b):');j=s.index("\na=a[a.index",i)
s=s[:i]+"""
def token(t,b):
    keys=list(range(t-6*H,t,H))
    assert len(keys)==6 and keys[-1]==t-H
    shifts=[[7,14,21],[8,15,22],[1,2,3]]
    if any(t0-d*24*H not in b for t0 in keys for R in shifts for d in [0,*R]):return None
    r,f=np.array([b[t0] for t0 in keys]).T
    P=[r.sum(),np.abs(r).sum(),f.sum(),f[-1]]
    for R in shifts:
        a=np.array([[b[t0-d*24*H][1] for d in R] for t0 in keys])
        m=np.median(a,axis=1)
        z=np.clip((f-m)/np.maximum(.05,np.median(abs(a-m[:,None]),axis=1)),-5,5)
        P.extend([np.sum(z>0)/6,sum(z),z[-1],float(z@np.sign(r))])
    return np.asarray(P)
z={k*H:(.002,float(k%8-4)/8) for k in range(1,535)}
np.testing.assert_equal(token(535*H,z),token(535*H,{**z,535*H:(2,1)}))
assert token(535*H,{k:v for k,v in z.items() if k!=534*H}) is None
"""+s[j:]
s=s.replace('np.zeros(48)','np.zeros(16)').replace("('sums',range(8)),('marks',range(24)),('joint',range(36)),('matched',[*range(24),*range(36,48)])","('raw',range(4)),('weekly',range(8)),('day_shift',[*range(4),*range(8,12)]),('recent',[*range(4),*range(12,16)])")
assert "('weekly',range(8))" in s
exec(compile(s,str(src),'exec'))
