from itertools import product
from dataclasses import dataclass
@dataclass(frozen=True)
class Event:
    tick:int
    received:int
    segment:str|None
def sig(x):return int(x>0)-int(x<0)
def word(a,b,origin,s=3,u=1):
    if max(a.received,b.received)>origin:return None
    d=b.tick-a.tick
    common=a.segment is not None and a.segment==b.segment
    radius=2*u if common else 2*(s+u)
    return sig(d) if abs(d)>radius else 0
def run():
    n={}
    for common in (False,True):
        n[common]=0
        for d in range(-12,13):
            a=Event(50,90,'X')
            b=Event(50+d,91,'X' if common else 'Y')
            v=word(a,b,91)
            n[common]+=bool(v)
            assert word(a,b,90) is None
            assert word(b,a,91)==-v
            assert word(Event(a.tick+8,a.received,a.segment),Event(b.tick+8,b.received,b.segment),91)==v
            allowed={sig(d+sb-sa+ub-ua) for sa,sb,ua,ub in product((-3,3),(-3,3),(-1,1),(-1,1))
                     if not common or sa==sb}
            assert v==(next(iter(allowed)) if len(allowed)==1 else 0)
    assert word(Event(10,20,None),Event(14,22,None),22)==0
    assert word(Event(10,20,'X'),Event(14,23,'X'),22) is None
    print('guaranteed of 25: independent',n[False],'common',n[True])
if __name__=='__main__':run()
