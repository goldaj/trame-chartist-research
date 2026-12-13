from datetime import datetime
from collections import Counter
from decimal import Decimal
from pathlib import Path
import hashlib,json,statistics,sys,re
def split(x):
    m=re.fullmatch(r'(.*)\.(\d{1,9})Z',x)
    return int(datetime.fromisoformat(m[1]+'+00:00').timestamp())*10**9+int(m[2].ljust(9,'0'))
def signed_summary(x):
    return [min(x),statistics.median(x),max(x)] if x else None
def load(a,h):
    data=Path(a).read_bytes()
    assert hashlib.sha256(data).hexdigest()==h
    return data.decode()
def run(a,b):
    j=json.loads(load(a,'0f1c1ee295a2e018bb02269f7576a756c26c8f09f270ec34d98d618d2fe76ffa'))
    td=load(b,'e8c2689369ee09cfb1132496ff4e64b6e0ef2f0d06dac71465e365f19662666b')
    assert not j['error']
    start=split('2021-07-01T00:00:00.0Z')
    stop=start+600*10**9
    P=[((split(x['trade_ts'])//1000,Decimal(x['price']),Decimal(x['quantity'])),split(x['trade_ts']),split(x['publication_ts'])) for x in j['result']['trades']]
    V=[];other=0;disconnect=0
    for line in td.splitlines():
        if not line:disconnect+=1;continue
        stamp,data=line.split(' ',1); rec=split(stamp)
        assert start<=rec<stop
        recs=json.loads(data)
        if isinstance(recs,dict):other+=1;continue
        assert recs[-2:]==['trade','XBT/USD']
        for price,q,tm,side,*_ in recs[1]:
            e=Decimal(tm)*10**6
            assert e==e.to_integral_value() and side in ('b','s')
            V.append(((int(e),Decimal(price),Decimal(q)),rec))
    cmp=Counter(w[0] for w in P); cmv=Counter(w[0] for w in V)
    lookup=dict(V); exact=[(t,u,lookup[k]) for k,t,u in P if cmp[k]==cmv[k]==1]
    out=dict(spot_official=len(P),collector_executions=len(V),multiset_match=sum((cmp&cmv).values()),unique=len(exact),
        ambiguous_keys=sum(cmp[k]>1 or cmv[k]>1 for k in cmp.keys()&cmv.keys()),missing=sum(cmp[k] for k in cmp.keys()-cmv.keys()),
        publication_ns=signed_summary([u-t for t,u,r in exact]),collector_delay_ns=signed_summary([r-t for t,u,r in exact]),
        collector_nonpositive=sum(r<=t for t,u,r in exact),minute_crossings=sum(t//(60*10**9)!=r//(60*10**9) for t,u,r in exact),
        collector_crossings_all=sum(k[0]//(60*10**6)!=r//(60*10**9) for k,r in V),disconnect_markers=disconnect,other_message_objects=other,
        side_crosscheck=False)
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(*sys.argv[1:])
