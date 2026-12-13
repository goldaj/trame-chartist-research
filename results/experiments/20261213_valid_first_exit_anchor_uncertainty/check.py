from collections import defaultdict
from datetime import datetime, timezone
from decimal import Decimal
from hashlib import sha256
import csv, io, json, sys, zipfile
from pathlib import Path

PIN="5f13993f85d76c1c37b12898b4d77adae43842296a0e283ffc6cd78aa53b6455"
START=int(datetime(2021,11,15,tzinfo=timezone.utc).timestamp()*1000)
WIDTHS=(1,100,1000,60000)
BPS=(1,5,10,20)
FIVE=300000

def signs(t,p,a,bp,unit):
    hi=a*(10000+bp);lo=a*(10000-bp)
    ans=set();block=None
    for v,z in zip(t,p):
        g=v//unit
        if block is not None and g>block:break
        scaled=z*10000
        if scaled>=hi or scaled<=lo:
            ans.add((g,1 if scaled>=hi else -1));block=g
    return ans or {(None,0)}

assert signs([10],[10001],10000,1,1)=={(10,1)}
assert signs([10],[10001],10001,1,1)=={(None,0)}
assert signs([10,10],[10001,9999],10000,1,1)=={(10,1),(10,-1)}

def archive(path):
    assert sha256(Path(path).read_bytes()).hexdigest()==PIN
    series=defaultdict(lambda:([],[]))
    i0=t0=0;n=0
    with zipfile.ZipFile(path) as z:
        names=z.namelist();assert len(names)==1
        with z.open(names[0]) as blob:
            for i,p,v,q,t,*_ in csv.reader(io.TextIOWrapper(blob,encoding="utf-8")):
                if i.lower() in ("id","trade_id"):continue
                t=int(t);i=int(i)
                assert i>i0 and t>=t0 and START<=t<START+FIVE*288
                if n:assert i==i0+1
                n+=1;i0,t0=i,t
                a,b=series[(t-START)//FIVE]
                scaled=Decimal(p)*10**8
                assert scaled==int(scaled) and scaled>0
                a.append(t);b.append(int(scaled))
    return series,n

def main(path):
    d,n=archive(path)
    cohort=[k for k in range(1,288) if k in d and k-1 in d]
    rows={};num_anchor=[];spans=[]
    for k in cohort:
        prevt,prevp=d[k-1];j=len(prevt)-1
        while j>0 and prevt[j-1]==prevt[-1]:j-=1
        a=set(prevp[j:]);num_anchor.append(len(a))
        spans.append((max(a)-min(a))*10000/prevp[-1])
    for bp in BPS:
        rows[bp]={}
        for u in (1,60000):
            z=defaultdict(int)
            for k in cohort:
                prevt,prevp=d[k-1];j=len(prevt)-1
                while j>0 and prevt[j-1]==prevt[-1]:j-=1
                a=set(prevp[j:])
                T,P=d[k]
                fixed=signs(T,P,prevp[-1],bp,u)
                joint=set().union(*(signs(T,P,v,bp,u) for v in a))
                assert fixed<=joint
                absence=(None,0) in joint
                times={t for t,s in joint if s}
                causes={s for t,s in joint if s}
                amb=len(causes)==2
                z["fixed_ambiguous"]+=int(len({s for t,s in fixed if s})==2)
                z["joint_ambiguous"]+=int(amb)
                z["first_packet_can_change"]+=int(len(times)>1)
                z["can_change_existence"]+=int(absence and bool(times))
                z["any_signature_added"]+=int(joint!=fixed)
            rows[bp][u]=dict(z)
    print(json.dumps({"admitted":len(cohort),"source_sha256":PIN,"trades":n,
          "multi_anchor":sum(i>1 for i in num_anchor),"max_anchors":max(num_anchor),
          "max_span_bp":max(spans),"results":rows},indent=2))
if __name__=="__main__":main(sys.argv[1])
