import runpy,sys,json
from pathlib import Path
from datetime import datetime,timezone
import numpy as np
_,gram=sys.argv;sys.argv=[gram]
g=runpy.run_path(gram)
assert [g["out"][y]["counts"]["signed"] for y in (2020,2021)]==[92,109]
parse=g["parse"];t,x=g["read"]("H1",Path("input"),3600)
start=int(datetime.fromisoformat("2017-01-01").replace(tzinfo=timezone.utc).timestamp())
val=1e4*np.log(x[:,3]/x[:,0])
def enc(x,h):return np.rint(np.asarray(x)/h).astype(int)
ts=np.arange(3)*3600
assert parse(enc([2.24,2.1,2.38],.1),ts,"signed")
assert not parse(enc([2.24,2.1,2.38],1),ts,"signed")
def calc(h):
    x=enc(val,h)
    p=parse(x,t,"signed")
    z=len(x)-5417
    assert parse(x[:z],t[:z],"signed")==[p0 for p0 in p if p0[0]<t[z]]
    return {i:(s,j) for i,s,j in p if i>=start},int(sum((x==0)&(t>=start)))
base,e0=calc(1)
out={}
for h in (.1,1,5):
    d,z=calc(h)
    a=d.keys()&base.keys()
    out[h]=dict(n=len(d),shared=len(a),sign_shared=sum(d[k][0]==base[k][0] for k in a),
      exact_shared=sum(d[k]==base[k] for k in a),zeros=z)
print(json.dumps(dict(n=int(sum(t>=start)),out=out),sort_keys=True))
