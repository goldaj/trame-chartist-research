import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a9ce983dbe0366f6e9428ab15df91d114395d7d6150b5cf5e96264a2455c2fd1'
s=raw.decode()
i=s.index('def profile');j=s.index("\nq=s[s.index",i)
s=s[:i]+"""
def energy(r,g):
    s=np.roll(np.sign(r),g);den=max(float(r@r),1e-16);v=[]
    for l in (1,2,4,8):
        p=s[:-l];q=s[l:];w=np.abs(r[:-l]*r[l:])/den
        v.append((float(w.sum()),float((w*((p==1)&(q==1))).sum()-(w*((p==-1)&(q==-1))).sum()),float(w[(p*q)<0].sum())))
    return np.asarray(v)
r=np.r_[np.ones(7),-np.ones(5),np.arange(1,13)/10]
P=energy(r,0);Q=energy(r,7)
np.testing.assert_equal(P[:,0],Q[:,0]);assert np.any(P[:,1:]!=Q[:,1:])
def token(t,b):
    keys=list(range(t-23*H,t+H,H));assert len(keys)==24 and keys[-1]==t
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j][0] for j in keys]);P,Q=energy(r,0),energy(r,7)
    a=r.reshape(4,6)
    return np.r_[a.sum(1),np.abs(a).sum(1),P[:,0],P[:,1:].ravel(),Q[:,1:].ravel()]
z={k*H:(float(k)/100,1,1) for k in range(1,25)}
np.testing.assert_equal(token(24*H,z),token(24*H,{**z,25*H:(99,1,1)}))
assert token(24*H,{k:v for k,v in z.items() if k!=24*H}) is None
"""+s[j:]
s=s.replace("np.zeros(41)","np.zeros(28)").replace("('prefix',range(8,16)),('confirmation',range(16,28)),('matched',range(28,40))","('unsigned',range(8,12)),('signed',range(8,20)),('matched',[*range(8,12),*range(20,28)])")
s=s.replace("exec(compile(q,str(src),'exec'))", """
q=q.replace(",different_window=int(sum(m&(X[:,40]>0))),changed_blocks=int(X[m,40].sum())","")
assert 'changed_blocks' not in q
exec(compile(q,str(src),'exec'))
""")
exec(compile(s,str(src),'exec'))
