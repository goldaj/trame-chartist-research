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
def read(raw,key):
    precision=max(0,max(-Decimal(x[2]).as_tuple().exponent for x in raw))
    end=int(datetime.strptime(key,"%Y%m%dT%H").replace(tzinfo=timezone.utc).timestamp()*1000)
    start=end-17*60000
    assert all(start<=r[1]<start+12*60000 for r in raw)
    assert start//86400000==end//86400000 and end//86400000*86400000+86400000>end+3600000
    return [(t,int(Decimal(v).scaleb(precision))) for _,t,v,_ in raw],precision
def main(ref,cache):
    from collections import defaultdict
    b=Path(ref).read_bytes()
    assert sha(b)=="fa36a3961aad46ec7b1ebd63c6fcda7740f1043ca9d1faa1d2c7a173880a6c41"
    E=json.loads(b);assert len(E)==360
    C=Counter();Y=Counter();D=defaultdict(dict)
    for key,row in E.items():
        p=Path(cache)/(key+".json")
        if not row.get("valid") or row.get("state")!="checked" or not p.is_file():continue
        d=p.read_bytes();assert sha(d)==row["sha256"]
        raw=json.loads(d,parse_float=Decimal)
        data,prec=read(raw,key)
        assert all(Decimal(v).scaleb(-prec)==x[2] for (_,v),x in zip(data,raw))
        D[key[:8]][key[-2:]]=data,prec
    for date,full in sorted(D.items()):
        if set(full)!={"01","07","13","19"}:continue
        C["four_packet_days"]+=1;Y[date[:4]]+=1
        g=[];loc=[]
        packets=[full[k] for k in ("01","07","13","19")]
        r=max(p for t,p in packets)
        for t,p in packets:
            g.extend((ts,v*10**(r-p)) for ts,v in t)
            loc.append(events(t))
        first,last,n=events(g)
        for k in (0,1,2,3):
            vote=sg(sum(l[k] for a,l,_ in loc))
            eventvote=sg(sum(a[k][1] for a,l,_ in loc if a[k]))
            C[f"k{k}:pool_first"]+=bool(first[k])
            C[f"k{k}:pool_terminal"]+=bool(last[k])
            C[f"k{k}:local_first_vote"]+=bool(eventvote)
            C[f"k{k}:local_terminal_vote"]+=bool(vote)
            C[f"k{k}:opp_pooled_terminal_vs_local_terminal"]+=vote*last[k]<0
            C[f"k{k}:opp_pooled_first_vs_local_first"]+=bool(first[k]) and eventvote*first[k][1]<0
            C[f"k{k}:only_pool_terminal"]+=bool(last[k]) and not vote
            C[f"k{k}:only_local_terminal"]+=bool(vote) and not last[k]
    print(json.dumps(dict(metrics=C,years=Y),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
