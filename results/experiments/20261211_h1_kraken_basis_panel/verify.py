from pathlib import Path
import json,sys,hashlib
v={};dup=0
for d in sys.argv[1:]:
    for p in sorted(Path(d).glob('*.json')):
        raw=p.read_bytes()
        q=json.loads(raw)['result']
        if not q['timestamp']:continue
        print(p.name,hashlib.sha256(raw).hexdigest())
        for t,x in zip(q['timestamp'],q['data']['basis']):
            assert t<1640995200 and t%3600==0
            if t in v:
                assert v[t]==x
                dup+=1
            v[t]=x
a=sorted(v)
assert all(x is not None for x in v.values())
print(dict(complete=len(a)-1,overlap=dup,first=a[0],last=a[-1],holes=sum(b-a!=3600 for a,b in zip(a,a[1:]))))
