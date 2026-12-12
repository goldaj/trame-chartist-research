from urllib.request import build_opener,Request
from urllib.error import URLError
from hashlib import sha256
from previous_input import SameHost,TOTAL
from attribute_input import attrs,START
from pathlib import Path
API='https://zenodo.org/api/records/10215364/files/best_bids_n_asks.rds/content'
def get(a,n):
    b=a+n-1; q=Request(API,headers={'Range':f'bytes={a}-{b}','Accept-Encoding':'identity'})
    with build_opener(SameHost()).open(q,timeout=8) as r:
        cr=r.headers.get('Content-Range')
        if r.status!=206 or cr!=f'bytes {a}-{b}/{TOTAL}':
            raise ValueError(f'not exact {r.status} {cr}')
        x=r.read(n);assert len(x)==n
        print('exact',a,b,len(x),sha256(x).hexdigest())
        return x
def run():
    try:
        p=Path('quote-cache/0-33554431.part')
        with p.open('rb') as f:known=f.read(16384)
        actual=get(0,16384);assert actual==known
        print('prefix equality passed')
        attrs(get(START,4096))
    except (URLError,TimeoutError,AssertionError,ValueError,OSError) as e:
        print('not verified',type(e).__name__,getattr(e,'code',None),str(e))
if __name__=='__main__':run()
