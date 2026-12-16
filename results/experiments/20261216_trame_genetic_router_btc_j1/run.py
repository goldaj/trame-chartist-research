import hashlib, itertools, json, pathlib, sys
import numpy as np

def sha(buf): return hashlib.sha256(buf).hexdigest()
src=pathlib.Path(sys.argv[1])
assert sha(src.read_bytes())=='7b2d8d8bf1d4c45fe78a20b2fc875bd4caf32e1a583f47c9aef257f0e1270155'
with np.load(src,allow_pickle=False) as d:
    t,o,y,prior,b,q,a,f,m,l,s=[d[z] for z in ('t','origin','y','pri','base','candidates','available','feat_last','fit_max_target','fit_last_resolved','fold_start')]
assert len(t)==1826 and (np.diff(t)==86400).all() and (t==o+86400).all()
assert t.max()<1640995200 and ((f<o)&(a<=o)&(l==m)&(m<s-20*86400)&(s<=o)).all()
year=t.astype('datetime64[s]').astype('datetime64[Y]').astype(int)+1970
base=b>prior
experts=q>prior
delta=(experts==y).astype(int)-(base==y)
cumul=np.pad(np.cumsum(delta,axis=1),((0,0),(1,0)))
j=np.arange(len(t)); lo=np.maximum(0,j-30)
assert (t[:-1]<=o[1:]).all()
def atom(k):
    return [base,np.count_nonzero(experts!=base,axis=0)>=2,abs(b-prior)>=.04,
            abs(q[k]-prior)>abs(b-prior), experts[k], cumul[k,j]>cumul[k,lo]]
A=np.asarray([atom(k) for k in range(3)])
assert np.array_equal(A[:,:,:800],np.asarray([
    [base[:800],np.count_nonzero(experts[:,:800]!=base[:800],axis=0)>=2,
     abs(b[:800]-prior[:800])>=.04,abs(q[k,:800]-prior[:800])>abs(b[:800]-prior[:800]),
     experts[k,:800], np.array([delta[k,max(0,i-30):i].sum()>0 for i in range(800)])] for k in range(3)]))
X=list((k,i,z,p,r) for k in range(3) for i,z in itertools.combinations(range(6),2) for p,r in itertools.product(range(2),repeat=2))
S=[(-1,-1,-1,-1,-1)]+[(k,i,-1,p,-1) for k in range(3) for i in range(6) for p in range(2)]
def score(p,y):
    return float((np.mean(p[y])+np.mean(~p[~y]))/2)
def pred(g):
    k,i,z,p,r=g
    if k<0: return base
    flag=(A[k,i]==p)
    if z>=0: flag=flag&(A[k,z]==r)
    return np.where(flag,experts[k],base)
train=year<=2019
P={g:pred(g) for g in X+S}
weights=np.zeros(len(y))
for a0 in (2017,2018,2019):
    for sign in (False,True):
        ix=(year==a0)&(y==sign); weights[ix]=1/(6*ix.sum())
# Equal mean across three target-year balanced scores. Round for exact numerical ties.
def rank(g):
    return (-round(float(weights@((P[g]==y).astype(int)-(base==y))),14),
            int(np.count_nonzero((P[g]!=base)&train)),g)
def arm(seed):
    rng=np.random.default_rng(seed); perm=[X[i] for i in rng.permutation(len(X))]
    seen={g:None for g in perm[:12]}
    def parent():
        L=list(seen); return min((L[i] for i in rng.integers(len(L),size=3)),key=rank)
    while len(seen)<96:
        for _ in range(32):
            a,c=parent(),parent()
            k=a[0] if rng.integers(2) else c[0]
            I=[(a[1],a[3]),(c[2],c[4])]
            u=int(rng.integers(3))
            if u==0: k=int(rng.integers(3))
            else: I[u-1]=(int(rng.integers(6)),int(rng.integers(2)))
            if I[0][0]==I[1][0]:
                I[1]=(int(rng.choice([z for z in range(6) if z!=I[0][0]])),I[1][1])
            (i,p),(z,r)=sorted(I)
            g=(k,i,z,p,r)
            if g not in seen: break
        else: g=next(z for z in perm if z not in seen)
        seen[g]=None
    assert len(seen)==len(set(perm[:96]))==96
    return min(seen,key=rank),min(perm[:96],key=rank)
pair=[arm(k) for k in range(16)]
gen,rand=[min((z[u] for z in pair),key=rank) for u in (0,1)]
cand={'twin':S[0],'simple':min(S,key=rank),'evolutionary':gen,'random':rand}
def report(g):
    pp=P[g]; out={'rule':g,'train_delta':-rank(g)[0]}
    for name,I in [('2017-21',np.ones(len(t),bool)),('2020-21',year>=2020),
                   ('2020',year==2020),('2021',year==2021)]:
        flip=(pp!=base)&I
        out[name]={'n':int(I.sum()),'ba':score(pp[I],y[I]),'changed':int(flip.sum()),
                  'repairs':int((flip&(pp==y)).sum()),'harms':int((flip&(pp!=y)).sum())}
    out['prediction_sha256']=sha(np.ascontiguousarray(pp).tobytes())
    return out
out={k:report(g) for k,g in cand.items()}
assert abs(out['twin']['2017-21']['ba']-.5452056249238235)<1e-12
rng=np.random.default_rng(1729)
test=np.flatnonzero(year>=2020)
indices=(rng.integers(len(test),size=(2000,int(np.ceil(len(test)/14)),1))+np.arange(14))%len(test)
indices=test[indices.reshape(2000,-1)[:,:len(test)]]
def interval(a,b):
    v=np.array([score(P[a][i],y[i])-score(P[b][i],y[i]) for i in indices])
    assert np.isfinite(v).all()
    return np.quantile(v,[.05,.95]).tolist()
oracle=(base==y)|np.any(experts==y,axis=0)
out['oracle_diagnostic']={k:score(np.where(oracle,y,~y)[I],y[I])
                          for k,I in [('2017-21',np.ones(len(t),bool)),('2020-21',year>=2020)]}
out['bootstrap_delta_p05_p95']={'gen_vs_twin':interval(gen,S[0]),'gen_vs_random':interval(gen,rand),
                                'random_vs_twin':interval(rand,S[0])}
out['paired_seeds']=[{'seed':j,'evolutionary':report(a),'random':report(b)} for j,(a,b) in enumerate(pair)]
print(json.dumps(out,indent=2))
