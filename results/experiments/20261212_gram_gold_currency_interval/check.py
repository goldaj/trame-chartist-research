from fractions import Fraction as F
from itertools import product
def sign(x):return int(x>1)-int(x<1)
def classify(x,b0,a0,b1,a1):
    assert 0<b0<=a0 and 0<b1<=a1
    lower=x*b0/a1;upper=x*a0/b1
    return 1 if lower>1 else -1 if upper<1 else 0
def at_pair(quotes,k,origin,max_age):
    fresh={(obs,recv):(bid,ask) for obs,recv,bid,ask in quotes if recv<=origin and obs<=k and (k-obs)<=max_age}
    return fresh[max(fresh)] if fresh else None
def emit(x,quotes,k0,k1,o,max_age=0):
    assert k0<k1<=o
    a=at_pair(quotes,k0,o,max_age);b=at_pair(quotes,k1,o,max_age)
    return classify(x,*a,*b) if a and b else None
def main():
    q=[F(100+i,100) for i in range(-2,3)]
    d=range(5)
    books=[(q[i],q[j]) for i,j in product(d,d) if i<=j]
    N=cert=parrev=midrev=amb=mid_amb=0
    for x,(b0,a0),(b1,a1) in product(q,books,books):
        u=classify(x,b0,a0,b1,a1);N+=1;cert+=bool(u);amb+=not u
        # Invert bid/ask as a pair, then normalize the inverse market back to USD/USDT.
        inv0=(1/a0,1/b0);inv1=(1/a1,1/b1)
        assert u==classify(x,1/inv0[1],1/inv0[0],1/inv1[1],1/inv1[0])
        assert u==classify(x,b0*10,a0*10,b1*10,a1*10)
        assert classify(1/x,b1,a1,b0,a0)==-u
        mid_amb+=not u and bool(sign(x*(b0+a0)/(b1+a1)))
        if u:
            assert all(sign(x*v/w)==u for v,w in product((b0,a0),(b1,a1)))
            parrev+=sign(x)*u==-1
            midrev+=sign(x*(b0+a0)/(b1+a1))*u==-1
    quote=[(10,11,F(1),F(1)),(20,21,F(101,100),F(102,100))]
    assert emit(F(1),quote,10,20,20) is None
    assert emit(F(1),quote,10,20,21)==emit(F(1),quote+[(20,25,F(1),F(1))],10,20,21)==-1
    assert emit(F(1),quote,10,22,22) is None
    print('fixtures',N,'guaranteed',cert,'indeterminate',amb,'strict reversals parity/mid',parrev,midrev,'midpoint signs without guarantee',mid_amb)
if __name__=='__main__':main()
