import numpy as np,json
N=256;T=512;CAP=6
def mode(flags):
    q=flags[-8:]
    return sum(q)*2>=len(q)
def scan(flags,kind):
    hist=[]; edges=[]; P=[]; modes=[]; m=True;n=0
    for v in flags:
        if n==0 or kind=='free':
            m=(kind!='A') if kind in ('P','A') else mode(hist)
        P.append(.8 if m else .2)
        modes.append(m)
        hist.append(v)
        n+=1
        if n==CAP or (kind=='word' and v!=m) or kind=='free':
            edges.append((n,v!=m if kind=='word' else False))
            n=0
    return np.asarray(P),np.asarray(modes),edges,n
def restore(words,tail):
    hist=[]
    for n,z in words:
        assert 1<=n<=CAP and (z or n==CAP)
        m=mode(hist)
        hist+=([m]*(n-1)+[not m]) if z else [m]*n
    hist+=[mode(hist)]*tail
    return hist
R={}
for h,k in enumerate((32,2,'stay','null')):
    rng=np.random.default_rng(20261223+h)
    base=rng.random(N)<.5
    regime=np.ones((N,T),dtype=bool)
    if k in (32,2):regime=base[:,None]^((np.arange(T)//k)%2==1)
    if k=='null':X=rng.random((N,T))<.5
    else:X=regime^(rng.random((N,T))<.2)
    modes={};results={}
    for arm in ('word','grid6','free','P','A','equal'):
        C=[];Switch=[];L=[];P=[]
        for flags in X.tolist():
            if arm=='equal':
                P.append(np.full(T,.5));continue
            pp,mm,ed,left=scan(flags,arm)
            P.append(pp);Switch.append(int(sum(mm[1:]!=mm[:-1])));C.append(len(ed))
            if arm=='word':
                restored=restore(ed,left)
                assert restored==flags
                # Decoding flags from the same first symbol recovers the binary stream.
                first=int(flags[0])
                assert np.array_equal(np.r_[first,first^np.logical_xor.accumulate(~np.array(restored))],
                                      np.r_[first,first^np.logical_xor.accumulate(~np.array(flags))])
                # Mutating unseen bits never changes causal forecasts or closed token lengths.
                cut=T//2
                P2,_,e2,_=scan(flags[:cut]+[not k for k in flags[cut:]],'word')
                assert np.array_equal(pp[:cut+1],P2[:cut+1])
                n=sum(np.cumsum([v[0] for v in ed])<=cut)
                assert ed[:n]==e2[:n]
                L.append(left)
        p=np.asarray(P)
        loss=-np.log2(np.where(X,p,1-p))
        d=np.where(p==.5,.5,(p>.5)==X)
        s=dict(bits=float(loss.mean()),accuracy=float(d.mean()))
        if C:s.update(tokens_avg=float(np.mean(C)),mode_switches_avg=float(np.mean(Switch)))
        if L:s['unfinished_avg']=float(np.mean(L))
        if k==32 and arm in ('word','free','grid6'):
            phase=np.arange(T)%32
            s.update(first8_bits=float(loss[:,phase<8].mean()),later24_bits=float(loss[:,phase>=8].mean()))
        results[arm]=s
    R[str(k)]=dict(n=N*T,scores=results)
print(json.dumps(R,indent=2))
