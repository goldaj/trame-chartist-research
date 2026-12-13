import json,sys,collections as C
from pathlib import Path
from datetime import datetime
import subprocess
url='https://futures.kraken.com/api/history/v3/market/PI_XBTUSD/orders'
for year in (2019,2020):
    lo=int(datetime.fromisoformat(f'{year}-07-01T23:55:00+00:00').timestamp())*1000
    p=Path(f'/tmp/trame-kraken-{year}-2355.json')
    args=['curl','-sS','--max-time','12','--max-filesize','262144','--get',url,
        '--data-urlencode',f'since={lo}','--data-urlencode',f'before={lo+1000}',
        '--data-urlencode','sort=asc','--data-urlencode','count=500','-o',str(p),'-w','%{http_code}']
    call=subprocess.run(args,capture_output=True,text=True)
    stats=dict(year=year,http=call.stdout.strip(),code=call.returncode)
    if not call.returncode and call.stdout=='200':
        x=json.loads(p.read_bytes());a=x['elements'];t=[z['timestamp'] for z in a]
        assert len(t)==x['len'] and all(lo<=v<lo+1000 for v in t)
        stats.update(events=len(a),unique=len({z['uid'] for z in a}),timestamps=len(set(t)),
            nonmonotone=sum(q>p for q,p in zip(t,t[1:])),
            continuation=bool(x.get('continuationToken')),
            types=C.Counter(k for z in a for k in z['event']))
    print(json.dumps(stats),flush=True)

