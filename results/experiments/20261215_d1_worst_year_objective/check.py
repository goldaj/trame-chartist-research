from pathlib import Path
from hashlib import sha256
import sys
pins=['fa85fdf96b2570cca7f8bcba765fb4d4dd661c25e794a05d72b68cce3dd6b609',
      '6158fe061129ad2054d7eedc92fa219d77f36dc8664ea1baca4c8ea9a0518d8b',
      '8ff49e9b56d418dd7512d191a9d48a3f8419c5b28aef458be0b8863f95b7d002']
for loc,pin in zip(sys.argv[3:6],pins):
    assert sha256(Path(loc).read_bytes()).hexdigest()==pin
parent_source=Path(sys.argv[5]).read_text()
exec(compile(parent_source.split('\ndef label(',1)[0],sys.argv[5],'exec'))
from scipy.optimize import minimize,check_grad
from scipy.special import logsumexp,softmax
assert sha256(pred.read_bytes()).hexdigest()=="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
j=np.load(pred);t=j['t'];o=t-D;y=j['y'].astype(bool);p=j['prior'];base=j['additive']
assert len(t)==1826 and t.max()<END and np.all(o%D==0)
o0=1577836800
j0=features(o0,B)
toy={i:s for i,s in B.items() if o0-24*H<=i<=o0-H}
toy[o0]=(1e-8,1e15,1e15,1e-8)
np.testing.assert_equal(features(o0,toy),j0)
U=[features(a,B) for a in o]
ok=np.array([f is not None for f in U])
X=np.asarray([u if u is not None else np.zeros(8) for u in U])
yr=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
tr=ok&(t<o0)&(yr>=2017)
groups=(2017,2018,2019)
assert all((tr&(yr==k)).sum()>300 for k in groups)
sc=StandardScaler().fit(X[tr]);A=np.c_[np.ones(len(X)),sc.transform(X)]
def fit(Y,nm):
    def risk(q):
        vals=[];grad=[]
        for k in groups:
            m=tr&(yr==k);X0=A[m];u=Y[m]
            w=np.where(u,.5/sum(u),.5/sum(~u))
            l=X0@q
            vals.append(w@(np.logaddexp(0,l)-u*l))
            grad.append(X0.T@(w*(expit(l)-u)))
        return np.array(vals),np.stack(grad)
    def f(q):
        val,gr=risk(q)
        if nm=='worst':
            a=.02*(logsumexp(val/.02)-np.log(3))
            b1=softmax(val/.02)@gr
        elif nm=='pooled_year':
            a=val.mean(); b1=gr.mean(0)
        else:
            assert nm=='recent'
            a=val[-1];b1=gr[-1]
        damp=q.copy();damp[0]=0
        return float(a+.03*(damp@damp)), b1+.06*damp
    assert check_grad(lambda q:f(q)[0],lambda q:f(q)[1],np.linspace(-.15,.15,9))<1e-6
    m=minimize(f,np.zeros(9),method='BFGS',jac=True,tol=1e-9)
    assert m.success or np.linalg.norm(m.jac)<1e-7
    loss,_=risk(m.x)
    q=base.copy()
    q[ok]=expit(logit(base[ok])+.25*(A[ok]@m.x-m.x[0]))
    return q,loss,softmax(loss/.02)
nms=['pooled_year','worst','recent']
Q={};out=dict(train_counts=[int((tr&(yr==k)).sum()) for k in groups],fit={},years={})
for nm in nms:
    q,z,w=fit(y,nm);Q[nm]=q
    np.testing.assert_equal(q,fit(np.where(o>=o0,~y,y),nm)[0])
    out['fit'][nm]=dict(group_loss=z.tolist(),softmax_loss_weights=w.tolist())
for k in (2020,2021):
    m=yr==k;Y=y[m];P=p[m];B0=base[m];h=(B0>P)==Y
    w=np.where(Y,.5/sum(Y),.5/sum(~Y))
    _,g=np.unique(o[m].astype('datetime64[s]').astype('datetime64[M]'),return_inverse=True)
    b=np.random.default_rng(20261215).integers(g.max()+1,size=(4096,g.max()+1))
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],axis=1)[b].sum(1)
    r=dict(n=len(Y),qualified=int((m&ok).sum()),twin=float(w@h),twin_brier=float(np.square(B0-Y).mean()))
    for nm in Q:
        q=Q[nm][m]; hit=(q>P)==Y
        d=hit.astype(int)-h.astype(int)
        num=np.stack([np.bincount(g,weights=d*Y),np.bincount(g,weights=d*~Y)],axis=1)[b].sum(1)
        r[nm]=dict(ba=float(w@hit),brier=float(np.square(q-Y).mean()),repair=int(sum(d==1)),
                    harm=int(sum(d==-1)),pp95=(100*np.quantile((num/den).mean(1),[.025,.975])).tolist())
    out['years'][k]=r
print(json.dumps(out,indent=2))
