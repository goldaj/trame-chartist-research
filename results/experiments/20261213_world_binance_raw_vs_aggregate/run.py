from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import csv,hashlib,io,json,sys,zipfile
def exact(s):
    v=Decimal(s)*10**8
    assert v==v.to_integral_value()
    return int(v)
def build(file,raw,d):
    M={};prev_id=-1;prev_t=-1;invalid=0;rows=0
    with zipfile.ZipFile(file) as z:
        assert len(z.namelist())==1
        with z.open(z.namelist()[0]) as r:
            for a in csv.reader(io.TextIOWrapper(r)):
                rows+=1
                assert len(a)==(7 if raw else 8)
                k=int(a[0]);p=exact(a[1]);q=exact(a[2])
                ts=int(a[4 if raw else 5]);maker=a[5 if raw else 6]
                assert ts>=prev_t and k>prev_id and d<=ts<d+86400000 and maker in ("True","False")
                prev_id=k;prev_t=ts
                if p<=0 or q<=0 or (not raw and (int(a[3])<0 or int(a[4])<0)):
                    invalid+=1;continue
                vals=M.setdefault((ts-d)//60000,[0,0,0])
                vals[int(maker=="True")]+=q;vals[2]=p
    return M,rows,invalid
def run(raw,official,agg):
    raw=Path(raw);agg=Path(agg)
    sha=Path(official).read_text().split()[0].lower()
    assert len(sha)==64 and hashlib.sha256(raw.read_bytes()).hexdigest()==sha
    assert hashlib.sha256(agg.read_bytes()).hexdigest()=="c3df0633afde76b37bfd160e76cb752612d3095b5a04ffd31802c41cfb2db166"
    d=int(datetime(2019,1,3,tzinfo=timezone.utc).timestamp()*1000)
    A,n,ai=build(raw,True,d);B,m,bi=build(agg,False,d)
    same=A.keys()&B.keys()
    def s(a):return (a>0)-(a<0)
    def net(data,i):return data[i][0]-data[i][1]
    result=dict(raw_sha=sha,raw_rows=n,aggregate_rows=m,raw_invalid=ai,aggregate_invalid=bi,
       minutes_raw=len(A),minutes_aggregate=len(B),common=len(same),
       exact_vector=sum(A[i]==B[i] for i in same),
       exact_side_volumes=sum(A[i][:2]==B[i][:2] for i in same),
       exact_close=sum(A[i][2]==B[i][2] for i in same),
       differing_net_signs=sum(s(net(A,i))!=s(net(B,i)) for i in same),
       opposite_net_signs=sum(s(net(A,i))*s(net(B,i))==-1 for i in same),
       same_total_by_side=[sum(x[j] for x in A.values())==sum(x[j] for x in B.values()) for j in (0,1)])
    print(json.dumps(result,indent=2))
if __name__=="__main__":run(*sys.argv[1:])
