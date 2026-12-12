def token(nom, tips, editions, t):
    n,nat=nom; r,rat=tips
    if max(nat,rat)>t:return None
    known=[e for e in editions if e[0]<=t]
    if not known:return None
    assert all(known[i-1][0]<known[i][0] for i in range(1,len(known)))
    pub,e,h=known[-1]
    prior=known[-2] if len(known)>1 else None
    rev=e-prior[1] if prior is not None and h==prior[2] else None
    c=n-r; x=n-e
    assert x-r==c-e
    return (n,r,c,e,c-e,rev,pub,h)

def compare(a,b):
    if a is None or b is None:return None
    dc=b[2]-a[2]
    de=b[3]-a[3] if a[7]==b[7] else None
    if de is not None:assert b[4]-a[4]==dc-de
    return dc,de,b[4]-a[4]

if __name__=="__main__":
    e=[(2,220,2020),(10,230,2020),(20,230,2020),(30,240,2021)]
    f=lambda n,r,t:token((n,1),(r,1),e,t)
    assert f(150,-100,1) is None
    assert compare(f(150,-100,2),f(180,-70,9))==(0,0,0)
    assert compare(f(150,-100,9),f(150,-100,10))==(0,10,-10)
    assert compare(f(150,-100,9),f(160,-100,10))==(10,10,0)
    assert compare(f(150,-100,19),f(150,-100,20))==(0,0,0)
    assert f(150,-100,29)[5]==0 and f(150,-100,30)[5] is None
    assert compare(f(150,-100,29),f(150,-100,30))==(0,None,-10)
    assert token((150,11),(-100,8),e,10) is None
    assert token((150,1),(-100,1),e[:1],9)==f(150,-100,9)
    print("9 controls passed")
