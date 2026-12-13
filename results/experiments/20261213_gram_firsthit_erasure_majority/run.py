import csv,gzip,sys,hashlib,json
from pathlib import Path
from itertools import product
from decimal import Decimal
from collections import defaultdict, Counter
P={'2017-10-02':'89895216e256665a846d38d8098e5028cfad8d504aa3c2475fa725e1e50eb61a',
   '2019-01-03':'928830dacefb9d2941bcadb0f18066dc15e21a7ff327bf809d2fb022871bb653',
   '2021-07-01':'185755df63afdbd0e7ec338f5f013a3134c1e9dc0813b157344ed1ce4dd8e41e'}
def sign(x,h):return 1 if x>=h else -1 if x<=-h else 0
def passage(v,h):
    b=0
    for q in v:
        b+=q
        x=sign(b,h)
        if x:return x
    return 0
def votes(v,h,end=False):
    f=(lambda q,h:sign(sum(q),h)) if end else passage
    true=f(v,h); alternatives={true}
    for i in range(len(v)):
        alternatives.add(f(v[:i]+v[i+1:],h))
        if len(alternatives)==3:break
    return true,alternatives
def majority(v):
    return 1 if v.count(1)>=2 else -1 if v.count(-1)>=2 else 0
def compose(parts,h,end=False):
    reads=[votes(v,h,end) for v in parts]
    a=[t for t,z in reads]
    b=majority(a); O={b}
    for i,(t,z) in enumerate(reads):
        for u in z:O.add(majority(a[:i]+[u]+a[i+1:]))
    return b,O
def fixtures():
    n=0
    for raw in map(list,product((-1,0,1),repeat=6)):
        for t in (1,2):
            for e in (False,True):
                P=[raw[i:i+2] for i in (0,2,4)]
                fn=(lambda v,h:sign(sum(v),h)) if e else passage
                A=majority([fn(v,t) for v in P]);Z={A}
                for j in range(len(raw)):
                    w=[v.copy() for v in P];w[j//2].pop(j%2)
                    Z.add(majority([fn(d,t) for d in w]))
                assert (A,Z)==compose(P,t,e);n+=1
    return n
def summary(W,starts):
    R={}
    for h in (Decimal('.1'),Decimal(1)):
        C=defaultdict(Counter); G=Counter()
        for start in starts:
            P=[[q for m in range(o,o+4) for t,q in sorted(W[m].items())] for o in (start,start+4,start+8)]
            arms={'majority_first':compose(P,h),'majority_terminal':compose(P,h,True),'first_global':votes(sum(P,[]),h)}
            for name,(s,z) in arms.items():
                C[name]['emits']+=s!=0;C[name]['stable']+=s!=0 and len(z)==1
                C[name]['can_disappear']+=s!=0 and 0 in z;C[name]['can_flip']+=s!=0 and -s in z
            for other in ('majority_terminal','first_global'):
                m,mm=arms['majority_first'];q,qq=arms[other]
                if m and q and len(mm)==len(qq)==1:
                    G[other+'_shared_stable']+=1
                    G[other+'_opposite_among_shared']+=m!=q
        R[str(h)]=dict(arms=C,relations=G)
    return R
def run(bf,k):
    B={}
    for d,sha in P.items():
        raw=(Path(bf)/(d+'.json')).read_bytes();assert hashlib.sha256(raw).hexdigest()==sha
        W=defaultdict(lambda:defaultdict(Decimal))
        for i,t,q,p in json.loads(raw,parse_float=Decimal):W[t//60000][t]+=q
        assert len(W)==12 and max(W)-min(W)==11
        B[d]=summary(W,[min(W)])
    k=Path(k)
    assert hashlib.sha256(k.read_bytes()).hexdigest()=='c5a2c470921b5ea492d2e56f869404abc237224f6af1047716f0d9c9ad8602d6'
    W=defaultdict(lambda:defaultdict(Decimal))
    with gzip.open(k,'rt') as f:
        for x in csv.DictReader(f):
            v=int(x['local_timestamp']);q=Decimal(x['amount'])*(1 if x['side']=='buy' else -1)
            W[v//60000000][v]+=q
    a=min(W);assert a%1440==0
    print(json.dumps(dict(fixture_checks=fixtures(),bitfinex=B,kraken=summary(W,range(a,a+1440,12))),indent=2))
if __name__=='__main__':run(*sys.argv[1:])
