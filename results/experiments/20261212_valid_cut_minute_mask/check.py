from pathlib import Path
from hashlib import sha256
import numpy as np
from research.s3r_exotic import cut,cushion,pivot
def pipeline(mt,mp,ts,c):
    a,m=cushion.describe(ts,c,mt,mp)
    b,f=pivot.describe(ts,c,mt,mp)
    np.testing.assert_array_equal(m,f)
    v,n=cut.suffix(ts+7200,a['cushion'],cut.align(ts,mt,mp),
                   np.arange(len(ts))<2,np.arange(len(ts))>=2)
    return {**v,'pivot':b['whole']},m,n
def main():
    for m in (cut,cushion,pivot):
        print(m.__name__,sha256(Path(m.__file__).read_bytes()).hexdigest())
    ts=np.arange(4)*3600
    mt=np.arange(4*60)*60
    mp=100*np.exp(np.cumsum(np.random.default_rng(20261212).normal(0,.0001,len(mt))))
    close=mp[59::60].copy()
    a,good,_=pipeline(mt,mp,ts,close)
    assert good.all()
    for pos in range(120,180):
        keep=np.arange(len(mt))!=pos
        b,ok,_=pipeline(mt[keep],mp[keep],ts,close)
        assert np.array_equal(ok,[1,1,0,1])
        for k in a:
            assert not b[k][2].any()
            np.testing.assert_array_equal(b[k][[0,1,3]],a[k][[0,1,3]])
    wrong=close.copy();wrong[2]*=np.exp(.0002)
    b,ok,_=pipeline(mt,mp,ts,wrong)
    assert np.array_equal(ok,[1,1,0,1])
    for k in a:assert not b[k][2].any()
    for mul in (.001,.5,2,1000):
        warped=mp.copy();warped[180:]*=mul
        b,ok,_=pipeline(mt,warped,ts,np.r_[close[:3],close[3]*mul])
        assert ok[2]
        for k in a:np.testing.assert_array_equal(b[k][2],a[k][2])
    t=np.arange(100)*3600
    q=np.arange(100)%6+4
    tr=t<40*3600
    before=cut.lengths(t,q,tr)
    q[~tr]+=np.arange((~tr).sum())%20
    after=cut.lengths(t,q,tr)
    for a,b in zip(before,after):np.testing.assert_array_equal(a,b)
    print('60 trous, 1 divergence, 4 mutations et témoins TRAIN seuls : conformes')
if __name__=='__main__':main()
