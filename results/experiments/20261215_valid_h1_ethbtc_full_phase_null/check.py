import contextlib,hashlib,io,json,sys
from pathlib import Path
import numpy as np
p=Path(sys.argv.pop(1));pin="202f2110fddebb8715eccba3d9f5a7acdb54822f4f32814c7e0b8c106e0c969d"
assert hashlib.sha256(p.read_bytes()).hexdigest()==pin
Z={}
with contextlib.redirect_stdout(io.StringIO()):
    exec(compile(p.read_text(),str(p),"exec"),Z)
t,y,prior,q,o,tr,ok,a,b,V,relate,fit=[Z[k] for k in ("t","y","p","q","o","tr","good","a","b","V","relate","fit")]
F=[relate(a,np.roll(b,z,axis=1)) for z in range(12)]
expected=np.c_[np.mean(a<0,1)*np.mean(b>0,1),np.mean(a>0,1)*np.mean(b<0,1)]
np.testing.assert_allclose(np.mean(F,axis=0),expected,rtol=0,atol=1e-14)
P={}
for k,f in enumerate(F+[expected]):
    w=q.copy();w[ok]=fit(np.c_[V,f],q,y,tr,ok);P[k]=w
np.testing.assert_equal(P[0],Z["scores"]["order"])
np.testing.assert_equal(P[3],Z["scores"]["rotation"])
O={}
for lbl,lo,hi in [("S1","2021-01-01","2021-07-01"),("S2","2021-07-01","2022-01-01")]:
    m=(o>=int(np.datetime64(lo,"s").astype(int)))&(o<int(np.datetime64(hi,"s").astype(int)))
    Y=y[m];base=(q[m]>prior[m])==Y;w=np.where(Y,.5/Y.sum(),.5/(~Y).sum());h=float(w@base)
    Q={}
    for k,W in P.items():
        w1=W[m];hit=(w1>prior[m])==Y
        Q[k]=dict(ba=float(w@hit),brier=float(np.square(w1-Y).mean()),oracle=float(w@(base|hit)),
                  repaired=int(sum(hit&~base)),harmed=int(sum(base&~hit)))
    union=np.any(np.array([(P[k][m]>prior[m])==Y for k in range(12)]),axis=0)
    z=[int(sum(np.any(f[m&ok]!=F[0][m&ok],axis=1))) for f in F]
    O[lbl]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),base=h,union_oracle=float(w@(base|union)),
                union_repairs=int(sum(~base&union)),count_phase_word_different=z,
                controls_causal_ge=int(sum(Q[k]["ba"]>=Q[0]["ba"]-1e-12 for k in range(1,12))),
                controls_oracle_ge=int(sum(Q[k]["oracle"]>=Q[0]["oracle"]-1e-12 for k in range(1,12))),scores=Q)
print(json.dumps(dict(pin=pin,marginal_control_index=12,result=O),indent=2))
