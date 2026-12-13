import json,tempfile,subprocess
from datetime import datetime
from pathlib import Path
from collections import Counter
from decimal import Decimal
def n(v):return Decimal(str(v))
start=int(datetime.fromisoformat('2021-07-01T23:55:00+00:00').timestamp())*1000
end=start+60000
def fetch(path,url,params,zipped=False):
    args=['curl','-sS','--max-time','12','--max-filesize','262144','--get',url,'-w','%{http_code}','-o',str(path)]
    if zipped:args+=['--compressed','-H','Accept-Encoding: gzip']
    for k,v in params.items():args+=['--data-urlencode',f'{k}={v}']
    call=subprocess.run(args,capture_output=True,text=True)
    s=dict(http=call.stdout.strip(),code=call.returncode)
    if not call.returncode and s['http']=='200':
        assert path.stat().st_size<=262144
        return s,path.read_text()
    return s,None
with tempfile.TemporaryDirectory() as work:
    p=Path(work)
    k,kraw=fetch(p/'k','https://futures.kraken.com/api/history/v3/market/PI_XBTUSD/executions',
        {'since':start,'before':end,'sort':'asc','count':500})
    t,traw=fetch(p/'t','https://api.tardis.dev/v1/data-feeds/cryptofacilities',
        {'from':'2021-07-01','offset':1435,'sliceSize':1,'filters':'[{"channel":"trade","symbols":["PI_XBTUSD"]}]'},True)
    cases={}
    if kraw is not None:
        z=json.loads(kraw)
        items=z['elements'];assert z['len']==len(items)
        assert all(start<=a['timestamp']<end for a in items)
        es=[a['event']['Execution']['execution'] for a in items]
        ek=[(int(a['timestamp']),a['takerOrder']['direction'].lower(),n(a['quantity']),n(a['price'])) for a in es]
        ids={a['uid'] for a in es if a.get('uid')}
        k.update(events=len(es),ids=len(ids),has_next=bool(z.get('continuationToken')),
                 wrapper_diff=sum(a['timestamp']!=b['timestamp'] for a,b in zip(items,es)),
                 outside_execution_minute=sum(not(start<=a[0]<end) for a in ek))
        cases['k']=(Counter(ek),ids)
    if traw is not None:
        es=[json.loads(line.split(' ',1)[1]) for line in traw.splitlines()]
        es=[a for a in es if a.get('feed')=='trade']
        assert all(a['product_id']=='PI_XBTUSD' for a in es)
        ek=[(int(a['time']),a['side'].lower(),n(a['qty']),n(a['price'])) for a in es]
        ids={a['uid'] for a in es if a.get('uid')}
        t.update(events=len(es),ids=len(ids),outside_execution_minute=sum(not(start<=a[0]<end) for a in ek))
        cases['t']=(Counter(ek),ids)
    out=dict(kraken=k,tardis=t)
    if len(cases)==2:
        K,I=cases['k'];T,J=cases['t']
        out.update(shared_ids=len(I&J),shared_exact_multiset=sum((K&T).values()),
                    kraken_only=sum((K-T).values()),tardis_only=sum((T-K).values()))
    print(json.dumps(out,sort_keys=True))
