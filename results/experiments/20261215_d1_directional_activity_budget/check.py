import sys,hashlib
from pathlib import Path
src=Path(sys.argv[1]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="273f8412722473f22fb2a69b166719e6ae87237dd6c2036bd6427f8f83ca6fe9"
s=raw.decode()
i=s.index('    times=');j=s.index('\ndef past(',i)
s=s[:i]+'''    r=np.log(c/o)
    def ratio(seq):
        z=seq.reshape(-1,4,6);a=np.abs(z).sum(2);u=np.maximum(z,0).sum(2)
        return np.divide(u,a,out=np.full_like(a,.5),where=a>0)
    good=ratio(r)
    assert np.all((good>=0)&(good<=1))
    body=r.reshape(-1,4,6).sum(2)
    return [core,np.c_[core,body],np.c_[core,good],np.c_[core,ratio(np.roll(r,3,axis=1))]]

'''+s[j:]
for x,y in [
("    assert np.any(glyph(P)[1]!=glyph(Q)[1])","    np.testing.assert_array_equal(glyph(P)[2][:,-4:],np.full((1,4),.5))"),
('"dates","halves","rotated"','"body","activity","rotation"')]:
    assert x in s,x
    s=s.replace(x,y)
exec(compile(s,str(src),'exec'))
