from pathlib import Path
import hashlib,sys,json
import numpy as np
p=Path(sys.argv[1]);assert hashlib.sha256(p.read_bytes()).hexdigest()=="26fcb607c5dd0cba91ae0bb109457950dcf1844b3a64cc2911c350be0095adfd"
s=p.read_text();argv=sys.argv;state={}
try:
    sys.argv=[sys.argv[0],*sys.argv[2:]]
    exec(compile(s[:s.index('old=cap(U)')],str(p),'exec'),state)
finally:sys.argv=argv
m,B,y,o,w,A,H,J,bad,U,g=map(state.get,('m','B','y','o','w','A','H','J','bad','U','g'))
phase=(H['P']['phase'][m]>g['p'])!=B
spot=(J['P']['spot'][m]>g['p'])!=B
menu=np.c_[A,phase].sum(1)
assert np.all((menu>0)==U) and sum(U&bad)==222
months=o.astype('datetime64[s]').astype('datetime64[M]')
_,ix=np.unique(months,return_inverse=True)
boot=np.random.default_rng(20261215).integers(ix.max()+1,size=(1200,ix.max()+1))
den=np.column_stack([np.bincount(ix,weights=~y),np.bincount(ix,weights=y)])[boot].sum(1)
def ba(v,m):
    return float((v[y&m].mean()+v[~y&m].mean())/2)
def stat(sel):
    d=np.where(sel,np.where(bad,1,-1),0)
    a=np.column_stack([np.bincount(ix,weights=d*~y),np.bincount(ix,weights=d*y)])
    return dict(n=int(sel.sum()),repair=int(sum(sel&bad)),harm=int(sum(sel&~bad)),
       corrected_mass_pp=float(100*sum(w[sel&bad])),delta=float(100*sum(w*d)),
       ci=np.quantile(100*(a[boot].sum(1)/den).mean(1),[.025,.975]).tolist(),
       half_delta=[100*ba(d,M) for M in (months<np.datetime64('2021-07'),months>=np.datetime64('2021-07'))])
assert stat(np.zeros(y.shape,dtype=bool))['ci']==[0.,0.]
R={}
for name,depth in [('five',menu),('six',menu+spot)]:
    R[name]=dict(histogram={str(i):stat(depth==i) for i in range(1,int(depth.max())+1)},
                 zero=int(sum(depth==0)),rules={str(i):stat(depth>=i) for i in (1,2,3)})
print(json.dumps(R,indent=2))
