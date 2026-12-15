import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6'
s=raw.decode()
i=s.index('def parse(');j=s.index("\na=a[a.index",i)
s=s[:i]+"""
def parse(x,w):
    active=True;e=set()
    for i,c in enumerate(np.cumsum(x),1):
        a,b=c-w,c+w
        if a<=-.0012:e.add((i,-1))
        if b>=.0012:e.add((i,1))
        active=a<.0012 and b>-.0012
        if not active:break
    if active:e.add((0,0))
    return e
assert parse([.0011,.0005],.0003)=={(1,1),(2,1)}
assert parse([.0011,.0005],0)=={(2,1)}
def token(t,b):
    keys=list(range(t-H-35*300,t-H+1,300))
    assert len(keys)==36 and keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j] for j in keys])
    central=[];directions=[];full=[]
    for z in r.reshape(3,12):
        ix,d=next(iter(parse(z,0)));central.extend([d,ix/12])
        E=parse(z,.0003);S={d for i,d in E}
        h=next(iter(S)) if len(S)==1 else 0
        directions.extend([h,int(bool(h))])
        i,d=next(iter(E)) if len(E)==1 else (0,0)
        full.extend([d,i/12,int(bool(d))])
    return np.r_[r.sum(),r[-12:].sum(),np.abs(r).sum(),np.sign(r).sum(),central,directions,full,any(directions[1::2]),any(full[2::3])]
z={k*300:((-1)**k)*.01 for k in range(1,37)};t0=36*300+H
np.testing.assert_equal(token(t0,z),token(t0,{**z,t0:-100}))
assert token(t0,{k:v for k,v in z.items() if k!=36*300}) is None
"""+s[j:]
s=s.replace("np.zeros(17)","np.zeros(27)").replace("('lifo',range(4,8)),('fifo',range(8,12)),('matched',range(12,16))","('central',range(4,10)),('sign',range(10,16)),('exact',range(16,25))").replace("different_summary=int(sum(m&(X[:,16]>0)))","signed_windows=int(sum(m&(X[:,25]>0))),exact_windows=int(sum(m&(X[:,26]>0)))").replace("('lifo',","('central',").replace('"different_summary"','"signed_windows"')
exec(compile(s,str(src),'exec'))
