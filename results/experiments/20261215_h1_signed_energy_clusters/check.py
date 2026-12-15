import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6'
s=raw.decode()
i=s.index('def parse(');j=s.index("\na=a[a.index",i)
s=s[:i]+"""
def energy(r,g):
    s=np.sign(r);s=np.roll(s,g)
    den=max(float(r@r),1e-16);v=[]
    for l in (1,2,4,8):
        p=s[:-l];q=s[l:];w=np.abs(r[:-l]*r[l:])/den
        v.append((float(w.sum()),float((w*((p==1)&(q==1))).sum()-(w*((p==-1)&(q==-1))).sum()),float(w[(p*q)<0].sum())))
    return np.asarray(v)
r=np.r_[np.ones(7),-np.ones(5),np.arange(1,25)/10]
P=energy(r,0);Q=energy(r,7)
np.testing.assert_equal(P[:,0],Q[:,0]);assert np.any(P[:,1:]!=Q[:,1:])
def token(t,b):
    keys=list(range(t-H-35*300,t-H+1,300))
    assert len(keys)==36 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j] for j in keys]);P=energy(r,0);Q=energy(r,7)
    return np.r_[r.sum(),r[-12:].sum(),np.abs(r).sum(),np.sign(r).sum(),P[:,0],P[:,1:].ravel(),Q[:,1:].ravel()]
z={k*300:((-1)**k)*.01 for k in range(1,37)};t0=36*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:-100}))
assert token(t0,{k:v for k,v in z.items() if k!=36*300}) is None
"""+s[j:]
s=s.replace("np.zeros(17)","np.zeros(24)").replace("('lifo',range(4,8)),('fifo',range(8,12)),('matched',range(12,16))","('unsigned',range(4,8)),('signed',range(4,16)),('matched',[*range(4,8),*range(16,24)])").replace(",different_summary=int(sum(m&(X[:,16]>0)))","").replace("('lifo',","('unsigned',").replace('"different_summary"','"np.zeros(24)"')
target="exec(compile(a,sys.argv[3],'exec'))"
old='np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)'
new='np.unique(o[m].astype("datetime64[s]").astype("datetime64[M]"),return_inverse=True)'
P="assert "+repr(old)+" in a; a=a.replace("+repr(old)+","+repr(new)+"); "+target
s=s.replace(target,P)
exec(compile(s,str(src),'exec'))
