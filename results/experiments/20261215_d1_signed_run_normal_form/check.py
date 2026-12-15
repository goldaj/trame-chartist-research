import sys,hashlib
from pathlib import Path
src=Path(sys.argv[1]);raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=="273f8412722473f22fb2a69b166719e6ae87237dd6c2036bd6427f8f83ca6fe9"
s=raw.decode()
i=s.index('    times=');j=s.index('\ndef past(',i)
s=s[:i]+'''    r=np.log(c/o)
    def normal(z):
        runs=[]
        for d in z:
            if d==0:continue
            if runs and runs[-1]*d>0:runs[-1]+=d
            else:runs.append(d)
        tot=np.abs(z).sum()
        if not runs:return np.zeros(4)
        assert abs(sum(map(abs,runs))-tot)<1e-12
        assert abs(sum(runs)-sum(z))<1e-12
        x=0.;hit=back=0
        for d in runs:
            nxt=x+d
            if not hit and abs(nxt)>=.25*tot:hit=int(np.sign(nxt))
            if abs(x)>1e-14 and (x*nxt<0 or abs(nxt)<=1e-14):back=1
            x=nxt
        return np.array([int(np.sign(x)) if abs(x)>1e-14 else 0,hit,back,abs(runs[-1])/tot])
    assert normal([1,-3])[2]==1
    total=np.abs(r).sum(1)
    ratio=np.divide(np.maximum(r,0).sum(1),total,out=np.full(len(r),.5),where=total>0)
    W=np.array([normal(x) for x in r]);V=np.array([normal(x) for x in np.roll(r,6,axis=1)])
    return [core,np.c_[core,ratio,np.zeros((len(r),3))],np.c_[core,W],np.c_[core,V]]

'''+s[j:]
for x,y in [
("    assert np.any(glyph(P)[1]!=glyph(Q)[1])","    np.testing.assert_array_equal(glyph(P)[2][:,-4:],np.zeros((1,4)))"),
('"dates","halves","rotated"','"ratio","normal","rotation"')]:
    assert x in s,x
    s=s.replace(x,y)
exec(compile(s,str(src),'exec'))
