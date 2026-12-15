from pathlib import Path
from hashlib import sha1
import json,sys,numpy as np
def read(n,h):
    b=Path(sys.argv[n]).read_bytes()
    assert sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()==h
    return b.decode()
a=read(3,"aa3ba381c09ac70e4fbda7701cf87abc5ad1d82f")
b=read(4,"9e43629d2fa667a1dc1c42d6aca053bc0f80b9a5")
S1={};S2={}
a=a.replace("    idx=np.arange(len(t)); M=","    S1.setdefault(int(t[0]),[]).append((t,tok,q,p,P['CUT_frozen'],P['CUT_online']))\n    idx=np.arange(len(t)); M=")
a=a.replace("    print(json.dumps(out,indent=2))","    pass")
b=b.replace(" stats={};loss={};hits={}"," S2[int(t[test][0])]=(t[test],labels,q[test],p[test],R)\n stats={};loss={};hits={}")
b=b.replace(" print(json.dumps(out,indent=2))"," pass")
exec(a,{"__name__":"__main__","S1":S1})
exec(b,{"__name__":"__main__","S2":S2})
assert set(S1)==set(S2) and len(S1)==2
out={}
for i,seq in S1.items():
    u,z,q,p,R=S2[i]; results={}
    q0=np.clip(q,1e-8,1-1e-8)
    base=(R.reshape(-1,2,2)*np.c_[1-q0,q0][:,:,None]).reshape(-1,4)
    B=u.astype('datetime64[s]').astype('datetime64[M]')
    M=np.array([B==x for x in np.unique(B)],int)
    J=np.random.default_rng(20261215).integers(len(M),size=(2000,len(M)))
    den=M.sum(1)[J].sum(1)
    ix=np.arange(len(u))
    ci=lambda d:np.quantile((M@d)[J].sum(1)/den,[.025,.975]).tolist()
    L=-np.log(base[ix,z]); H=(base.argmax(1)==z).astype(int)
    for name,(t,tok,q1,p1,F,O) in zip(('recurrence','motion'),seq):
        for x,y in [(u,t),(z,tok),(q,q1),(p,p1)]:np.testing.assert_array_equal(x,y)
        d={}
        for label,C in [('frozen',F),('online',O)]:
            v=(C.argmax(1)==z).astype(int); f=-np.log(C[ix,z])
            d[label]=dict(top1=float(v.mean()),logloss=float(f.mean()),delta_top1=float(100*(v-H).mean()),
                          top1_CI=ci(100*(v-H)),loss_gain=float((L-f).mean()),loss_CI=ci(L-f))
        results[name]=d
    y=z>=2; s=(q>p)==y
    out[str(u[0].astype('datetime64[s]').astype('datetime64[Y]'))]=dict(n=len(u),CUT=float(50*(s[y].mean()+s[~y].mean())),
       rolling_top1=float(H.mean()),rolling_logloss=float(L.mean()),results=results)
print(json.dumps(out,indent=2))
