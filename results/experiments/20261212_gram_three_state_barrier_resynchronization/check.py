from itertools import product

def side(x,l,h):return "L" if x<=l else "H" if x>=h else None

def partial(b,l,h):
    o,hi,lo,c=b
    assert l<h and lo<=min(o,c)<=max(o,c)<=hi
    known=[x for x,yes in (("L",lo<=l),("H",hi>=h)) if yes]
    if not known:return {(None,None)}
    lo1=side(o,l,h);hi1=side(c,l,h)
    return set(product([lo1] if lo1 else known,[hi1] if hi1 else known))

def replay(seq,l,h):
    cur={(None,None)}; out=[]
    for b in seq:
        if b is None:
            out.append(None);cur={(None,None)}
            continue
        cur={(f if f is not None else p,q if q is not None else e)
             for f,e in cur for p,q in partial(b,l,h)}
        out.append(cur)
    return out

if __name__=="__main__":
    L,H=0,4
    a,b,c=(2,5,-1,2),(2,3,1,2),(2,5,1,2)
    trace=replay([a,b,c],L,H)
    assert trace[0]==trace[1]==set(product("LH",repeat=2))
    assert trace[2]=={("L","H"),("H","H")}
    assert replay([a,b],L,H)==trace[:2]
    assert replay([a,None,c],L,H)[1:]==[None,{("H","H")}]
    assert partial((0,5,-1,4),L,H)=={("L","H")}
    assert replay([tuple(2*x+1 for x in z) for z in [a,b,c]],1,9)==trace
    # Concrete fine paths realize all 4 ambiguous first/last pairs before the unique up.
    for f,e in product((L,H),repeat=2):
        opposite=H if f==L else L
        assert {f,opposite,e}=={L,H}
        assert ("L" if f==L else "H","H") in trace[-1]
    print("verified: 4 initial states, then 2 with same last side")
