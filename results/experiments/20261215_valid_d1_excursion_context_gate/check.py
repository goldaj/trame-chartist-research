import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='a9ce983dbe0366f6e9428ab15df91d114395d7d6150b5cf5e96264a2455c2fd1'
s=raw.decode().replace("exec(compile(q,str(src),'exec'))","exec(compile(q.split(\"out={'n_train'\",1)[0],str(src),'exec'))")
exec(compile(s,str(src),'exec'))
def choices(M,N,B,F,ok):
    c=(M==N)&(M!=B)&ok
    dist=F[:,40]>0
    v=F[:,:4].sum(1)
    g=(v!=0)&((v>0)!=B)
    h=F[:,[18,21,24,27]].sum(1)!=F[:,[30,33,36,39]].sum(1)
    return dict(raw=c,context=c&dist&g,witness=c&dist&h)
O={}
for yr in (2020,2021):
    m=years==yr;Y=y[m];B=base[m]>p[m];P=(arms['prefix'][m]>p[m]);Q=(arms['confirmation'][m]>p[m])
    C=choices(P,Q,B,X[m],ok[m]);hit=B==Y
    # Gate API has no outcome argument; fixed selection ignores outcomes.
    w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    O[yr]=dict(n=len(Y),baseline=float(w@hit),arms={})
    for n,z in C.items():
        fix=z&~hit;harm=z&hit;di=fix.astype(int)-harm.astype(int)
        num=np.stack([np.bincount(g,weights=di*Y),np.bincount(g,weights=di*~Y)],axis=1)
        O[yr]['arms'][n]=dict(changes=int(sum(z)),fix=int(sum(fix)),harm=int(sum(harm)),ba=float(w@(hit^z)), oracle=float(w@(hit|fix)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
print(json.dumps(O,indent=2))
