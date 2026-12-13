from datetime import datetime,timezone
from hashlib import sha256
from pathlib import Path
from statistics import median
from functools import lru_cache
import sys,json,gzip,csv
H=3600
HASHES={'2020':'cf00dea50649de3d314e5884b86a36a9744ad8272f0825db0aa7f13389b5c532','2021':'3e0a3d9f13ac913e0de20cc0d67e2104c434bb202e045a2638a59395928a2e70'}
def main(folder):
    for year,digest in HASHES.items():
        p=Path(folder)/f"BTCUSD_bitstamp_1min_{year}.csv.gz"
        assert sha256(p.read_bytes()).hexdigest()==digest
        dur=[];cnt=0;hr=None;last=None
        lo=int(datetime(int(year),1,1,tzinfo=timezone.utc).timestamp())
        hi=int(datetime(int(year)+1,1,1,tzinfo=timezone.utc).timestamp())
        with gzip.open(p,'rt') as s:
            for r in csv.DictReader(s):
                t=int(datetime.fromisoformat(r['datetime_utc']).timestamp());assert lo<=t<hi and (last is None or t>last) and t%60==0
                C=t//H; i=t//60%60+1
                if C!=hr:cnt=0;hr=C;w=[];minutes=[]
                cnt+=1;last=t
                o,c,v=(float(r[k]) for k in ('open','close','volume'))
                if v>0 and o!=c:
                    w.append(int(c>o));minutes.append(i)
                if i==60 and cnt==60:dur.append([w,minutes])
        print(json.dumps([year,digest,dur],separators=(',',':')))
if __name__=='__main__':main(sys.argv[1])