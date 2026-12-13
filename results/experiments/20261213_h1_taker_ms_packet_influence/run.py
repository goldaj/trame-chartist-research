from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
from collections import defaultdict
import json
DAYS={
 "2021-11-01":"730fa05fe2abb736601bdd634c13752a63d4d7b3b6756d713ba37adf65a51145",
 "2021-11-08":"b29a2cbbb7338b4033738d61171d4c630b1a0b971369e056e76b61ef5997b7dd",
 "2021-11-22":"11a4081001727b4a0d478124c80d67500deb60b2ef7cc4caa63e0e102fab340f",
}
def sgn(q):return (q>0)-(q<0)
def record(tape,one):
    net=sum(v[0] for v in tape.values())
    s=sgn(net)
    signed=max(s*v[0] for v in tape.values())*s
    single=max(s*x for x in one)*s
    g=max(tape,key=lambda t:(tape[t][1],-t))
    gross=tape[g][0]
    assert all(abs(n)<=v for n,v in tape.values())
    return net,signed,single,gross
assert record({0:[11,11],1:[-10,10]},[11,-10])==(1,11,11,11)
out=defaultdict(int)
for day,h in DAYS.items():
    p=Path('../tmp-h1-guard-replicate')/f'BTCUSDT-trades-{day}.zip'
    assert sha256(p.read_bytes()).hexdigest()==h
    start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*1000)
    by=[(defaultdict(lambda:[0,0]),[]) for _ in range(24)]
    prev=None;prevt=-1
    with ZipFile(p) as z:
        assert len(z.namelist())==1
        with z.open(z.namelist()[0]) as f:
            for raw in f:
                seq,_,q,_,t,b,_=raw.rstrip().split(b',')
                seq=int(seq);t=int(t)-start
                assert 0<=t<86400000 and prevt<=t and (prev is None or seq==prev+1)
                prev,prevt=seq,t
                hh,i=divmod(t,3600000)
                if i<3540000:continue
                assert b in (b'True',b'False') and len(q.split(b'.')[-1])==8
                v=int(q.replace(b'.',b'')); assert v>=0
                x=v if b==b'False' else -v
                d,a=by[hh]
                d[i][0]+=x;d[i][1]+=v;a.append(x)
    for d,a in by:
        assert sum(a)==sum(z[0] for z in d.values())
        q,*e=record(d,a)
        assert q!=0
        out['hours']+=1
        out['repeated_ms_hours']+=len(a)>len(d)
        for k,r in zip(('same_net_ms','individual','gross_ms'),e):
            out[k+'_flip']+=q*(q-r)<0
            out[k+'_zero']+=q-r==0
print(json.dumps(out,sort_keys=True))
