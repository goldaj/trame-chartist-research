from fractions import Fraction as F
def s(x):return int(x>1)-int(x<1)
def encode(prices,start,end,origin,delay=1):
    assert start<end
    if end+delay>origin or any(i not in prices for i in range(start,end+1)):return None
    a,m,b=(F(prices[i]) for i in (start,max(start,end-24),end))
    assert min(a,m,b)>0
    early,late=m/a,b/m
    assert early*late==b/a
    return (s(early),s(late),s(b/a),end-start),early,late
def main():
    p={i:(100 if i<48 else 80 if i<72 else 88) for i in range(75)}
    out=encode(p,0,72,73)
    assert out==((-1,1,-1,72),F(4,5),F(11,10))
    assert encode(p,48,72,73)==((0,1,1,24),F(1),F(11,10))
    for scale in (2,3,100):
        assert encode({t:x*scale for t,x in p.items()},0,72,73)==out
    assert encode(p,0,72,72) is None
    assert encode({t:x for t,x in p.items() if t!=24},0,72,73) is None
    assert encode(p|{74:99999},0,72,73)==out
    assert encode(p,71,72,73)[0]==(0,1,1,1)
    print('72 h: total down, final 24 h up; 24 h and shorter masks, gaps and timing checked')
if __name__=='__main__':main()
