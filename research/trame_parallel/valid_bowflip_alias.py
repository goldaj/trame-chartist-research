"""Exact algebraic reduction of the D1-859 stopping rule, without fit or labels."""
from hashlib import sha256
from pathlib import Path
import numpy as np
import json
from research.token_grammar import bowflip_d1_859 as b
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read


def reduce(r, trapezoids):
    P,A=b.area(r)
    if trapezoids:
        A=A-P
    good=np.zeros(r.shape,bool)
    cur=P[:,3:]; old=A[:,1:-2]; d=r[:,2:-1]
    loop=(d*r[:,3:]==-1)
    assert (cur[loop]==P[:,1:-2][loop]).all()
    step=2*(cur+d)
    new=old+step
    np.testing.assert_array_equal(new[loop],A[:,3:][loop])
    good[:,3:]=loop&(old*new<0)
    return np.where(good.any(1),good.argmax(1)+1,0)


def verify(r):
    k=reduce(r,False)
    np.testing.assert_array_equal(k,b.scan(r))
    z=reduce(r,True)
    P,A=b.area(r)
    # Twice the integral of each piecewise-linear path is the sum of neighboring ordinates.
    linear=np.cumsum(P+np.pad(P[:,:-1],((0,0),(1,0))),axis=1)-np.arange(1,13)*P
    np.testing.assert_array_equal(linear,A-P)
    return np.bincount(k*13+z,minlength=169).reshape(13,13)


def describe(matrix):
    original=matrix.sum(1)
    corrected=matrix.sum(0)
    return dict(n=int(matrix.sum()),changed=int(matrix.sum()-np.trace(matrix)),
                original_only=int(matrix[1:,0].sum()),trapezoid_only=int(matrix[0,1:].sum()),
                original_even=int(original[2::2].sum()),ties=int(np.trace(matrix[1:,1:])),
                original=original.tolist(),trapezoid=corrected.tolist())


def main():
    allwords=np.zeros((13,13),dtype=int)
    for i in range(0,3**12,4096):
        u=(np.arange(i,min(3**12,i+4096))[:,None]//(3**np.arange(12)))%3-1
        allwords+=verify(u.astype(np.int8))
    f=Path("input");assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ts,x=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    end=np.arange(stamp("2017-01-01"),stamp("2022-01-01"),tr.DAY)-2*tr.DAY
    expect=end[:,None]-tr.H1*np.arange(23,-1,-1)
    ix=np.minimum(np.searchsorted(ts,expect),len(ts)-1)
    good=(ts[ix]==expect).all(1)&np.isfinite(x[ix]).all((1,2))
    r=x[ix[good]].reshape(-1,12,2,5)
    market=verify(np.sign(r[:,:,1,3]-r[:,:,0,0]).astype(np.int8))
    print(json.dumps(dict(synthetic=describe(allwords),market=describe(market),
                          n_market=int(good.sum()),source_sha256=tr.SOURCE,labels_loaded=False),indent=2))


if __name__=="__main__":
    main()
