import csv,gzip,io,json,re,sys
from bisect import bisect_right
from decimal import Decimal as D
from hashlib import sha256
from pathlib import Path
src=Path(sys.argv[1]).read_bytes()
assert sha256(src).hexdigest()=='8d95a956fbb33e221d53db7516014c830321c2b478d524d84607cc65025ea86e'
raw=csv.DictReader(io.StringIO(gzip.decompress(src).decode()))
def sign(x):return int(x>0)-int(x<0)
groups={}
for r in raw:
    if r['symbol']!='XBTUSD':continue
    stamp=r['timestamp'];assert stamp.startswith('2016-11-08D')
    ns=(int(stamp[11:13])*3600+int(stamp[14:16])*60+int(stamp[17:19]))*10**9+int(stamp[20:])
    bs,b,a,az=(D(r[k]) for k in ('bidSize','bidPrice','askPrice','askSize'))
    assert bs>0 and az>0 and a>b>0
    groups.setdefault(ns,set()).add((sign(bs-az),(a+b)/2))
t=sorted(groups);out={};all_s={}
for gap in [5,15]:
    a=[]
    for h in range(1,25):
        cutoff=(h*3600-gap*60)*10**9
        k=bisect_right(t,cutoff)-1
        assert k>=0 and t[k]<=cutoff
        a.append((groups[t[k]],(cutoff-t[k])/1e9))
    ct=dict(opposed=0,agree=0,neutral=0,unresolved=0)
    all_s[gap]=[{s for s,p in v} for v,_ in a]
    for (prev,_),(cur,_) in zip(a,a[1:]):
        s={s for s,p in cur}
        m={sign(x[1]-y[1]) for x in cur for y in prev}
        if len(s)!=1 or len(m)!=1:ct['unresolved']+=1
        elif not (next(iter(s)) and next(iter(m))):ct['neutral']+=1
        elif s==m:ct['agree']+=1
        else:ct['opposed']+=1
    out[gap]=dict(ct,cutoffs=len(a),multi_state=sum(len(q)>1 for q,_ in a),older_than_five=sum(age>300 for _,age in a))
out['changed_sign_with_guard']=sum(x!=y for x,y in zip(all_s[5],all_s[15]))
print(json.dumps(out,indent=2))
