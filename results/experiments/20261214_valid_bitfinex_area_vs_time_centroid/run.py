import sys,json,hashlib
from pathlib import Path
from collections import Counter,defaultdict
from datetime import datetime,timezone
from decimal import Decimal,getcontext
getcontext().prec=90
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
def midgroup(seq):
    # Every transaction in a timestamp tie receives the same volume midrank.
    group=defaultdict(list)
    for t,x in seq:group[t].append(x)
    b=s=rb=rs=0
    for t,X in sorted(group.items()):
        B=sum(x for x in X if x>0);S=-sum(x for x in X if x<0)
        rank=2*(b+s)+B+S
        rb+=rank*B;rs+=rank*S;b+=B;s+=S
    return rs*b-rb*s,b,s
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
        assert all(origin-17*60000<=t<origin-5*60000 and x!=0 and (not isinstance(x,Decimal) or (-18<=x.as_tuple().exponent<=8 and len(x.as_tuple().digits)<=30)) for t,x in seq)
        assert all(seq[i][0]<=seq[i+1][0] for i in range(len(seq)-1))
        v,b,s=midgroup(seq);assert b>0 and s>0
        assert v*2==(b+s)*(bound(seq,0,False)+bound(seq,0,True))
        net=sg(b-s)
        start=seq[0][0]
        cb=sum((t-start)*x for t,x in seq if x>0)
        cs=sum((t-start)*(-x) for t,x in seq if x<0)
        mean_sign=b*cs-s*cb;duration_penalty=b*s
        for group in (k[:4],"all"):
            panels[group]["windows"]+=1
            for d in (0,1000):
                lo,hi=bound(seq,d,False),bound(seq,d,True);assert lo<=hi
                ar=1 if lo>0 else -1 if hi<0 else 0
                ct=sg(mean_sign) if abs(mean_sign)>d*duration_penalty else 0
                panels[group][f"d{d}_area_strict"]+=bool(ar)
                panels[group][f"d{d}_clock_strict"]+=bool(ct)
                panels[group][f"d{d}_both_strict"]+=bool(ar and ct)
                panels[group][f"d{d}_opposition"]+=bool(ar and ct and ar!=ct)
                panels[group][f"d{d}_common_opposed_to_net"]+=bool(net and ar==ct==-net)
                panels[group][f"d{d}_centroid_agrees_net_area_opposes"]+=bool(net and ct==net and ar==-net)
    assert panels["all"]["windows"]==211
    assert [panels[y]["windows"] for y in ("2019","2020","2021")]==[70,66,75]
    print(json.dumps(dict(metrics=panels),indent=2))
if __name__=="__main__":main(*sys.argv[1:])
