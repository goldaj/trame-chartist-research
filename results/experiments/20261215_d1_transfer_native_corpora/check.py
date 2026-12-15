import os,sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='b9a9d957a3b41140d24de160912fe93012defa2c005cb0753eebab1a9bbb6234'
s=raw.decode()
exec(compile(s[:s.index('\nO={}')],str(src),'exec'))
folder=Path(sys.argv[4]).resolve();twin=Path(sys.argv[5]).resolve()
sys.path.insert(0,str(folder.parent))
from research.token_grammar.wickchoir import read
from research.s3r_d1.compass_d1 import daily,cohort
from scipy.special import expit,logit
H=3600
ht,hx=read('H1',folder,H)
mask=ht<1640995200;ht,hx=ht[mask],hx[mask]
assert hashlib.sha256(ht.astype("<i8").tobytes()+hx.astype("<f8").tobytes()).hexdigest()=="bb273834004f506bf31118474e2c64ed73900c22b7b6d1f8ac4737fecd27d1f3"
dt,px=daily(ht-H,hx[:,3]);q=cohort(dt);P=px[:,-1];o=dt[q];t=dt[q+1];y=P[q+1]>P[q]
assert hashlib.sha256(twin.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(twin);J=np.searchsorted(t,j['t'])
assert np.array_equal(t[J],j['t']) and np.array_equal(y[J],j['y']) and np.array_equal(o[J],t[J]-86400)
b=j['additive'];p=j['prior']
F=[token(z,dt,P) for z in o];ok=np.array([v is not None for v in F]);X=np.array([v if v is not None else np.zeros(17) for v in F])
tr=ok&(o>=1483228800)&(t<1577836800);assert tr.sum()>1000
datasets['BTC']=(tr,ok,t,o,y,X)
origins=o[J];years=origins.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
assert np.all(ok[J][years>=2020])
A={'TWIN':b};D0={'TWIN':p}
for n,names in [('own',['BTC']),('others',[k for k in datasets if k!='BTC']),('pooled',list(datasets))]:
    for k,cols in [('base',list(range(5))),('word',list(range(11))),('rotate',[*range(5),*range(11,17)])]:
        f=fit(names,cols,X[J]);A[n+'_'+k]=f;D0[n+'_'+k]=.5
        A[n+'_'+k+'_overlay']=expit(logit(np.clip(b,1e-9,1-1e-9))+.25*logit(np.clip(f,1e-9,1-1e-9)));D0[n+'_'+k+'_overlay']=p
O={'train':{n:int(sum(k[0])) for n,k in datasets.items()}}
for yr in (2020,2021):
    m=years==yr;Y=y[J][m];base=(b[m]>p[m])==Y
    _,g=np.unique(origins[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    Z={}
    for n,z in A.items():
        w=z[m];threshold=D0[n];th=threshold[m] if np.ndim(threshold) else threshold
        hit=(w>th)==Y;di=hit.astype(int)-base.astype(int)
        num=np.stack([np.bincount(g,weights=di*Y),np.bincount(g,weights=di*~Y)],axis=1)
        Z[n]=dict(ba=float((hit[Y].mean()+hit[~Y].mean())/2),brier=float(np.square(w-Y).mean()),fix=int(sum(di==1)),harm=int(sum(di==-1)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    O[yr]=dict(n=int(sum(m)),scores=Z)
print(json.dumps(O,indent=2))
