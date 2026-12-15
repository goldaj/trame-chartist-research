import sys,hashlib
from pathlib import Path
src=Path(sys.argv[3]).read_bytes().rstrip(b'\n')+b'\n'
assert hashlib.sha256(src).hexdigest()=='fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609'
exec(compile(src.decode().split('\ndef load_bn(',1)[0],sys.argv[3],'exec'))
from scipy.optimize import minimize
D=24*H
PINS.update({2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c'})
B={}
for yr in range(2017,2022):B.update(load_bs(yr))
def token(t,b):
    keys=list(range(t-24*H,t,H))
    assert keys[-1]==t-H
    if not all(j in b for j in keys):return None
    r=np.asarray([np.log(b[j][1]/b[j][0]) for j in keys]).reshape(4,6)
    return np.r_[r.sum(1),abs(r).sum(1)]
def labs(t,b):
    keys=[t+k*H for k in (0,4,12,24)]
    if not all(j in b for j in keys):return None
    p=np.asarray([b[k][1] for k in keys])
    return p[1:]>p[0]
fx={k*H:(1,1+k/100,2,.5) for k in range(1,25)};t0=25*H
np.testing.assert_equal(token(t0,fx),token(t0,{**fx,t0:(1,9,9,.5)}))
assert token(t0,{k:v for k,v in fx.items() if k!=24*H}) is None
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D;y=j['y'].astype(bool);p=j['prior'];base=j['additive']
assert len(t)==1826 and max(t)<END and np.all(o%D==0)
Y=[labs(k,B) for k in o];valid=np.array([v is not None for v in Y]);L=np.array([v if v is not None else [False]*3 for v in Y])
np.testing.assert_equal(L[valid,2],y[valid])
F=[token(k,B) for k in o];ok=np.array([v is not None for v in F]);F=np.array([v if v is not None else np.zeros(8) for v in F])
tr=ok&valid&(t<1577836800)
X=(F-F[tr].mean(0))/F[tr].std(0);Z=X[tr];Y=L[tr];M=o[tr].astype('datetime64[s]').astype('datetime64[M]')
W=Y.copy();rng=np.random.default_rng(20261215)
for q in np.unique(M):
    for yn in (False,True):
        k=np.flatnonzero((M==q)&(Y[:,2]==yn));W[k,:2]=W[rng.permutation(k),:2]
np.testing.assert_equal(W[:,2],Y[:,2])
def fit(Y,weights):
    n=Y.shape[1];pw=np.asarray(weights)
    def loss(a):
        s=a[n:];q=a[:n]+(Z@s)[:,None]
        err=(expit(q)-Y)*pw
        v=np.mean((np.logaddexp(0,q)-Y*q)@pw)+.03*(s@s)
        return v,np.r_[err.mean(0),Z.T@err.sum(1)/len(Z)+.06*s]
    r=minimize(loss,np.zeros(n+8),jac=True,method='BFGS',tol=1e-10)
    assert r.success or np.linalg.norm(r.jac)<1e-7
    return (X@r.x[n:])+r.x[n-1]
P={'TWIN':base}
for name,Y0,w in [('mono',Y[:,2:],(1.,)),('aux',Y,(.25,.25,.5)),('null',W,(.25,.25,.5))]:
    z=fit(Y0,w);q=base.copy()
    q[ok]=expit(logit(q[ok])+.25*(z[ok]-logit(y[tr].mean())))
    P[name]=q
ours={'n_train':int(sum(tr)),'days_matching_all_target_hours':int(sum(valid)),'aux_label_agreement_train':[float(np.mean(Y[:,i]==Y[:,2])) for i in [0,1]],'years':{}}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    YY=y[m];base_hit=(base[m]>p[m])==YY
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    den=np.stack([np.bincount(g,weights=YY),np.bincount(g,weights=~YY)],axis=1)
    ix=np.random.default_rng(20261215).integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    S={}
    for k,W in P.items():
        w=W[m];hit=(w>p[m])==YY;diff=hit.astype(int)-base_hit.astype(int)
        num=np.stack([np.bincount(g,weights=diff*YY),np.bincount(g,weights=diff*~YY)],axis=1)
        S[k]=dict(ba=float((hit[YY].mean()+hit[~YY].mean())/2),brier=float(np.square(w-YY).mean()),
                  fix=int(sum(diff==1)),harm=int(sum(diff==-1)),ci_pp=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    ours['years'][yr]=dict(n=int(sum(m)),qualified=int(sum(m&ok)),scores=S)
print(json.dumps(ours,indent=2))
