import sys, hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='257035df6b8eea748875acc080a40f73d6c3616ef68474e0bb58955f7f02cb5c'
a=src.decode()
exec(compile(a.split('\ndef token(',1)[0],sys.argv[3],'exec'))
_perm=np.arange(12).reshape(4,3)[:,[1,2,0]].ravel()
def queue(r,latest):
    open_=[];total=duration=signed2=0
    for t,v in enumerate(r):
        v=int(v);side=(v>0)-(v<0);x=abs(v)
        while x and open_ and open_[0][1]!=side:
            i=-1 if latest else 0
            j,s,m=open_[i]
            z=min(m,x);x-=z;m-=z
            total+=z;duration+=z*(t-j);signed2+=z*(t-j)**2*s
            if m==0:open_.pop(i)
            else:open_[i]=(j,s,m)
        if x:open_.append((t,side,x))
    assert sum(s*m for _,s,m in open_)==sum(r)
    return total,duration,signed2
fx=[-2,-2,-2,0,2,2,2]
assert queue(fx,False)==(6,24,-96) and queue(fx,True)==(6,24,-112)
def contrast(w):
    f=queue(w,False);g=queue(w,True)
    assert f[:2]==g[:2] and f[0]>0
    return (g[2]-f[2])/f[0]
def token(t,b):
    keys=list(range(t-12*H,t,H))
    assert keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j][0] for j in keys])
    w=np.clip(np.rint(r/.0005),-2,2).astype(int)
    ok=sum(w)==0 and np.any(w)
    z=np.cumsum(w);A=(z.sum(),abs(z).sum()) if ok else (0,0)
    x=contrast(w) if ok else 0
    c=contrast(w[_perm]) if ok else 0
    return np.r_[r.sum(),r[-3:].sum(),np.abs(r).sum(),r[-3],*A,int(ok),x,abs(x),c,abs(c)]
z={j*H:(float((-1)**j)*.0008,100.,10) for j in range(1,13)};t0=13*H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:(-100,1,1)}))
assert token(t0,{k:v for k,v in z.items() if k!=12*H}) is None
a=a[a.index('\nb,pins=read()'):]
a=a.replace('np.zeros(10)','np.zeros(11)').replace('[*range(4),*i]','[*range(7),*i]').replace("('size',[4,5]),('volume',[6,7]),('lag24',[8,9])","('second',[7,8]),('perm',[9,10])")
a=a.replace("qualified=int(sum(m&ok)),scores=R","qualified=int(sum(m&ok)),closed=int(sum(m&(X[:,6]>0))),nonzero=int(sum(m&(X[:,7]!=0))),null_nonzero=int(sum(m&(X[:,9]!=0))),scores=R")
a=a.replace('print(json.dumps(out,indent=2))','for YY in (2020,2021):\n    mo=years==YY; f=(arms["second"]>p)!=(arms["returns"]>p)\n    out["years"][YY].update(second_vs_base_flips=int(sum(mo&f)),within_closed=int(sum(mo&f&(X[:,6]>0))))\nprint(json.dumps(out,indent=2))')
assert "('second'," in a and "null_nonzero" in a
exec(compile(a,sys.argv[3],'exec'))
