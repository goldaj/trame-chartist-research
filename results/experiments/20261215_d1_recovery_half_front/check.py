import sys, hashlib
from pathlib import Path
src=Path(sys.argv[4]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='34035c01904db62ecafeefca5053d5325ecf4360fb55c61e3bba0aab4c2cc6d0'
a=src.decode()
exec(compile(a.split('\ndef encode(',1)[0],sys.argv[4],'exec'))
def front(r,close_only=False):
    x=np.cumsum(r)
    hits=np.flatnonzero(abs(x)>.005)
    if not len(hits):return [0,0,0]
    h=int(hits[0]); side=int(np.sign(x[h]));dist=abs(x[h])
    check=np.flatnonzero(x[h+1:]*side<=.5*dist)
    if not close_only and len(check):return [side,int(check[0])+1,1]
    return [side,len(r)-1-h,int(close_only and x[-1]*side<=.5*dist)]
assert front([.006,0.,-.004])==[1,2,1]
assert front([.006,0.,-.004,.01])==[1,2,1]
assert front([.006,0.,-.004,.01],True)==[1,3,0]
assert front([.006,0.])==[1,1,0]
def token(t,b):
    keys=list(range(t-24*H,t,H))
    assert keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j][0] for j in keys])
    a=r.reshape(4,6)
    return np.r_[a.sum(1),abs(a).sum(1),front(r),front(r[::-1]),front(r,True)]
z={j*H:(float((-1)**j)*.004,100.,10) for j in range(1,25)}
t0=25*H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:(-100,1,1)}))
assert token(t0,{k:v for k,v in z.items() if k!=24*H}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(11)','np.zeros(17)').replace("('size',[8]),('volume',[9]),('mirrored',[10])","('first',list(range(8,11))),('mirrored',list(range(11,14))),('end',list(range(14,17)))")
assert "('first'," in a
exec(compile(a,sys.argv[4],'exec'))
