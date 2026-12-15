import sys, hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
a=src.decode()
exec(compile(a.split('\ndef token(',1)[0],sys.argv[3],'exec'))
def queue(r,latest):
    open_=[]; total=duration=signed=0.
    for t,v in enumerate(r):
        side=np.sign(v);x=abs(v)
        while x>0 and open_ and open_[0][1]!=side:
            i=-1 if latest else 0
            j,s,m=open_[i]
            z=min(m,x);x-=z;m-=z
            total+=z;duration+=z*(t-j);signed+=z*(t-j)*s
            if m==0:open_.pop(i)
            else:open_[i]=(j,s,m)
        if x>0:open_.append((t,side,x))
    assert np.isclose(sum(s*m for _,s,m in open_),sum(r))
    assert np.isclose(total,(np.abs(r).sum()-abs(sum(r)))/2)
    return (duration/total,signed/total) if total else (0.,0.)
assert queue(np.array([1.,2.,-1.]),False)==(2.,2.)
assert queue(np.array([1.,2.,-1.]),True)==(1.,1.)
def token(t,b):
    keys=list(range(t-12*H,t,H))
    assert keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j][0] for j in keys])
    return np.r_[r.sum(),r[-3:].sum(),np.abs(r).sum(),r[-3],queue(r,False),queue(r,True),queue(r[::-1],False)]
z={j*H:(float((-1)**j),100.,10) for j in range(1,13)}
t0=13*H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:(-100,1,1)}))
assert token(t0,{k:v for k,v in z.items() if k!=12*H}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('FIFO',[4,5]),('LIFO',[6,7]),('reverse',[8,9])")
assert "('FIFO',[4,5])" in a
exec(compile(a,sys.argv[3],'exec'))
