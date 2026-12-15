import sys,hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609'
exec(compile(src.decode().split('\ndef load_bn(',1)[0],sys.argv[3],'exec'))
D=24*H
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
B={}
for yr in range(2017,2022):B.update(load_bs(yr))
def token(t,b):
    keys=list(range(t-24*H,t,H))
    assert keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([np.log(b[j][1]/b[j][0]) for j in keys]).reshape(8,3).sum(1)
    return r/max(np.abs(r).sum(),1e-12)
def elast(x,Z):
    c=np.full((9,9,len(Z)),np.inf);c[0,0]=0
    for i in range(1,9):
        for j in range(max(1,i-1),min(8,i+1)+1):
            c[i,j]=np.abs(x[i-1]-Z[:,j-1])+np.minimum(c[i-1,j-1],.02+np.minimum(c[i-1,j],c[i,j-1]))
    return c[8,8]
x=np.zeros(8);z=x.copy();x[2]=1;z[3]=1
assert elast(x,z[None,:])[0]<np.abs(x-z).sum()
fx={k*H:(1,1+k/100,2,.5) for k in range(1,25)};t0=25*H
np.testing.assert_equal(token(t0,fx),token(t0,{**fx,t0:(1,9,9,.5)}))
assert token(t0,{k:v for k,v in fx.items() if k!=24*H}) is None
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D;y=j['y'].astype(bool);p=j['prior'];base=j['additive']
assert len(t)==1826 and max(t)<END and np.all(o%D==0)
F=[token(k,B) for k in o];ok=np.array([v is not None for v in F]);F=np.array([v if v is not None else np.zeros(8) for v in F])
tr=ok&(t<1577836800)
Z=F[tr];Y=y[tr];assert len(Z)>1000
perm=np.random.default_rng(20261215).permutation(8)
choices={k:[None]*len(o) for k in ('fixed','elastic','permuted')}
arms={'TWIN':base}
for k in choices:arms[k]=base.copy()
for i in np.flatnonzero(ok&~tr):
    if o[i]<1577836800:continue
    for name,q in [('fixed',np.abs(F[i]-Z).sum(1)),('elastic',elast(F[i],Z)),('permuted',elast(F[i,perm],Z[:,perm]))]:
        ids=np.argsort(q,kind='stable')[:32]
        choices[name][i]=tuple(sorted(ids))
        v=(sum(Y[ids])+16*Y.mean())/48
        arms[name][i]=expit(logit(base[i])+.25*(logit(v)-logit(Y.mean())))
out=dict(n_train=int(sum(tr)),permutation=perm.tolist(),source_pins=PINS,years={})
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    YY=y[m];bb=(base[m]>p[m])==YY
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=YY),np.bincount(g,weights=~YY)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    S={}
    for k,W in arms.items():
        w=W[m];hit=(w>p[m])==YY;diff=hit.astype(int)-bb.astype(int)
        num=np.stack([np.bincount(g,weights=diff*YY),np.bincount(g,weights=diff*~YY)],axis=1)
        S[k]=dict(ba=float((hit[YY].mean()+hit[~YY].mean())/2),brier=float(np.square(w-YY).mean()),
                  fix=int(sum(diff==1)),harm=int(sum(diff==-1)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    out['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),
      changed_neighborhood=int(sum(choices['fixed'][i]!=choices['elastic'][i] for i in np.flatnonzero(m))),scores=S)
print(json.dumps(out,indent=2))
