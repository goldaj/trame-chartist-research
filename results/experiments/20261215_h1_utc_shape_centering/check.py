from pathlib import Path
import sys
import hashlib
src=Path(sys.argv[1])
assert hashlib.sha256(src.read_bytes()).hexdigest()=="c9e104079cb0510a66f94f5f5da0c525135f02dc4524d68b17709dbd31bf1f03"
s=src.read_text()
a=s.index('def graph');b=s.index('    f=Path("exotic54')
s=s[:a]+'''def grams(a):
    return np.c_[a[:,-1]-a[:,0],np.ptp(a,axis=1),np.abs(np.diff(a,axis=1)).mean(1),a.std(1),
        (a[:,:-1]>a[:,-1,None]).mean(1)]
def center(f,h,T):
    means=np.stack([f[T&(h==k)].mean(0) for k in range(24)])
    a=f-means[h]
    for k in range(24):np.testing.assert_allclose(a[T&(h==k)].mean(0),0,atol=1e-10)
    oh=np.eye(24)[h]
    np.testing.assert_allclose(a+oh@means,f,rtol=0,atol=1e-13)
    return dict(raw=f,utc=a,shift=f-means[(h-3)%24],raw_dummy=np.c_[f,oh[:,1:]],utc_dummy=np.c_[a,oh[:,1:]])
def main():
    h=np.tile(np.arange(24),2)
    a=np.c_[h,h*h].astype(float)
    c=center(a,h,np.ones(len(h),bool))
    np.testing.assert_equal(c['utc'],0)
    assert np.any(c['shift']!=0)
'''+s[b:]
s=s.replace("F=grams(np.log(A))","raw=grams(np.log(A));h=(o//H)%24")
s=s.replace("        P={'CUT':q.copy()}","        F=center(raw,h,T)\n        P={'CUT':q.copy()}")
s=s.replace("ci_reflection=ci(h,M['reflection']),ci_common=ci(h,M['common'])","ci_shift=ci(h,M['shift']),ci_raw=ci(h,M['raw']),ci_raw_dummy=ci(h,M['raw_dummy'])")
s=s.replace("different_common=int(sum(h!=M['common'])),","different_raw=int(sum(h!=M['raw'])),")
s=s.replace("changed_graph=int(sum(np.any(F['geometry'][E,5:]!=F['reflection'][E,5:],1)))","different_dummy=int(sum(M['raw_dummy']!=M['utc_dummy'])),raw_center_delta=float(np.max(abs(P['raw_dummy'][m]-P['utc_dummy'][m])))")
# The skeleton names correctness vectors h. Keep the UTC hour vector distinct.
s=s.replace("raw=grams(np.log(A));h=(o//H)%24","raw=grams(np.log(A));hour=(o//H)%24").replace("F=center(raw,h,T)","F=center(raw,hour,T)")
exec(compile(s,str(src),'exec'))
