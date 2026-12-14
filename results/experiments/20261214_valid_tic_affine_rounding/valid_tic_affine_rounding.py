from fractions import Fraction as F
import json
# Values are in tenths of a billion dollars in the original releases.
DATA={
 'sm980_to_sm1009_long':([605,-30,247],[605,-29,250]),
 'sm980_to_sm1009_total':([789,1273,-134],[790,1271,-143]),
 'sm1009_to_sm1031_long':([-29,250,-1333],[-19,260,-1388]),
 'sm1009_to_sm1031_total':([1271,-143,3499],[1282,-133,3553])}
def bounds(x,y,e):
    lo=F(0);hi=None
    for i in range(len(x)):
        for j in range(len(x)):
            q=F(x[i]-x[j])+2*e
            r=F(y[i]-y[j])-2*e
            if q==0:
                if r>0:return None
            elif q>0:lo=max(lo,r/q)
            else:hi=r/q if hi is None else min(hi,r/q)
    return (lo,hi) if hi is None or (hi>0 and hi>=lo) else None

def main():
    assert bounds([0,5,10],[1,11,21],0)==(2,2)
    assert bounds([0,5,10],[1,18,21],F(1,2)) is None
    assert bounds([1,1,1],[0,0,0],F(1,2)) is not None
    out={}
    for k,(x,y) in DATA.items():
        a=bounds(x,y,0);b=bounds(x,y,F(1,2))
        out[k]=dict(x=x,y=y,exact_positive_affine=a is not None,rounding_compatible=b is not None,
                    alpha_range=None if b is None else [str(t) if t is not None else None for t in b])
    return out
if __name__=='__main__':print(json.dumps(main(),indent=2))
