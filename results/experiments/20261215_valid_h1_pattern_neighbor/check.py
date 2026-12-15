import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='ad47e16d6e07d19422ae2db2ec2caee5569b757176957e9fd7895e1c9bc23687'
s=raw.decode()
start=s.index('A={')
last=s.index('\ndef stats(',start)
s=s[:last]+"""
bits=np.array([i.bit_count() for i in range(1<<M.shape[1])],dtype=np.uint8)
H=np.zeros((len(o),2),int);W=H.copy()
for i,k in enumerate(o):
    l=np.searchsorted(o,k-720*3600)
    d0=bits[words[l:i]^words[i]]
    w0=np.abs(width[l:i]-width[i])
    assert np.all(w0<=d0)
    for r in (1,2):
        H[i,r-1]=(d0<=r).sum()
        W[i,r-1]=(w0<=r).sum()
assert (H[:,0]>=c).all() and (H[:,1]>=H[:,0]).all() and (W>=H).all()
for r in (1,2):
    A['hamming'+str(r)]=np.where(H[:,r-1]>=10,Q,b)
    A['width'+str(r)]=np.where(W[:,r-1]>=10,Q,b)
"""+s[last:]
exec(compile(s,str(src),'exec'))
