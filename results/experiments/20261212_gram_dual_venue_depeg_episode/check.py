def replay(places, cutoff, entry=10, exit=5, step=10):
    """Traces de traitement connues au cutoff, jamais réémises dans le passé."""
    active=0
    trace=[]
    lo=min(min(q) for q in places)
    hi=max(max(q) for q in places)
    for close in range(lo,hi+1,step):
        rows=[p.get(close) for p in places]
        assert all(r is None or r[0]>=close for r in rows)
        # Attendre les deux, sans dépasser la prochaine clôture.
        deadline=close+step
        present=all(r is not None and r[0]<deadline for r in rows)
        when=max(r[0] for r in rows) if present else deadline
        if when>cutoff:
            break
        if not present:
            active=0
            trace.append((when,close,"gap",0))
            continue
        a,b=[r[1] for r in rows]
        shared=(1 if a>0 else -1) if a*b>0 else 0
        mag=min(abs(a),abs(b))
        if not(shared==active and mag>exit):
            active=shared if mag>=entry else 0
        state="shared" if active else ("local" if max(abs(a),abs(b))>=entry else "flat")
        trace.append((when,close,state,active))
    return trace

def load(x,delay=0):
    return {i*10:(i*10+delay,a) for i,a in enumerate(x)}

if __name__=="__main__":
    a=load([0,11,8,7,5,0])
    b=load([0,12,8,7,6,0],2)
    assert len(replay([a,b],11))==1
    assert replay([a,b],12)[-1]==(12,10,"shared",1)
    assert [r[2] for r in replay([a,b],100)]==["flat","shared","shared","shared","flat","flat"]
    assert sum(r[2]=="shared" for r in replay([a,b],100,exit=9))==1
    peak=load([0,12,0,0,0,0])
    shifted=load([0,0,12,0,0,0])
    assert sorted(x[1] for x in peak.values())==sorted(x[1] for x in shifted.values())
    assert sum(r[2]=="shared" for r in replay([peak,peak],100))==1
    assert sum(r[2]=="shared" for r in replay([peak,shifted],100))==0
    assert sum(max(abs(peak[t][1]),abs(shifted[t][1]))>=10 for t in peak)==2
    sparse=dict(b);del sparse[20]
    assert replay([a,sparse],100)[2:4]==[(30,20,"gap",0),(32,30,"flat",0)]
    late=dict(b);late[10]=(20,12)
    assert replay([a,late],100)[1]==(20,10,"gap",0)
    future=dict(b);future[50]=(52,-500)
    assert replay([a,b],32)==replay([a,future],32)
    print("OK : 11 contrôles ; 3 clôtures partagées avec hystérésis, 1 sans, 0 avec pics décalés")
