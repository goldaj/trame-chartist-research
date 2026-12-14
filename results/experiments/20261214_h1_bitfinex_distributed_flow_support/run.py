import sys,json,hashlib,heapq
from itertools import groupby
from pathlib import Path
from collections import Counter
from decimal import Decimal
from datetime import datetime,timezone

def sha(d):return hashlib.sha256(d).hexdigest()
def sg(x):return (x>0)-(x<0)
def events(data):
    C=Q=n=0;great={-1:[],1:[]};first=[None]*4; terminal=[0]*4
    for t,z in groupby(data,key=lambda x:x[0]):
        for _,v in z:
            s=sg(v);assert s
            n+=1;C+=s;Q+=v
            a=great[s]
            heapq.heappush(a,abs(v))
            if len(a)>3:heapq.heappop(a)
        terminal=[0]*4
        if n<4 or C*Q>=0:continue
        side=sg(Q)
        top=sorted(great[side],reverse=True)
        for k in range(4):
            if abs(C)>k and abs(Q)>sum(top[:k]):
                terminal[k]=side
                if first[k] is None:first[k]=(t,side)
    for k in range(1,4):
        if first[k]:
            assert first[k-1] and first[k][0]>=first[k-1][0]
    return first,terminal,n
def main(ref,cache):
    b=Path(ref).read_bytes()
    assert sha(b)=="fa36a3961aad46ec7b1ebd63c6fcda7740f1043ca9d1faa1d2c7a173880a6c41"
    E=json.loads(b);assert len(E)==360
    C=Counter();Y=Counter();tbs={};stats=Counter()
    for key,row in E.items():
        p=Path(cache)/(key+".json")
        if not row.get("valid") or row.get("state")!="checked" or not p.is_file():continue
        d=p.read_bytes();assert sha(d)==row["sha256"]
        raw=json.loads(d,parse_float=Decimal)
        precision=max(0,max(-Decimal(x[2]).as_tuple().exponent for x in raw))
        end=int(datetime.strptime(key,"%Y%m%dT%H").replace(tzinfo=timezone.utc).timestamp()*1000)
        start=end-17*60000
        assert all(start<=r[1]<start+12*60000 for r in raw)
        data=[(t-start,int(Decimal(v).scaleb(precision))) for _,t,v,_ in raw]
        assert all(Decimal(v).scaleb(-precision)==x[2] for (_,v),x in zip(data,raw))
        first,last,n=events(data)
        assert events([(t,-v) for t,v in data])[0]==[None if p is None else (p[0],-p[1]) for p in first]
        C['windows']+=1;C['rows']+=n;Y[key[:4]]+=1
        for k in range(4):
            C[f'closure_k{k}']+=bool(first[k]);C[f'terminal_k{k}']+=last[k]!=0
            stats[key[:4]+f':first{k}']+=bool(first[k])
            if first[k]:
                assert first[0]
                C[f'earlier_raw_k{k}']+=first[k][0]>first[0][0]
                C[f'different_sign_from_raw_k{k}']+=first[k][1]!=first[0][1]
                C[f'different_sign_from_terminal_k{k}']+=first[k][1]!=last[k]
    assert C['windows']==258
    print(json.dumps(dict(metrics=C,years=Y,year_supports=stats),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
