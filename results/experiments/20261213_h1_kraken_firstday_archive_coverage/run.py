from datetime import datetime,timezone
from pathlib import Path
from statistics import median
import csv,gzip,hashlib,json
from collections import Counter
import sys
US=1000000;MIN=60*US
def run(folder):
    folder=Path(folder); out={}
    for month in ('01','04','07','10'):
        d=f'2021-{month}-01'
        prefix=folder/month
        m={'preflight':prefix.with_suffix('.status').read_text().split()}
        follow=prefix.with_suffix('.follow')
        if not follow.exists():out[d]=m;continue
        m['transport']=follow.read_text().split()
        if m['transport'][0]!='200' or m['transport'][-1]!='0':
            out[d]=m;continue
        p=prefix.with_suffix('.gz')
        assert p.stat().st_size<=2097152
        m['sha256']=hashlib.sha256(p.read_bytes()).hexdigest()
        start=int(datetime.fromisoformat(d).replace(tzinfo=timezone.utc).timestamp())*US
        stop=start+86400*US; prev=0
        delay=[]; active=Counter(); crosses=market_out=receive_out=0; sy=set();side=Counter()
        with gzip.open(p,'rt') as f:
            R=csv.DictReader(f)
            assert R.fieldnames==['exchange','symbol','timestamp','local_timestamp','id','side','price','amount']
            for row in R:
                assert row['exchange']=='kraken'
                sy.add(row['symbol']);side[row['side']]+=1
                e=int(row['timestamp']);r=int(row['local_timestamp'])
                assert r>=prev;prev=r
                delay.append(r-e)
                market_out+=not(start<=e<stop);receive_out+=not(start<=r<stop)
                crosses+=e//MIN!=r//MIN
                if start<=r<stop:active[(r-start)//MIN]+=1
        assert sy=={'XBT/USD'} or sy=={'XBT-USD'}
        hist=Counter()
        for o in range(1,24):
            end=o*60-5
            n=sum(i in active for i in range(end-12,end))
            hist[n]+=1
        m.update(dict(rows=len(delay),symbol=list(sy),side=side,receive_minutes=len(active),
            first_last_receive_minute=[min(active),max(active)],delay_us=[min(delay),median(delay),max(delay)],
            negative_delay=sum(x<0 for x in delay),minute_crossings=crosses,
            market_outside_date=market_out,receive_outside_date=receive_out,window_active_minute_hist=dict(sorted(hist.items())),
            all12=hist[12],mixed=sum(hist[q] for q in range(1,12)),no_activity=hist[0]))
        out[d]=m
    print(json.dumps(out,indent=2))
if __name__=='__main__':run(sys.argv[1])
