import sys
import json
from datetime import datetime
from pathlib import Path
from statistics import median
import re
r=json.loads(Path(sys.argv[1]).read_bytes())
assert r['error']==[]
r=r['result']; rows=r['trades']
def parse(s):
    k=re.fullmatch(r'(\d{4}-\d\d-\d\dT\d\d:\d\d:\d\d)(?:\.(\d{1,9}))?Z',s)
    if not k: raise ValueError('unsupported clock format')
    a,b=k.groups()
    return int(datetime.fromisoformat(a+'+00:00').timestamp())*10**9+int((b or '').ljust(9,'0'))
print("schema",sorted(rows[0]) if rows else [],"reported count",r['count'],"rows",len(rows))
trade=[];pub=[]
for row in rows:
    a=parse(row['trade_ts']); b=parse(row['publication_ts'])
    assert row['symbol']=='BTC/USD'
    assert parse('2021-07-01T00:00:00Z')<a<=parse('2021-07-01T00:10:00Z')
    trade.append(a); pub.append(b)
if trade:
    d=[b-a for a,b in zip(trade,pub)]
    print("ns: min median max",min(d),median(d),max(d),"negative",sum(v<0 for v in d),"zero",d.count(0),"nonidentical",sum(v!=0 for v in d))
    print("trading timestamps distinct",len(set(trade)),"publication distinct",len(set(pub)),"ordered",trade==sorted(trade),pub==sorted(pub))

