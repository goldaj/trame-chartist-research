from fractions import Fraction as F
from itertools import product
def decode(p,t,a):
    assert 0<=p<=1 and 0<=t<=1 and 0<a<=1
    v=t+a*(p-t)
    return p>t,v
def at_time(p,t,events,origin):
    a=F(1)
    for received,weight in sorted(events):
        if received>origin:break
        a=weight
    return decode(p,t,a)
def brier(p,y):return sum((a-b)**2 for a,b in zip(p,y))/len(y)
def run():
    levels=[F(i,10) for i in range(11)]
    weights=(F(1,10),F(1,2),F(1))
    for p,t,a in product(levels,levels,weights):
        sig,v=decode(p,t,a)
        assert 0<=v<=1 and sig==(v>t) and (p==t)==(v==t)
    t=F(1,2)
    raw=[F(9,10),F(9,10),F(1,10),F(1,10)]
    p=[decode(x,t,F(1,2))[1] for x in raw]
    assert brier(p,[1,0,0,1])<brier(raw,[1,0,0,1])
    assert brier(p,[1,1,0,0])>brier(raw,[1,1,0,0])
    assert at_time(raw[0],t,[(2,F(1,2))],1)==decode(raw[0],t,F(1))
    assert at_time(raw[0],t,[(2,F(1,2)),(3,F(1,10))],2)==decode(raw[0],t,F(1,2))
    assert raw[0]>t and raw[0]-F(1,2)<t # signed shift switches
    for a in (F(0),F(2)):
        try:decode(raw[0],t,a)
        except AssertionError:pass
        else:raise AssertionError('invalid factor accepted')
    for y in ([1,0,0,1],[1,1,0,0]):
        print('Brier raw/shrunk',float(brier(raw,y)),float(brier(p,y)))
    print('363 fixtures, no decision change')
if __name__=='__main__':run()
