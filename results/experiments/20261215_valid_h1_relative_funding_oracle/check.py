import os,sys,hashlib
from pathlib import Path
import numpy as np,json
args=[str(Path(s).resolve()) for s in sys.argv]
sizesrc=args[1];fund=args[2]
os.chdir(args[3])
sys.path.insert(0,args[3])
def read(path,h,args0,transform):
    q=Path(path).read_bytes()
    assert hashlib.sha256(q).hexdigest()==h
    sys.argv=args0.copy();d={}
    exec(compile(transform(q.decode()),path,'exec'),d);return d
core=[args[0],"input","exotic54/private_predictions.npz",sizesrc]
V=read(args[4],'1b823b61b77880f109ff794020e852b34ae97f3fb69b5bd4426b295cf7fbb568',core+[args[5]],lambda s:s.split('\ns=a0[a0.index("out=',1)[0])
parse=lambda s:s.replace("exec(compile(a,sys.argv[3],'exec'))","exec(compile(a.split(\"out={'n_train'\",1)[0],sys.argv[3],'exec'))")
F=read(args[6],'29f6559c0b40a0a3e6de1e6d6357fe0fcf7429cfc5162bb201972c6e26aa51d6',core,parse)
A=read(args[7],'b5e2dc7d1fa6199751be6fcf13fc0d9b09bfcb71860ac6c34ed63e56e09e2beb',core,parse)
S=read(fund,'6c0e3b6a425fe7585c2ae4844c7666900bb0cafd891a615d806e507e1e23bc21',core,lambda s:s.split('print(json.dumps',1)[0])
for z in (F,A):
    for k in ('t','o','y','p','base'):np.testing.assert_equal(V[k],z[k])
m=V['years']==2021;t=V['t'][m];o=V['o'][m];y=V['y'][m];p=V['p'][m];base=V['base'][m]
assert len(t)==8759 and max(t)<1640995200 and np.array_equal(t-o,np.full(t.size,3600))
for a,b in [('targets',t),('y',y),('prior',p),('base',base)]:np.testing.assert_equal(S[a][S['test']],b)
w=np.where(y,.5/sum(y),.5/sum(~y));assert abs(w.sum()-1)<1e-12
Q=np.stack([z[m]>p for z in V['arms'].values()]+[z['arms'][k][m]>p for z,k in [(F,'fifo'),(F,'lifo'),(A,'activity'),(A,'hybrid')]]).T
old=(Q==y[:,None]).any(1)
b=base>p; assert np.all(old|(b!=y))
arms={k:x>p for k,x in S['preds'].items()}
def stats(g):
    old0=(Q[g]==y[g,None]).any(1)
    w0=np.where(y[g],.5/sum(y[g]),.5/sum(~y[g]))
    corr={k:(v[g]==y[g]) for k,v in arms.items()}
    new=~old0&~corr['age']&~corr['btc']&~corr['delayed']&corr['cross']
    return dict(n=int(sum(g)), unique_menu=int(len(np.unique(Q[g].T,axis=0))),oracle_old=float(w0@old0),
        oracle_with_controls=float(w0@(old0|corr['age']|corr['btc']|corr['delayed'])),
        new_cross_alone=int(sum(corr['cross']&~old0)), new_cross_after_controls=int(sum(new)),new_cross_after_controls_pp=float(100*w0@new),
        cross_fixes=int(sum(corr['cross']&~corr['base'])),cross_harms=int(sum(~corr['cross']&corr['base'])),
        causal_ba={k:float(w0@v) for k,v in corr.items()})
print(json.dumps({k:stats(j) for k,j in [('2021',np.ones_like(y)),('S1',o<1625097600),('S2',o>=1625097600)]},indent=2))
