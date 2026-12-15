import sys,hashlib
from pathlib import Path
src=Path(sys.argv[1]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="273f8412722473f22fb2a69b166719e6ae87237dd6c2036bd6427f8f83ca6fe9"
s=raw.decode()
i=s.index('    times=');j=s.index('\ndef past(',i)
s=s[:i]+'''    r=np.log(c/o)
    def fixed(seq):
        z=seq.reshape(-1,4,6);a=np.abs(z).sum(2);u=np.maximum(z,0).sum(2)
        return np.divide(u,a,out=np.full_like(a,.5),where=a>0)
    def equal(seq):
        end=np.cumsum(np.abs(seq),axis=1)
        beg=np.c_[np.zeros(len(seq)),end[:,:-1]]
        width=end[:,-1:]/4
        edges=width*np.arange(5)
        W=np.maximum(0,np.minimum(end[:,:,None],edges[:,None,1:])-np.maximum(beg[:,:,None],edges[:,None,:-1]))
        np.testing.assert_allclose(W.sum(1),np.broadcast_to(width,(len(seq),4)),atol=1e-12)
        np.testing.assert_allclose((W*np.sign(seq)[:,:,None]).sum((1,2)),seq.sum(1),atol=1e-12)
        u=(W*(seq>0)[:,:,None]).sum(1)
        return np.divide(u,width,out=np.full_like(u,.5),where=width>0)
    return [core,np.c_[core,fixed(r)],np.c_[core,equal(r)],np.c_[core,equal(np.roll(r,3,axis=1))]]

'''+s[j:]
for x,y in [
("    assert np.any(glyph(P)[1]!=glyph(Q)[1])","    np.testing.assert_array_equal(glyph(P)[2][:,-4:],np.full((1,4),.5))"),
('"dates","halves","rotated"','"fixed","equal","rotation"')]:
    assert x in s,x
    s=s.replace(x,y)
exec(compile(s,str(src),'exec'))
