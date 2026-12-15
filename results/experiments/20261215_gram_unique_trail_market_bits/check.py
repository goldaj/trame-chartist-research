from pathlib import Path
from hashlib import sha256
from math import log2,ceil
import sys,json
import numpy as np,pandas as pd
p=Path(sys.argv[2]); assert sha256(p.read_bytes()).hexdigest()=="4c32a5e678e5fa6e4c35662c43a91c7765348d5a34808c54bd753beed5d1eec6"
exec(compile(p.read_text().split('\nout={}',1)[0],str(p),'exec'))
PINS={2017:'4c215e549bc5898ef52f299332baf65753384ffa19bd0163ec3b8a3eb3927c5e',
      2018:'5d545a64fe6358f7fad25c60086f91753318c8cff5c213f6dee929efc8eec822',
      2019:'0398e6c1e3989710b5354a32f1da76c6db47cc965e6c0d34a40578f799665e8c',
      2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
      2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
M=300;H=3600
END=1640995200
book={}
for yr,pin in PINS.items():
    p=Path(sys.argv[1])/f'BTCUSD_bitstamp_1min_{yr}.csv.gz'
    assert sha256(p.read_bytes()).hexdigest()==pin
    d=pd.read_csv(p,usecols=['datetime_utc','open','close'])
    t=pd.to_datetime(d.datetime_utc,utc=True).to_numpy(dtype='datetime64[s]').astype('int64')
    assert np.all(t%60==0) and np.all(np.diff(t)>0) and max(t)<END
    val=d[['open','close']].to_numpy();assert np.isfinite(val).all() and (val>0).all()
    pairs=np.r_[0,np.flatnonzero(np.diff(t//M))+1,len(t)]
    i,k=pairs[:-1],pairs[1:]
    z=(k-i==5)&(t[i]%M==0)&(t[k-1]-t[i]==240)
    i,k=i[z],k[z]
    q=np.sign(val[k-1,1]-val[i,0]).astype(int)+1
    book.update((int(k),int(v)) for k,v in zip(t[i]+M,q))
def words(B,o):
    wants=list(range(o-12*M,o,M));assert len(wants)==12 and wants[-1]==o-M
    w=tuple(B.get(k) for k in wants)
    return w if None not in w else None
def beg(yr):return int(np.datetime64(f"{yr}-01-01","s").astype(int))
x=next(t for t in range(beg(2020),beg(2021),H) if words(book,t) is not None)
toy={t:book[t] for t in range(x-12*M,x,M)}
assert words(toy,x)==words({**toy,x:0,x+M:2},x)
del toy[x-M];assert words(toy,x) is None
S={}
for yr in PINS:
    S[yr]=Counter(w for t in range(beg(yr),beg(yr+1),H) if (w:=words(book,t)) is not None)
train=S[2017]+S[2018]+S[2019]
def cost(c,total,k):return -log2((c+.5)/(total+.5*k))
sym=Counter();first=Counter();prev=Counter();pair=Counter()
for w,k in train.items():
    for v in w:sym[v]+=k
    first[w[0]]+=k
    for a,b in zip(w,w[1:]):prev[a]+=k;pair[a,b]+=k
def raw(w):
    return sum(cost(sym[b],sum(sym.values()),3) for b in w),cost(first[w[0]],sum(first.values()),3)+sum(cost(pair[a,b],prev[a],3) for a,b in zip(w,w[1:]))
out={'train':sum(train.values()),'years':{}}
for yr in (2020,2021):
    pool=S[yr]; n=sum(pool.values()); base=np.zeros(2)
    for w,c in pool.items():base+=c*np.array(raw(w))
    out['years'][yr]=dict(n=n,iid_per_sign=base[0]/(12*n),markov_per_sign=base[1]/(12*n),arms={})
K=Counter(sum(g[2:])+1 for g in D)
for mode in ('fixed','branch','unique','one_bit'):
    @lru_cache(None)
    def packing(w):
        s=0;dec=();out=[]
        for _,why,g,rank,l in encode(w,mode,eos=True):
            c=D[g]
            if mode=='fixed':
                rank=c.index(w[s:s+l])
            dec+=c[rank or 0]
            bits=ceil(log2(len(c)))
            out.append((12-s,l,g,bits,why=='next_symbol'))
            s+=l
        assert dec==w and s==12
        return out
    Lct=Counter();Lt=Counter();Gct=Counter();Gt=Counter()
    for w,k in train.items():
        for rem,l,g,_,_ in packing(w):
            Lct[rem,l]+=k;Lt[rem]+=k
            Gct[l,g]+=k;Gt[l]+=k
    for yr in (2020,2021):
        pool=S[yr];n=sum(pool.values())
        lengths=graphs=ranks=delay=tokens=0
        for w,k in pool.items():
            for rem,l,g,bits,late in packing(w):
                lengths+=k*cost(Lct[rem,l],Lt[rem],min(6,rem))
                graphs+=k*cost(Gct[l,g],Gt[l],K[l])
                ranks+=k*bits;delay+=k*late;tokens+=k
        out['years'][yr]['arms'][mode]=dict(length=lengths/(12*n),graph=graphs/(12*n),rank=ranks/(12*n),
                        total=(lengths+graphs+ranks)/(12*n),late=delay,tokens=tokens,exact=n)
print(json.dumps(out,indent=2))
