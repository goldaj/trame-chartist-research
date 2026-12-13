from pathlib import Path
from datetime import datetime,timezone
from decimal import Decimal
import csv,hashlib,io,json,sys,zipfile
def exact(s):
    v=Decimal(s)*10**8
    assert v==v.to_integral_value()
    return int(v)
T=10**8
def next_state(state,ts,v):
    balance,first=state
    balance+=v
    if first is None and abs(balance)>=T:first=(ts,1 if balance>0 else -1)
    return balance,first
assert next_state((0,None),10,T)==(T,(10,1))
assert next_state((T,(10,1)),11,-3*T)==(-2*T,(10,1))
assert next_state((T-1,None),10,0)==(T-1,None)
def build(file,raw,d):
    M={};prev_id=-1;prev_t=-1;invalid=0
    with zipfile.ZipFile(file) as z:
        assert len(z.namelist())==1
        with z.open(z.namelist()[0]) as r:
            for a in csv.reader(io.TextIOWrapper(r)):
                assert len(a)==(7 if raw else 8)
                k=int(a[0]);p=exact(a[1]);q=exact(a[2])
                ts=int(a[4 if raw else 5]);maker=a[5 if raw else 6]
                assert ts>=prev_t and k>prev_id and d<=ts<d+86400000 and maker in ("True","False")
                prev_id=k;prev_t=ts
                if p<=0 or q<=0 or (not raw and (int(a[3])<0 or int(a[4])<0)):
                    invalid+=1;continue
                i=(ts-d)//60000
                M[i]=next_state(M.get(i,(0,None)),ts,(-1 if maker=="True" else 1)*q)
    return M,invalid
def run(raw,official,agg):
    raw=Path(raw);agg=Path(agg)
    sha=Path(official).read_text().split()[0].lower()
    assert hashlib.sha256(raw.read_bytes()).hexdigest()==sha=="fb085805c16d20afbfc90a8a8e311c121ff9e23610833aa55e0bdb727f6494fb"
    assert hashlib.sha256(agg.read_bytes()).hexdigest()=="c3df0633afde76b37bfd160e76cb752612d3095b5a04ffd31802c41cfb2db166"
    d=int(datetime(2019,1,3,tzinfo=timezone.utc).timestamp()*1000)
    A,ai=build(raw,True,d);B,bi=build(agg,False,d)
    assert set(A)==set(B)==set(range(1440)) and all(A[i][0]==B[i][0] for i in A)
    raw_only=sum(A[i][1] is not None and B[i][1] is None for i in A)
    agg_only=sum(B[i][1] is not None and A[i][1] is None for i in A)
    common=[i for i in A if A[i][1] and B[i][1]]
    opposing=sum(A[i][1][1]!=B[i][1][1] for i in common)
    dd=[B[i][1][0]-A[i][1][0] for i in common if A[i][1][1]==B[i][1][1]]
    final_only=sum(abs(A[i][0])>=T for i in A)
    final_skip=sum(A[i][1] is not None and abs(A[i][0])<T for i in A)
    final_opp=sum(abs(A[i][0])>=T and A[i][1] and A[i][0]*A[i][1][1]<0 for i in A)
    import statistics
    print(json.dumps(dict(minutes=len(A),raw_invalid=ai,aggregate_invalid=bi,raw_only=raw_only,agg_only=agg_only,both=len(common),
       opposing=opposing,agg_earlier=sum(t<0 for t in dd),agg_later=sum(t>0 for t in dd),time_ties=sum(t==0 for t in dd),
       ms_min_median_max=[min(dd),statistics.median(dd),max(dd)],
       terminal_only_signals=final_only,terminal_missed=final_skip,terminal_opposite=final_opp),indent=2))
if __name__=="__main__":run(*sys.argv[1:])
