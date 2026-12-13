import csv,gzip,hashlib,sys,json,statistics
from pathlib import Path
from datetime import datetime,timezone
FILES={2020:'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532',
2021:'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
words={'anchor':'+---+','mirror':'-+++-','alt12':'-+-+-+-+-+-+'}
limits=(5,15,30,60)
def year(y):return int(datetime(y,1,1,tzinfo=timezone.utc).timestamp())
def evaluate(path):
    out={}
    for y,h in FILES.items():
        p=Path(path)/f'BTCUSD_bitstamp_1min_{y}.csv.gz';assert hashlib.sha256(p.read_bytes()).hexdigest()==h
        hist={k:[] for k in words};nn=0;prev=None;hour=None;m=[]
        with gzip.open(p,'rt') as f:
            for r in csv.DictReader(f):
                t=int(datetime.fromisoformat(r['datetime_utc']).timestamp());assert year(y)<=t<year(y+1) and t%60==0 and (prev is None or t>prev);prev=t
                key=t//3600
                if key!=hour:m=[];hour=key
                a,b=float(r['open']),float(r['close'])
                v='+' if b>a else '-' if b<a else None
                if not float(r['volume'])>0:v=None
                m.append((t//60%60+1,v))
                if t%3600==3540 and len(m)==60:
                    nn+=1;valid=[(ts,sg) for ts,sg in m if sg];sequence=''.join(c for _,c in valid)
                    for k,w in words.items():
                        i=sequence.find(w)
                        if i>=0:hist[k].append(valid[i+len(w)-1][0])
        out[y]=dict(hours=nn,arms={k:dict(first_by={n:sum(t<=n for t in V) for n in limits},
           median=statistics.median(V),censored=nn-len(V)) for k,V in hist.items()})
    return out
if __name__=='__main__':print(json.dumps(evaluate(sys.argv[1]),indent=2))
