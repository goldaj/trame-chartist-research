import sys,hashlib
from pathlib import Path
src=Path(sys.argv.pop(1));raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='fb6ff8a4de176ae1ff5b3d6759b48d19e50a6d2684e916aee958e08f8ea1440b'
s=raw.decode()
p=s[s.index("assert sha(p0)"):].replace('np.zeros(20)','np.zeros(14)').replace('X[tr,:19]','X[tr,:13]').replace('X[:,:19]','X[:,:13]').replace('for yr in (2019,2020):','for yr in (2019,2020,2021):').replace("('ten',range(3)),('bag',range(11)),('word',range(15)),('matched',[*range(11),*range(15,19)])","('fx',range(5)),('bag',range(9)),('word',range(11)),('matched',[*range(9),11,12])").replace('W[:,11:15]!=W[:,15:19]','W[:,9:11]!=W[:,11:13]')
exec(compile(s[:s.index('assert sha(a)')],str(src),'exec'))
assert sha(a)=='627a175c9b4466e0976300cd289a51320f476c0d2445931315cb21046d7455a2'
Q={}
with a.open() as f:
    q=csv.DictReader(f);assert q.fieldnames==['observation_date','DEXUSEU']
    for row in q:
        d0=int(np.datetime64(row['observation_date'],'s').astype(int))
        assert d0<1640995200 and d0 not in Q
        r=row['DEXUSEU']
        if r not in ('','N/A','NA','.'):
            assert float(r)>0
            Q[d0]=float(r)
K=np.array(sorted(Q));P=np.array([Q[k] for k in K])
def word(R,G):
    G0=np.roll(G,1)
    assert np.array_equal(np.sort(G),np.sort(G0))
    return np.r_[G.sum(),(G>1).sum(),G[-1],G.max(),R@G,np.abs(R)@G,R@G0,np.abs(R)@G0]
def token(o,K,P):
    t=o-7*D;i=np.searchsorted(K,t,side='right')-1
    if i<4 or t-K[i]>4*D:return None
    d=K[i];assert d<=t<o
    W=P[i-4:i+1]
    G=np.diff(K[i-4:i+1])//D;R=np.diff(np.log(W))*100
    assert (G>=1).all()
    return np.r_[(t-d)/D,R,word(R,G),d]
a0=word(np.array([1.,-2,-1,3]),np.array([3,1,1,1]))
assert a0[4]!=a0[6]
o0=int(np.datetime64('2020-07-14','s').astype(int))
j=(K<o0);np.testing.assert_equal(token(o0,K[j],P[j]),token(o0,K,P))
exec(compile(p,str(src),'exec'))
