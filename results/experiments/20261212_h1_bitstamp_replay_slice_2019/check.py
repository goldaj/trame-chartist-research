from urllib.parse import urlencode
from urllib.request import build_opener,Request
from urllib.error import HTTPError,URLError
from hashlib import sha256
from gzip import GzipFile
from io import BytesIO
from collections import Counter
import json
import numpy as np
from research.s3r_exotic.booktick_h1_285 import ns
from research.s3r_exotic.shelf_h1_274 import NoRedirect
URL='https://api.tardis.dev/v1/data-feeds/bitstamp?'+urlencode({
    'from':'2019-07-01','offset':30,'sliceSize':5,
    'filters':json.dumps([{'channel':'diff_order_book','symbols':['btcusd']}],separators=(',',':'))})
def run():
    try:
        req=Request(URL,headers={'User-Agent':'TRAME-historical-research/1','Accept-Encoding':'gzip'})
        with build_opener(NoRedirect()).open(req,timeout=12) as r:
            assert r.status==200 and r.geturl()==URL and r.headers.get('Content-Encoding','').lower()=='gzip'
            raw=r.read(2*1024**2+1);assert len(raw)<=2*1024**2
    except (HTTPError,URLError,TimeoutError,AssertionError) as e:
        print('source not read',type(e).__name__,getattr(e,'code',None));return
    print('compressed bytes and hash',len(raw),sha256(raw).hexdigest())
    with GzipFile(fileobj=BytesIO(raw)) as r:
        body=r.read(8*1024**2+1);assert len(body)<=8*1024**2
    ctr=Counter();recv=[];delay=[];outside=0
    start=ns('2019-07-01T00:30:00Z');minute=60*10**9
    for line in body.decode('utf8').splitlines():
        if line.strip().lower()=='disconnect':ctr['disconnect']+=1;continue
        if not line.strip():continue
        ts,_,m=line.partition(' ');t=ns(ts);q=json.loads(m);d=q.get('data',{})
        outside+=int(not start<=t<start+5*minute)
        ctr['messages']+=1
        if q.get('generated') is True:ctr['generated']+=1
        if q.get('channel')!='diff_order_book_btcusd':ctr['other_channel']+=1;continue
        if q.get('event')=='data':
            v=d.get('microtimestamp')
            if isinstance(v,(str,int)) and str(v).isdigit():
                recv.append(t);delay.append(t-1000*int(v))
    print('outside',outside,'decoded size',len(body),'fields',dict(ctr))
    assert outside==0
    a=np.asarray(recv,dtype=np.int64);b=np.asarray(delay,dtype=np.int64)
    if a.size:
        print('eligible',len(a),'negative',int(sum(b<0)),'backward receives',int(sum(np.diff(a)<0)),
              'lag ms quantiles',np.quantile(b/1e6,[.05,.5,.95]).tolist())
        cuts=start+minute*np.arange(5)+30*10**9
        ghost=((a[:,None]-b[:,None]<cuts)&(a[:,None]>=cuts)).sum(0)
        print('cuts with one or more ghosts',int(sum(ghost>0)),'total eligible ghost counts',int(sum(ghost)))
if __name__=='__main__':run()
