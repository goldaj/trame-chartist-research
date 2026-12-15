from pathlib import Path
import numpy as np,sys,json,hashlib
H=3600
A=1/32
def load(path,h):
    p=Path(path);assert hashlib.sha256(p.read_bytes()).hexdigest()==h
    return dict(np.load(p))
c=load(sys.argv[1],'ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546')
m=load(sys.argv[2],'a23dff167ae199fe2df35e3f299819528f3eeed1ac97d9f0abc71e3b6bd81d01')
for k in ('t','y','prior','cut'):np.testing.assert_array_equal(c[k],m[k])
t=c['t'];o=t-H;y=c['y'].astype(bool);p=c['prior']; P=c['cut']; Q=m['min5']
assert len(t)==43800 and max(t)<1640995200 and np.all(o%H==0) and np.all(np.diff(o)>0)
def route(t,y,B,C,a):
    o=t-H; j=-1;post=.5
    output=np.zeros(len(y))
    def advance(w,n):return .5+(w-.5)*(1-2*a)**n
    for i,origin in enumerate(o):
        while j+1<i and t[j+1]<=origin-H:
            j+=1
            q=advance(post,1)
            k=q*(B[j] if y[j] else 1-B[j])
            l=(1-q)*(C[j] if y[j] else 1-C[j])
            post=float(np.clip(k/(k+l),1e-12,1-1e-12)) if k+l>0 else q
        assert j<0 or t[j]<=origin-H
        output[i]=advance(post,i-j)
    return output
W1=route(t,y,P,Q,A)
W0=route(t,y,P,Q,0.)
V=np.where(P>p,.8,.2);U=np.where(Q>p,.8,.2)
WD=route(t,y,V,U,A)
i=len(t)//2
changed=y.copy();changed[t>o[i]-H]=~changed[t>o[i]-H]
np.testing.assert_array_equal(W1[:i+1],route(t,changed,P,Q,A)[:i+1])
np.testing.assert_allclose(route(t,y,Q,P,A),1-W1,atol=1e-10,rtol=0)
B={'CUT':P,'min5':Q,'equal':.5*(P+Q),'share':W1*P+(1-W1)*Q,
   'static':W0*P+(1-W0)*Q,'binary_weight':WD*P+(1-WD)*Q}
def measure(m):
    Y=y[m];weights=np.where(Y,.5/sum(Y),.5/sum(~Y))
    base=(P[m]>p[m])==Y
    _,g=np.unique((o[m]+3*24*H)//(7*24*H),return_inverse=True)
    den=np.stack([np.bincount(g,weights=Y),np.bincount(g,weights=~Y)],1)
    rng=np.random.default_rng(20261215)
    ix=rng.integers(len(den),size=(2000,len(den)));ds=den[ix].sum(1)
    ix,ds=ix[(ds>0).all(1)],ds[(ds>0).all(1)]
    R={}
    for k,r in B.items():
        Z=r[m];h=(Z>p[m])==Y;diff=h.astype(int)-base.astype(int)
        num=np.stack([np.bincount(g,weights=diff*Y),np.bincount(g,weights=diff*~Y)],1)
        R[k]=dict(ba=float(weights@h),bits=float(-np.log2(np.clip(np.where(Y,Z,1-Z),1e-12,1)).mean()),
           brier=float(np.mean((Z-Y)**2)),fix=int(sum(diff==1)),harm=int(sum(diff==-1)),
           pp95=(100*np.quantile((num[ix].sum(1)/ds).mean(1),[.025,.975])).tolist())
    W={name:np.quantile(v[m],[.05,.5,.95]).tolist() for name,v in [('share',W1),('static',W0),('binary_weight',WD)]}
    return dict(n=int(sum(m)),weeks=len(den),arms=R,weight_cut_q=W)
yr=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
R={z:measure(yr==z) for z in (2020,2021)}
R['pooled']=measure(np.isin(yr,[2020,2021]))
print(json.dumps(R,indent=2))
