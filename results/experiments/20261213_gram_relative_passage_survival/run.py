import csv,gzip,sys,hashlib,json
from pathlib import Path
from statistics import median
from decimal import Decimal as Q
from collections import defaultdict, Counter
P={'2017-10-02':'89895216e256665a846d38d8098e5028cfad8d504aa3c2475fa725e1e50eb61a',
   '2019-01-03':'928830dacefb9d2941bcadb0f18066dc15e21a7ff327bf809d2fb022871bb653',
   '2021-07-01':'185755df63afdbd0e7ec338f5f013a3134c1e9dc0813b157344ed1ce4dd8e41e'}
def s(x):return (x>0)-(x<0)
def arms(v,f):
    net=gross=0
    signal=[]
    for i,(q,g) in enumerate(v,1):
        net+=q;gross+=g
        signal.append(s(net) if i>=2 and gross>=f and 3*abs(net)>=2*gross else 0)
    j=next((k for k in range(len(signal)-1) if signal[k]),None)
    k=next((k for k in range(1,len(signal)) if signal[k] and signal[k]==signal[k-1]),None)
    return ((k+1,signal[k]) if k is not None else (0,0),
            (j+2,signal[j]) if j is not None else (0,0),
            (len(v),signal[-1]) if signal and signal[-1] else (0,0))
def V(*xs):return [(Q(x),abs(Q(x))) for x in xs]
assert arms(V(1,1,-1),0)==((0,0),(3,1),(0,0))
assert arms(V(1,1,-12,-12),0)[:2]==((4,-1),(3,1))
assert arms(V(1,1,1),0)[0]==arms(V(1,1,1,-80),0)[0]==(3,1)
def read(W,v,t,q,period):
    w=W[t//period][t];w[0]+=q;w[1]+=abs(q)
def measure(W):
    L={m:[a for t,a in sorted(p.items())] for m,p in W.items()}
    keys=['survive','lag','terminal','reverse'];out=Counter();N=0;delays=[]
    for m in range(min(L),max(L)+1):
        past=[sum(b for a,b in L.get(k,[])) for k in range(m-5,m)]
        if not all(past):continue
        f=median(past)/2; v=L.get(m,[])
        a,b,c=arms(v,f);r=[a,b,c,arms(v[::-1],f)[0]]
        N+=1
        if a[0]:
            assert b[0] and a[0]>=b[0]
            delays.append(a[0]-b[0])
        for i,k in enumerate(keys):
            out['emit_'+k]+=bool(r[i][1])
            if i:
                out['survive_only_vs_'+k]+=bool(a[1] and not r[i][1])
                out[k+'_only_vs_survive']+=bool(r[i][1] and not a[1])
                out['both_vs_'+k]+=bool(a[1] and r[i][1])
                out['opposite_vs_'+k]+=bool(a[1] and r[i][1] and a[1]!=r[i][1])
    return dict(n=N,counts=out,median_delay_packets=median(delays) if delays else None,
                recovered_later=sum(d>0 for d in delays),max_delay_packets=max(delays,default=0))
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
