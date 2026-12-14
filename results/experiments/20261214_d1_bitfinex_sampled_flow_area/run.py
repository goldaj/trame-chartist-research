import sys,json,hashlib
from pathlib import Path
from collections import Counter,defaultdict
from datetime import datetime,timezone
from decimal import Decimal
def sg(x):return int(x>0)-int(x<0)
def area(seq):
    b=s=a=0
    for _,x in seq:
        if x>0:a-=x*s;b+=x
        else:a+=(-x)*b;s-=x
    return a,b,s
def bound(seq,d,maximize):
    def events():
        for t,x in seq:
            later=(x<0) if maximize else (x>0)
            yield (t+d*later,x)
    return area(sorted(events(),key=lambda z:(z[0],z[1]<0 if maximize else z[1]>0)))[0]
assert bound([(0,2),(0,-3)],0,True)==6
assert bound([(0,2),(0,-3)],0,False)==-6
assert bound([(0,2),(1,-3)],1,False)==-6
assert bound([(0,2),(2,-3)],1,False)==6
def main(data):
    q=Path(data);M=dict(list(json.loads((q/"manifest.json").read_text()).items())[:309])
    assert len(M)==309
    days=defaultdict(dict);seen=Counter()
    for k,j in M.items():
        p=q/(k+".json")
        if not p.exists():continue
        origin=int(datetime.strptime(k,"%Y%m%dT%H").replace(tzinfo=timezone.utc).timestamp()*1000)
        raw=p.read_bytes()
        assert j.get("valid") and hashlib.sha256(raw).hexdigest()==j["sha256"]
        r=json.loads(raw,parse_float=Decimal)
        assert len(r)==j["rows"]
        seq=[(t,x) for _,t,x,_ in r]
        assert all(origin-17*60000<=t<origin-5*60000 and x!=0 for t,x in seq)
        assert all(seq[i][0]<=seq[i+1][0] for i in range(len(seq)-1))
        days[k[:8]][int(k[-2:])]=seq;seen[k[:4]]+=1
    assert [seen[y] for y in ("2019","2020","2021")]==[70,66,75]
    out=defaultdict(Counter)
    for k,w in sorted(days.items()):
        if sorted(w)!=[1,7,13,19]:
            for y in (k[:4],"all"):out[y]["partial"]+=1
            continue
        Q=list(map(w.get,(1,7,13,19)))
        assert all(max(t for t,x in a)+1000<min(t for t,x in b) for a,b in zip(Q,Q[1:]))
        S=[area(z) for z in Q];C=[(t,x) for g in Q for t,x in g]
        same=sum(a for a,_,_ in S);cross=sum(b*s2-s*b2 for i,(_,b,s) in enumerate(S) for _,b2,s2 in S[i+1:])
        assert area(C)[0]==same+cross
        for y in (k[:4],"all"):
            v=out[y];v["complete"]+=1;v["cross_abs_greater"]+=abs(cross)>abs(same)
            v["file_signed_diff_in_vs_concat"]+=sg(same)!=sg(same+cross)
            for d in (0,1000):
                lo=sum(bound(x,d,False) for x in Q);hi=sum(bound(x,d,True) for x in Q)
                assert (lo+cross,hi+cross)==(bound(C,d,False),bound(C,d,True))
                a,b=(1 if lo>0 else -1 if hi<0 else 0),(1 if lo+cross>0 else -1 if hi+cross<0 else 0)
                v[f"d{d}_within_strict"]+=bool(a);v[f"d{d}_concat_strict"]+=bool(b)
                v[f"d{d}_both_strict"]+=bool(a and b)
                v[f"d{d}_opposed"]+=bool(a and b and a!=b)
    print(json.dumps(dict(metrics=out,observed_days=len(days),windows=sum(seen.values())),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
