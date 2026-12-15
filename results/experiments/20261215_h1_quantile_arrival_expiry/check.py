from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text().replace('np.arange(-23,1)','np.arange(-24,1)')
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def rates(x):
    def q(v):return np.quantile(v,[.25,.75],axis=1,method='linear').T
    P=q(x[:,:-1]);C=q(x[:,1:-1]);T=q(x[:,1:]);U=q(x)
    arrival=.5*(T-C+U-P);expiry=.5*(C-P+T-U)
    np.testing.assert_allclose(arrival+expiry,T-P,rtol=0,atol=1e-14)
    d=np.maximum(np.ptp(x,axis=1,keepdims=True),1e-12)
    return (T-P)/d,(arrival-expiry)/d
def grams(x):
    a=x[:,1:]
    f=np.c_[a[:,-1]-a[:,0],np.ptp(a,axis=1),np.abs(np.diff(a,axis=1)).mean(1),a.std(1),
        (a[:,:-1]>a[:,-1,None]).mean(1)]
    k,g=rates(x)
    return dict(common=f,net=np.c_[f,k],split=np.c_[f,k,g],absolute=np.c_[f,k,abs(g)])
def main():
    a=np.r_[0,np.arange(1,24),0][None,:]
    u,v=rates(a);np.testing.assert_equal(u,0)
    assert np.any(v!=0)
    for x in rates(np.ones((1,25))):np.testing.assert_equal(x,0)
'''+s[b:]
s=s.replace("ci_reflection=ci(h,M['reflection'])","ci_absolute=ci(h,M['absolute']),ci_net=ci(h,M['net'])")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","cancelled_but_nonzero=int(sum(np.any((abs(F['split'][E,-4:-2])<1e-12)&(abs(F['split'][E,-2:])>1e-12),axis=1)))")
exec(compile(s,str(src),'exec'))
