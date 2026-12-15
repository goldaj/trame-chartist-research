from pathlib import Path
from hashlib import sha256
import sys
a0=Path(sys.argv[6])
assert sha256(a0.read_bytes()).hexdigest()=="a8ed3a708fa6f2747db6ec0e9b09e1ac57aac21fe93aa2b509a68a9de452a8ed"
pulse_source=a0.read_text()
exec(compile(pulse_source.split('\nres=dict(train=',1)[0],str(a0),'exec'))
def ba(q,P,Y):
    hit=(q>P)==Y
    return (hit[Y].mean()+hit[~Y].mean())/2
def rotate(n):
    W=F.copy()
    Z=(W[ok,10]+1j*W[ok,11])*np.exp(2j*np.pi*n/W[ok,12])
    W[ok,10]=Z.real;W[ok,11]=Z.imag
    return W
ans={}
for n in (1,6):
    W=rotate(n);q=apply(12,sc,w,W)
    if n==6:
        np.testing.assert_array_equal(q,R['phase_rotated'])
    changed=np.linalg.norm(W[:,10:12]-F[:,10:12],axis=1)>1e-10
    assert np.allclose(q[~changed],R['phase'][~changed],atol=1e-14)
    assert np.all((q[~changed]>p[~changed])==(R['phase'][~changed]>p[~changed]))
    r={}
    for yr in (2020,2021):
        m=o.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970==yr
        f=m&changed
        d=m&((q>p)!=(R['phase']>p))
        hit=(R['phase'][d]>p[d])==y[d]
        f0=ba(R['phase'][m],p[m],y[m])
        np.testing.assert_allclose(f0, {2020:.5271379563832397,2021:.5230759937175303}[yr],atol=1e-13)
        r[yr]=dict(n=int(m.sum()),changed_phase=int(f.sum()),changed_decision=int(d.sum()),
            true_right=int(hit.sum()),rotated_right=int((~hit).sum()),full_twin=ba(base[m],p[m],y[m]),full_true=f0,
            full_rotated=ba(q[m],p[m],y[m]),paired_true=ba(R['phase'][f],p[f],y[f]),paired_rotated=ba(q[f],p[f],y[f]),
            paired_twin=ba(base[f],p[f],y[f]))
    ans[n]=r
print(json.dumps(ans,indent=2))
