from collections import Counter
import hashlib,json,math,sys
from datetime import datetime,time,timedelta,timezone
from zoneinfo import ZoneInfo
from pathlib import Path
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
NY=ZoneInfo("America/New_York")
SHORT={"2019-07-03","2019-11-29","2019-12-24","2020-11-27","2020-12-24","2021-11-26"}
def sign(x):return int(x>1e-12)-int(x< -1e-12)
def parse(p):
    z=[0]+p
    low,high=min(z),max(z)
    return sign(high+low),sign(z.index(low)-z.index(high)),sign(z[-1])
def reverse(p):
    p=[0]+p
    return [p[-1]-p[-1-i] for i in range(1,len(p))]
assert parse([2,-1,.1])==(1,1,1)
assert parse([-2,1,.1])==(-1,-1,1)
assert parse(reverse([2,-1,.1]))==(-1,1,1)
data=Path(sys.argv[1]).read_bytes()
assert hashlib.sha256(data).hexdigest()=="b7411e0c43cb8bc9173e58402c2377f32d2bcffd98be35e87167d00370d02fd8"
q=json.loads(data)["chart"]["result"][0]
days=[datetime.fromtimestamp(z,NY).date() for z in q["timestamp"]]
assert len(days)==len(set(days))==757 and all(2019<=d.year<=2021 for d in days)
assert hashlib.sha256(tr.files(Path("input"),"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
t,x=read("H1",Path("input"),3600)
x={int(z):math.log(c) for z,c in zip(t,x[:,3])}
utc=lambda d:int(datetime.combine(d+timedelta(days=1),time(),timezone.utc).timestamp())
def encode(a,b,asof):
    if b.isoformat() in SHORT or a.isoformat() in SHORT or asof<utc(b):return None
    h0,h1=utc(a),utc(b)
    if h1>=1640995200:return None
    rr=range(h0,h1+1,3600)
    if any(h not in x for h in rr):return None
    return [x[h]-x[h0] for h in rr][1:]
o={}
for a,b in zip(days,days[1:]):
    p=encode(a,b,utc(b))
    if p is None:continue
    assert encode(a,b,utc(b)-1) is None
    k=str(min(4,(b-a).days))
    c=o.setdefault(k,Counter());s,w,end=parse(p);s0,w0,end0=parse(reverse(p))
    assert end0==end
    c["n"]+=1;c["excursion_not_terminal"]+=s!=end
    c["reverse_excursion_changed"]+=s!=s0;c["reverse_order_changed"]+=w!=w0
    c["up_excursion"]+=s==1;c["up_terminal"]+=end==1
print(json.dumps(o,sort_keys=True))
