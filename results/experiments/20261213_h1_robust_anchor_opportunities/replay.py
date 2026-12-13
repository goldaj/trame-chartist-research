from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from functools import lru_cache
import sys,json,gzip,csv
H=3600
HASHES={'2020':'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','2021':'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def move(s,x):
    q,n,last=s
    return (x,0,0) if n==4 or (n>0 and (last==x)==(q==1)) else (q,n+1,x)
def words():
    S=[(1,0,0)]
    for s in S:
        for x in (-1,1):
            t=move(s,x)
            if t not in S:S.append(t)
    assert len(S)==18
    Ms={c:[1<<S.index(move(s,c)) for s in S] for c in (-1,1)}
    @lru_cache(None)
    def I(a,c):
        return sum(set(x for i,x in enumerate(Ms[c]) if (a>>i)&1))
    for n in range(4,12):
        accepted=[]
        for w in range(1<<n):
            a,b=(1<<len(S))-1,0
            for i in range(n-1,-1,-1):
                c=1 if (w>>i)&1 else -1
                a,b=I(a,c),I(b,c)|(I(a,-c) if i>=3 else 0)
            a|=b
            if a>0 and a&(a-1)==0 and S[a.bit_length()-1][1]==0:
                accepted.append(format(w,f'0{n}b').replace('1','+').replace('0','-'))
        if accepted:
            assert n==11 and len(accepted)==2
            return accepted
    raise AssertionError
def main(folder):
    robust=words();metrics={}
    for year,digest in HASHES.items():
        p=Path(folder)/f"BTCUSD_bitstamp_1min_{year}.csv.gz"
        assert sha256(p.read_bytes()).hexdigest()==digest
        dur=([],[],[]);cnt=0;n=0;hr=None;last=None
        lo=int(datetime(int(year),1,1,tzinfo=timezone.utc).timestamp())
        hi=int(datetime(int(year)+1,1,1,tzinfo=timezone.utc).timestamp())
        with gzip.open(p,'rt') as s:
            for r in csv.DictReader(s):
                t=int(datetime.fromisoformat(r['datetime_utc']).timestamp());assert lo<=t<hi and (last is None or t>last) and t%60==0
                C=t//H; i=t//60%60+1
                if C!=hr:cnt=0;hr=C;w='';times=[];first=[None]*3
                cnt+=1;last=t
                o,c,v=(float(r[k]) for k in ('open','close','volume'))
                if v>0 and o!=c:
                    w=(w+('+' if c>o else '-'))[-11:]
                    times=(times+[i])[-3:]
                    if first[0] is None and w.endswith('+---+'):first[0]=i
                    if w in robust:
                        if first[1] is None:first[1]=i
                        if first[2] is None and times==list(range(i-2,i+1)):first[2]=i
                if i==60 and cnt==60:
                    n+=1
                    for a,b in zip(dur,first):
                        if b is not None:a.append(b)
        metrics[year]={'hours':n,'arms':{name:{'hours_detected':len(d),'by_15':sum(i<=15 for i in d),'median_if_detected':median(d),'coverage_pct':100*len(d)/n} for name,d in zip(('exact','robust','robust_adjacent'),dur)}}
    print(json.dumps({'robust':robust,'hashes':HASHES,'year':metrics},indent=2))
if __name__=='__main__':main(sys.argv[1])