import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='80d6ab5ec407c3b1b2e63a8262b54f72a4a41ab8e3fab146641569f8ab0d706b'
s=raw.decode()
i=s.index('    p=np.clip');j=s.index('\nz={',i)
s=s[:i]+"""
    p=np.clip(r[24:]/max(1e-8,np.median(abs(r[:24]))),-8,8).reshape(4,6).sum(1)
    f=np.clip(f[18:]/max(1e-8,np.median(abs(f[:24]))),-8,8)
    a=f[6:].reshape(4,6).sum(1);lag=f[:24].reshape(4,6).sum(1)
    def response(f0):
        k=p*f0/(1+f0*f0);assert np.all(abs(k)<=.5*abs(p)+1e-12)
        return np.r_[k,p-f0,np.sign(p)*abs(p-f0)]
    return np.r_[p,a,response(a),response(lag),response(np.roll(a,1))]
"""+s[j:]
s=s.replace('np.zeros(48)','np.zeros(44)').replace("('sums',range(8)),('marks',range(24)),('joint',range(36)),('matched',[*range(24),*range(36,48)])","('sums',range(8)),('actual',range(20)),('lag',[*range(8),*range(20,32)]),('matched',[*range(8),*range(32,44)])")
assert "('actual',range(20))" in s
exec(compile(s,str(src),'exec'))
