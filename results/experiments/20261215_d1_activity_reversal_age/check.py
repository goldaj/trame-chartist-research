import sys,hashlib
from pathlib import Path
src=Path(sys.argv[1]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="273f8412722473f22fb2a69b166719e6ae87237dd6c2036bd6427f8f83ca6fe9"
s=raw.decode()
i=s.index('    times=');j=s.index('\ndef past(',i)
s=s[:i]+'''    r=np.log(c/o)
    def age(x):
        used=np.flatnonzero(x!=0)
        if not len(used):return [0,1,1,0]
        sig=np.sign(x[used]);g=np.flatnonzero(sig[1:]!=sig[:-1])+1
        if not len(g):return [0,1,1,int(sig[-1])]
        k=used[g[-1]]
        return [len(g)/(len(used)-1),(23-k)/23,np.abs(x[k+1:]).sum()/np.abs(x).sum(),int(sig[-1])]
    U=np.array([age(x) for x in r]);V=np.array([age(x[::-1]) for x in r])
    V[:,[0,3]]=U[:,[0,3]]
    return [core,np.c_[core,U[:,[0,1,3]]],np.c_[core,U],np.c_[core,V]]

'''+s[j:]
for x,y in [
("    assert np.any(glyph(P)[1]!=glyph(Q)[1])","    np.testing.assert_array_equal(glyph(P)[2][:,-4:],np.array([[0,1,1,0]]))"),
('"dates","halves","rotated"','"hour_clock","activity","reverse"')]:
    assert x in s,x
    s=s.replace(x,y)
exec(compile(s,str(src),'exec'))
