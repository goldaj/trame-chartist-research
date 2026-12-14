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
    panels=defaultdict(Counter)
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
        f,b,s=area(seq);net=sg(b-s)
        for group in (k[:4],"all"):
            panels[group]["windows"]+=1;panels[group]["rows"]+=len(seq)
            panels[group]["two_sides"]+=bool(b and s)
            panels[group]["timestamp_ties"]+=len({t for t,x in seq})<len(seq)
            for d in (0,100,1000):
                lo,hi=bound(seq,d,False),bound(seq,d,True)
                assert lo<=f<=hi and -b*s<=lo<=hi<=b*s
                assert max(t for t,x in seq)+d<origin
                z=1 if lo>0 else -1 if hi<0 else 0
                state="pos" if z>0 else "neg" if z<0 else "zero" if lo==hi==0 else "ambiguous"
                panels[group][f"d{d}_{state}"]+=1
                panels[group][f"d{d}_opposed_net"]+=bool(z and net and z!=net)
                panels[group][f"d{d}_both_feasible"]+=lo<0<hi
                panels[group][f"d{d}_file_not_certified"]+=bool(f and not z)
    assert panels["all"]["windows"]==211
    assert [panels[y]["windows"] for y in ("2019","2020","2021")]==[70,66,75]
    for v in panels.values():
        assert sum(v[f"d1000_{k}"] for k in ("pos","neg"))<=sum(v[f"d100_{k}"] for k in ("pos","neg"))<=sum(v[f"d0_{k}"] for k in ("pos","neg"))
    print(json.dumps(dict(metrics=panels,manifest_count=len(M),manifest_prefix_sha256=hashlib.sha256(json.dumps(M,sort_keys=True).encode()).hexdigest()),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
