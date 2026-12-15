import sys,json,hashlib
from pathlib import Path
src=Path(sys.argv.pop(4)).read_bytes()
assert hashlib.sha256(src).hexdigest()=='1a6730033286ba7279a475199623182b532d8f19c6a761f138360bd9157017dd'
exec(compile(src.decode().split("O={'train'",1)[0],"macro/pinned","exec"))
fresh=np.zeros(len(t),bool);z=np.flatnonzero(ok)
assert np.all(np.diff(X[z,6])>=0)
fresh[z]=np.r_[True,np.diff(X[z,6])>0]
assert len(np.unique(X[z,6]))==int(sum(fresh))
def decomp(Y,B,S,F,ok):
    W=np.where(Y,.5/sum(Y),.5/sum(~Y));ok=np.asarray(ok)
    K=(S!=B);assert not np.any(K&~ok)
    B0=B==Y
    R={}
    for k,j in [('fresh',F),('repeat',ok&~F),('all',ok)]:
        h=j&K;fix=h&~B0;harm=h&B0
        R[k]=dict(n=int(sum(j)),opportunities=int(sum(h)),repairs=int(sum(fix)),harms=int(sum(harm)),
                  changed_true_up=int(sum(h&Y)),changed_true_down=int(sum(h&~Y)),
                  ba=float(W[B0].sum()+W[fix].sum()-W[harm].sum()),oracle=float(W[B0].sum()+W[fix].sum()))
    assert R['fresh']['opportunities']+R['repeat']['opportunities']==R['all']['opportunities']
    return R
Y=np.array([0,1,1,0],bool);B=np.array([0,0,1,1],bool);S=~B;F=np.array([0,1,0,1],bool)
u=decomp(Y,B,S,F,np.ones(4,bool));assert u['fresh']['oracle']==1 and u['repeat']['ba']==0
out={}
for YR in (2019,2020):
    m=Y0==YR;Y=y[m];B=base[m]>p[m]
    out[YR]=dict(n=int(sum(m)),fresh_days=int(sum(m&fresh)),scores={k:decomp(Y,B,q[m]>p[m],fresh[m],ok[m]) for k,q in A.items() if k in ('rate','vix','interact','lag')})
print(json.dumps(out,indent=2))
