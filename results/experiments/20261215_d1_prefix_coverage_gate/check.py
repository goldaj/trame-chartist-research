import sys,hashlib,io,contextlib,tempfile,json
from pathlib import Path
import numpy as np
from scipy.special import logit
a,b=map(Path,sys.argv[1:3])
u=a.read_bytes();v=b.read_bytes()
assert hashlib.sha256(u).hexdigest()=="7232672c53ac26c546b5c0fb1e9762b1d21b4af220b7efe31bec9ef61ad1a2cf"
assert hashlib.sha256(v).hexdigest()=="273f8412722473f22fb2a69b166719e6ae87237dd6c2036bd6427f8f83ca6fe9"
s=v.decode();key="    hits=(pred>p[:,None])==y[:,None];"
assert key in s
s=s.replace(key,"    globals().update(bundle=(origin,y,p,q,obs,pred,mo)); return\n"+key)
z={'__name__':'__main__'}
with tempfile.TemporaryDirectory() as td:
    path=Path(td)/'extrema.py';path.write_text(s)
    sys.argv=[sys.argv[0],str(path)]
    u=u.replace(b'7243038d60f89d2c95cad4860c87554c4f74a832456871e4166fcf397f076a5f',hashlib.sha256(path.read_bytes()).hexdigest().encode())
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(u.decode(),str(a),'exec'),z)
o,y,p,b,obs,P,mo=z['bundle']; year=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
prior=year<=2018;c=P[:,3];v=obs[2][:,-1]!=0
w=np.where(y,.5/sum(y),.5/sum(~y));assert np.isclose(w@((c>p)==y),.5359691263942539,rtol=0,atol=1e-12)
margin=np.abs(logit(b)-logit(p));thr=np.median(margin[prior])
gates={'cert':v,'margin':v&(margin<thr)}
all_masks={'TWIN':np.zeros(len(y),bool),'full':np.ones(len(y),bool)}
for name,q in gates.items():
    t=q.copy()
    for m in np.unique(mo):
        k=mo==m;t[k]=np.roll(q[k],7);assert sum(t[k])==sum(q[k])
    all_masks[name]=q;all_masks[name+'_rotation']=t
R={}
for label,m in [('full',np.ones(len(y),bool)),('monitor',year>=2019)]:
    Y=y[m];q=b[m];prior=p[m];base=(q>prior)==Y
    ww=np.where(Y,.5/Y.sum(),.5/(~Y).sum());_,g=np.unique(mo[m],return_inverse=True)
    bs=np.stack([np.bincount(g,weights=~Y),np.bincount(g,weights=Y)],axis=1)
    pool=np.random.default_rng(20261213).integers(len(bs),size=(1000,len(bs)))
    den=bs[pool].sum(1)
    def score(v):
        B=np.stack([np.bincount(g,weights=v&~Y),np.bincount(g,weights=v&Y)],axis=1)
        return 100*(B[pool].sum(1)/den).mean(1)
    ref=score(base)
    R[label]={}
    for name,M in all_masks.items():
        a=np.where(M[m],c[m],q);good=(a>prior)==Y
        R[label][name]=dict(n=int(sum(M[m])),ba=float(ww@good),brier=float(np.mean((a-Y)**2)),
            fix=int(sum(good&~base)),harm=int(sum(~good&base)),CIpp=np.quantile(score(good)-ref,[.025,.975]).tolist())
print(json.dumps(dict(threshold=float(thr),scores=R),indent=2))
