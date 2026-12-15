from pathlib import Path
import contextlib,hashlib,io,json,sys
import numpy as np
f=Path(sys.argv.pop(1));pin="202f2110fddebb8715eccba3d9f5a7acdb54822f4f32814c7e0b8c106e0c969d"
assert hashlib.sha256(f.read_bytes()).hexdigest()==pin
U={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(f.read_text(),str(f),"exec"),U)
a,b,V,relate,fit,tr,ok,q,y,p,o=[U[k] for k in ("a","b","V","relate","fit","tr","good","q","y","p","o")]
Q=12*relate(a,b);C=np.sum((a>0)&(b==0),axis=1)-np.sum((a==0)&(b>0),axis=1)
np.testing.assert_allclose(Q[:,0]-Q[:,1],np.sum(b>0,axis=1)-np.sum(a>0,axis=1)+C,atol=1e-14)
s=Q.sum(1)/12;c=C/12;P={"CUT":q}
for k,x in [("sum",np.c_[s,np.zeros(len(c))]),("zero_terms",np.c_[np.zeros(len(s)),c]),("both",np.c_[s,c])]:
    w=q.copy();w[ok]=fit(np.c_[V,x],q,y,tr,ok);P[k]=w
Z={}
for tag,lo,hi in [("S1","2021-01-01","2021-07-01"),("S2","2021-07-01","2022-01-01")]:
    m=(o>=int(np.datetime64(lo,"s").astype(int)))&(o<int(np.datetime64(hi,"s").astype(int)))
    yy=y[m];base=(q[m]>p[m])==yy;w=np.where(yy,.5/yy.sum(),.5/(~yy).sum())
    O={};mask=base.copy()
    for k,S in P.items():
        w0=S[m];h=(w0>p[m])==yy;mask|=h
        O[k]=dict(ba=float(w@h),brier=float(np.square(w0-yy).mean()),repair=int(sum(h&~base)),harm=int(sum(base&~h)),
            repair_nonzero_zeros=int(sum(h&~base&(C[m]!=0))),oracle=float(w@(h|base)))
    Z[tag]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),zero_role=int(sum(m&ok&(C!=0))),oracle=float(w@mask),scores=O)
print(json.dumps(dict(pin=pin,result=Z),indent=2))
