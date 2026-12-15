import sys,json
from math import comb
from pathlib import Path
src=Path(sys.argv[4]).read_text()
assert '\nassert hashlib.sha256(pred.read_bytes())' in src
exec(compile(src.split('\nassert hashlib.sha256(pred.read_bytes())',1)[0],sys.argv[4],'exec'))
def pmf(N,K,n):
    support=range(max(0,n+K-N),min(n,K)+1)
    w=np.zeros(n+1);den=comb(N,n)
    for k in support:w[k]=comb(K,k)*comb(N-K,n-k)/den
    assert abs(sum(w)-1)<1e-12
    return w
np.testing.assert_allclose(pmf(4,2,2),np.array([1,4,1])/6)
assert hashlib.sha256(pred.read_bytes()).hexdigest()=='2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383'
j=np.load(pred);t=j['t'];o=t-D
assert len(t)==1826 and max(t)<END and np.all(o%D==0)
book=load_bs(2020)|load_bs(2021)
def input_(o):
    tt=[o-H-k*H for k in range(23,-1,-1)]
    if not all(j in book for j in tt):return 0,0,0
    assert tt[-1]==o-H
    r=np.asarray([np.log(book[j][1])-np.log(book[j][0]) for j in tt])
    u,v,_=encode(r)
    return int(np.sign(sum_np(r))),u,v
def sum_np(x):return np.sum(x)
def exact(o,y,base,eligible,f,weekend=False):
    a=eligible;err=base!=y
    assert np.all(~f|a)
    m=o.astype('datetime64[s]').astype('datetime64[M]').astype(int)
    day=(o//D+3)%7
    wk=np.ones(len(o),dtype=int) if not weekend else (day>=5).astype(int)
    mobile, fixed=0,0
    distributions=[];cnt=[]
    for s in (False,True):
        ds=np.array([1.]);n=0
        for key in np.unique(m):
            for w in np.unique(wk):
                h=a&(m==key)&(base==s)&(wk==w)
                N,K,r=int(sum(h)),int(sum(h&err)),int(sum(h&f))
                if not r:continue
                ds=np.convolve(ds,pmf(N,K,r));n+=r
                if N==r:fixed+=r
                else:mobile+=r
        distributions.append(ds);cnt.append(n)
    x,z=distributions
    u,v=np.indices((len(x),len(z)))
    Y=int(sum(y)); M=int(sum(~y))
    # If TWIN predicts down, a repaired day is up and a harmed day is down.
    scale=50/(Y*M)
    stat=((u+v)*(Y+M)-cnt[0]*Y-cnt[1]*M).ravel()
    f0=int(sum(f&err));h0=int(sum(f&~err))
    ind=(f0*(Y+M)-cnt[0]*Y-cnt[1]*M)
    wt=np.outer(x,z).ravel();assert abs(sum(wt)-1)<1e-10
    ix=np.argsort(stat);cs=np.cumsum(wt[ix]);qq=stat[ix][np.searchsorted(cs,[.05,.5,.95])]
    return dict(observed_gain_pp=ind*scale,repairs=f0,harms=h0,eligible=int(sum(eligible)),
      movable=mobile,locked=fixed,p_upper=float(wt[stat>=ind].sum()),null_pp_q=(qq*scale).tolist(),
      null_mean_pp=float((stat@wt)*scale))
O={}
expected={2020:((16,17),(11,17)),2021:((15,10),(17,15))}
for yr in (2020,2021):
    m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
    obs=o[m]; y=j['y'][m].astype(bool); p=j['prior'][m];q=j['additive'][m]
    net,a,r=np.asarray([input_(k) for k in obs]).T
    pred=q>p;eligible=(net!=0)&((net>0)==pred)&(p!=q)
    R={}
    for i,(name,z) in enumerate([('vote',a),('rotation',r)]):
        f=eligible&(z!=0);assert np.all(z[f]==-net[f])
        R[name]={k:exact(obs,y,pred,eligible,f,v) for k,v in [('month_sign',False),('month_sign_weekend',True)]}
        ez=R[name]['month_sign'];assert (ez['repairs'],ez['harms'])==expected[yr][i]
    O[yr]=R
print(json.dumps(O,indent=2))
