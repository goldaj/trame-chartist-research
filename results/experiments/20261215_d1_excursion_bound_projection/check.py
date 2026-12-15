import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a9ce983dbe0366f6e9428ab15df91d114395d7d6150b5cf5e96264a2455c2fd1'
s=raw.decode()
i=s.index('def profile');j=s.index("\nq=s[s.index",i)
s=s[:i]+"""
def parse(x,w):
    E=set();alive=True
    for i,c in enumerate(np.cumsum(x),1):
        a,b=c-w,c+w
        if a<=-.005:E.add((i,-1))
        if b>=.005:E.add((i,1))
        alive=a<.005 and b>-.005
        if not alive:break
    if alive:E.add((0,0))
    return E
assert parse([.0045,.002],.00125)=={(1,1),(2,1)}
assert parse([.0045,.002],0)=={(2,1)}
def token(t,b):
    keys=list(range(t-23*H,t+H,H));assert len(keys)==24 and keys[-1]==t
    if not all(j in b for j in keys):return None
    r=np.asarray([b[j][0] for j in keys]).reshape(4,6);C=[];S=[];F=[]
    for a in r:
        i,d=next(iter(parse(a,0)));C.extend([d,i/6])
        E=parse(a,.00125);D={d for i,d in E}
        h=next(iter(D)) if len(D)==1 else 0
        S.extend([h,int(bool(h))]);i,d=next(iter(E)) if len(E)==1 else (0,0)
        F.extend([d,i/6,int(bool(d))])
    return np.r_[r.sum(1),np.abs(r).sum(1),C,S,F,any(S[1::2]),any(F[2::3])]
z={k*H:(float(k)/100,1,1) for k in range(1,25)}
np.testing.assert_equal(token(24*H,z),token(24*H,{**z,25*H:(99,1,1)}))
assert token(24*H,{k:v for k,v in z.items() if k!=24*H}) is None
"""+s[j:]
s=s.replace("np.zeros(41)","np.zeros(38)").replace("('prefix',range(8,16)),('confirmation',range(16,28)),('matched',range(28,40))","('central',range(8,16)),('sign',range(16,24)),('exact',range(24,36))")
s=s.replace("'X[:,40]','X[:,40]'","'X[:,20]','X[:,36]'").replace("'X[m,40]','X[m,40]'","'X[m,20]','X[m,37]'")
s=s.replace("'X[:,20]','X[:,40]'","'X[:,20]','X[:,36]'").replace("'X[m,20]','X[m,40]'","'X[m,20]','X[m,37]'")
s=s.replace("exec(compile(q,str(src),'exec'))","exec(compile(q.replace('different_window','signed_windows').replace('changed_blocks','exact_windows'),str(src),'exec'))")
exec(compile(s,str(src),'exec'))
