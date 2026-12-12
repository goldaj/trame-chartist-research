from fractions import Fraction as F

def factor(A,B,left1,right1,left2,right2,origin):
    u,v=max(left1,left2), min(right1,right2)
    if v<=u:return None
    def ratios(q,left,right):
        ends=(left,u,v,right)
        if any(t not in q or not t<=q[t][1]<=origin or q[t][0]<=0 for t in ends):
            return None
        vals=[F(q[t][0]) for t in ends]
        return tuple(y/x for x,y in zip(vals,vals[1:]))
    a=ratios(A,left1,right1);b=ratios(B,left2,right2)
    if a is None or b is None:return None
    sync=a[1]/b[1]
    raw=a[0]*sync*a[2]/(b[0]*b[2])
    assert raw==F(A[right1][0],A[left1][0])/F(B[right2][0],B[left2][0])
    return sync,raw,a[0],a[2],b[0],b[2]

if __name__=="__main__":
    btc={0:(80,0),2:(100,2),4:(102,4),6:(55,6)}
    gold={2:(100,2),4:(98,4),6:(140,6)}
    k=factor(btc,gold,0,4,2,6,6)
    assert k[0]==F(51,49)>1>k[1]==F(51,56)
    k2=factor(gold,btc,2,6,0,4,6)
    assert k2[:2]==tuple(1/x for x in k[:2])
    assert factor({t:(v*17,r) for t,(v,r) in btc.items()},gold,0,4,2,6,6)==k
    assert factor(btc,gold,0,4,4,6,6) is None
    assert factor(btc,gold,0,2,4,6,6) is None
    assert factor(btc,gold,0,4,2,6,5) is None
    assert factor(btc,{2:(100,2),6:(140,6)},0,4,2,6,6) is None
    assert factor(btc|{12:(10,12)},gold|{17:(10000,17)},0,4,2,6,6)==k
    print(k[:2], "8 checks passed")
