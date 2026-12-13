import csv,gzip,sys,hashlib,json
from pathlib import Path
from statistics import median
from decimal import Decimal as Q
from collections import defaultdict, Counter
P={'2017-10-02':'89895216e256665a846d38d8098e5028cfad8d504aa3c2475fa725e1e50eb61a',
   '2019-01-03':'928830dacefb9d2941bcadb0f18066dc15e21a7ff327bf809d2fb022871bb653',
   '2021-07-01':'185755df63afdbd0e7ec338f5f013a3134c1e9dc0813b157344ed1ce4dd8e41e'}
def s(x):return (x>0)-(x<0)
def first(v,f,absolute=False):
    net=gross=0
    for i,(q,g) in enumerate(v,1):
        net+=q;gross+=g
        if i>=2 and (abs(net)>=1 if absolute else (gross>=f and 3*abs(net)>=2*gross)):
            return i,s(net)
    return 0,0
def end(v,f):
    net=sum(a for a,b in v);gross=sum(b for a,b in v)
    return s(net) if len(v)>=2 and gross>=f and 3*abs(net)>=2*gross else 0
def minute(W,m):
    past=[sum(b for a,b in W.get(k,[])) for k in range(m-5,m)]
    if not all(past):return
    f=median(past)/2
    v=W.get(m,[])
    return (first(v,f)[1],end(v,f),first(v,f,True)[1],first(v[::-1],f)[1])
assert first([(Q('.05'),Q('.05'))]*2,Q('.05'))==first([(Q('.2'),Q('.2'))]*2,Q('.2'))
assert first([(Q('.2'),Q('.2'))]*2,0,True)!=first([(Q('.8'),Q('.8'))]*2,0,True)
X={i:[(Q('.05'),Q('.05'))]*2 for i in range(8)};a=minute(X,5);X[6]=[(Q(50),Q(50))];assert minute(X,5)==a
def read(W,v,t,q,period):
    w=W[t//period][t];w[0]+=q;w[1]+=abs(q)
def measure(W):
    L={m:[a for t,a in sorted(p.items())] for m,p in W.items()}
    keys=['relative','terminal','absolute','reverse'];out=Counter();N=0
    for m in range(min(L),max(L)+1):
        r=minute(L,m)
        if r is None:continue
        N+=1
        for i,k in enumerate(keys):
            out['emit_'+k]+=bool(r[i])
            if i:
                out['relative_only_vs_'+k]+=bool(r[0] and not r[i])
                out[k+'_only_vs_relative']+=bool(r[i] and not r[0])
                out['both_vs_'+k]+=bool(r[0] and r[i])
                out['opposite_vs_'+k]+=bool(r[0] and r[i] and r[0]!=r[i])
    return dict(n=N,counts=out)
def run(bf,k):
    B={}
    for d,sha in P.items():
        raw=(Path(bf)/(d+'.json')).read_bytes();assert hashlib.sha256(raw).hexdigest()==sha
        W=defaultdict(lambda:defaultdict(lambda:[Q(0),Q(0)]))
        for i,t,q,p in json.loads(raw,parse_float=Q):read(W,i,t,Q(q),60000)
        B[d]=measure(W)
    k=Path(k);assert hashlib.sha256(k.read_bytes()).hexdigest()=='c5a2c470921b5ea492d2e56f869404abc237224f6af1047716f0d9c9ad8602d6'
    W=defaultdict(lambda:defaultdict(lambda:[Q(0),Q(0)]))
    with gzip.open(k,'rt') as f:
        for i,x in enumerate(csv.DictReader(f)):
            t=int(x['local_timestamp']);q=Q(x['amount'])*(1 if x['side']=='buy' else -1)
            read(W,i,t,q,60000000)
    print(json.dumps(dict(bitfinex=B,kraken=measure(W)),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
