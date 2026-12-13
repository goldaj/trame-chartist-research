import json,tempfile,subprocess
from datetime import datetime
from pathlib import Path
from collections import Counter
with tempfile.TemporaryDirectory() as d:
    p=Path(d)/'body'
    call=subprocess.run(['curl','-sS','--compressed','-H','Accept-Encoding: gzip','--max-time','15','--max-filesize','262144','--get',
      'https://api.tardis.dev/v1/data-feeds/cryptofacilities','--data-urlencode','from=2021-07-01',
      '--data-urlencode','offset=1435','--data-urlencode','sliceSize=1','--data-urlencode',
      'filters=[{"channel":"trade","symbols":["PI_XBTUSD"]}]','-w','%{http_code}','-o',str(p)],capture_output=True,text=True)
    s=dict(http=call.stdout.strip(),code=call.returncode)
    if not call.returncode and s['http']=='200':
        assert p.stat().st_size<=262144
        msgs=Counter(); uids=set(); dif=[]; first_sec=0; early=0; n=0
        start=int(datetime.fromisoformat('2021-07-01T23:55:00+00:00').timestamp())*1000
        for line in p.read_text().splitlines():
            local,obj=line.split(' ',1)
            t=datetime.fromisoformat(local.replace('Z','+00:00')).timestamp()*1000
            m=json.loads(obj);f=m.get('feed','null');msgs[f]+=1
            if f!='trade':continue
            assert m.get('product_id')=='PI_XBTUSD'
            at=int(m['time'])
            if m.get('uid'):uids.add(m['uid'])
            n+=1;first_sec+=start<=at<start+1000;early+=at<start;dif.append(t-at)
        s.update(messages=dict(msgs),trades=n,unique_trade_ids=len(uids),first_second=first_sec,
                 exchange_before_minute=early,clock_diff_nonzero=sum(abs(x)>.0001 for x in dif),
                 delay_range_ms=[round(min(dif),3),round(max(dif),3)] if dif else None)
    print(json.dumps(s,sort_keys=True))
