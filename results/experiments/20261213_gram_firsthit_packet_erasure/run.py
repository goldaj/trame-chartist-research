import csv,gzip,sys,hashlib,json
from pathlib import Path
from itertools import product
from decimal import Decimal
from collections import defaultdict, Counter
P={'2017-10-02':'89895216e256665a846d38d8098e5028cfad8d504aa3c2475fa725e1e50eb61a',
   '2019-01-03':'928830dacefb9d2941bcadb0f18066dc15e21a7ff327bf809d2fb022871bb653',
   '2021-07-01':'185755df63afdbd0e7ec338f5f013a3134c1e9dc0813b157344ed1ce4dd8e41e'}
def got(v,h):
    b=0
    for t,q in v:
        b+=q
        if abs(b)>=h:return (t,1 if b>0 else -1)
    return (None,0)
def drop(v,p,k,h):
    off=v[k][1]
    for j,(t,q) in enumerate(v):
        if j==k:continue
        b=p[j]-(off if j>k else 0)
        if abs(b)>=h:return t,1 if b>0 else -1
    return None,0
def fixture():
    total=0
    for seq in product((-2,-1,1,2),repeat=5):
        v=list(enumerate(seq));p=[sum(seq[:j+1]) for j in range(len(seq))]
        for h in (1,2,3):
            for i in range(len(seq)):
                assert drop(v,p,i,h)==got(v[:i]+v[i+1:],h)
                total+=1
    return total
def summarize(W):
    R={}
    for h in (Decimal('.1'),Decimal(1)):
        C=Counter()
        for m,packs in W.items():
            v=sorted(packs.items());base=got(v,h)
            if not base[1]:continue
            C['base']+=1;p=[];b=0
            for _,s in v:b+=s;p.append(b)
            L=[drop(v,p,i,h) for i in range(len(v))];w=L[max(range(len(v)),key=lambda i:abs(v[i][1]))]
            robust=all(z[1]==base[1] for z in L)
            if robust:
                C['stable_sign']+=1
                C['stable_sign_and_time']+=all(z[0]==base[0] for z in L)
                C['shifts_later']+=any(z[0]>base[0] for z in L)
                C['shifts_earlier']+=any(z[0]<base[0] for z in L)
            C['can_disappear']+=any(z[1]==0 for z in L)
            C['can_flip']+=any(z[1]==-base[1] for z in L)
            C['false_max_only_certificate']+=not robust and w[1]==base[1]
        R[str(h)]=dict(C)
    return R
def run(bf,k):
    B={}
    for d,sha in P.items():
        raw=(Path(bf)/(d+'.json')).read_bytes();assert hashlib.sha256(raw).hexdigest()==sha
        W=defaultdict(lambda:defaultdict(Decimal))
        for i,t,q,p in json.loads(raw,parse_float=Decimal):W[t//60000][t]+=q
        B[d]=summarize(W)
    k=Path(k)
    assert hashlib.sha256(k.read_bytes()).hexdigest()=='c5a2c470921b5ea492d2e56f869404abc237224f6af1047716f0d9c9ad8602d6'
    W=defaultdict(lambda:defaultdict(Decimal))
    with gzip.open(k,'rt') as f:
        for x in csv.DictReader(f):
            v=int(x['local_timestamp']);q=Decimal(x['amount'])*(1 if x['side']=='buy' else -1)
            W[v//60000000][v]+=q
    print(json.dumps(dict(fixture_checks=fixture(),bitfinex=B,kraken=summarize(W),kraken_active=len(W)),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
