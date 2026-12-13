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
WINDOWS=(60,3600); G=(1,5,15)
def sgn(q):return (q>0)-(q<0)
def run():
    group=defaultdict(list)
    base=Path('../tmp-h1-guard-replicate')
    for day,h in DAYS.items():
        p=base/f'BTCUSDT-trades-{day}.zip'
        assert sha256(p.read_bytes()).hexdigest()==h
        start=int(datetime.fromisoformat(day).replace(tzinfo=timezone.utc).timestamp()*1000)
        x=[[[[0,0,0] for _ in range(60)], [0,0,0]] for i in range(24)]
        prev=None;prevt=-1
        with ZipFile(p) as z:
            assert len(z.namelist())==1
            with z.open(z.namelist()[0]) as f:
                for raw in f:
                    seq,_,q,_,t,b,_=raw.rstrip().split(b',')
                    seq=int(seq);t=int(t)-start
                    assert 0<=t<86400000 and prevt<=t and (prev is None or seq==prev+1)
                    prev,prevt=seq,t
                    assert b in (b'True',b'False') and len(q.split(b'.')[-1])==8
                    v=int(q.replace(b'.',b'')); assert v>=0
                    signed=v if b==b'False' else -v
                    hh,i=divmod(t,3600000)
                    ds=x[hh][1]
                    ds[0]+=v;ds[1]+=signed;ds[2]+=1
                    if i>=3540000:
                        ds=x[hh][0][(i-3540000)//1000]
                        ds[0]+=v;ds[1]+=signed;ds[2]+=1
        for tail,total in x:
            m=[sum(q) for q in zip(*tail)]
            assert m[0]<=total[0] and m[2]<=total[2] and abs(m[1])<=m[0]
            assert m[2]>0
            for w,vals in zip(WINDOWS,(m,total)):
                for g in G:
                    drop=[sum(q) for q in zip(*tail[-g:])]
                    assert 0<=drop[0]<=vals[0] and abs(drop[1])<=drop[0]
                    before=vals[1]-drop[1]
                    cert=abs(before)>drop[0]
                    flip=sgn(before)!=sgn(vals[1])
                    assert not (cert and flip)
                    group[f'{w}s_{g}s'].append((flip,cert,before==0,vals[1]==0,drop[0],vals[0]))
    out={}
    for k,v in sorted(group.items()):
        s=list(map(sum,zip(*v)))
        out[k]=dict(hours=len(v),changed=s[0],certified=s[1],zero_kept=s[2],zero_full=s[3],drop_pct=100*s[4]/s[5])
    return out
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
