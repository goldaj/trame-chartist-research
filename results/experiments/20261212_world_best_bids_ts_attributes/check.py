from urllib.request import build_opener,Request
from urllib.parse import urlparse
from urllib.error import URLError
from hashlib import sha256
from struct import unpack_from
import json
from previous_input import SameHost,URL,TOTAL
START=197738503+8+14008241*8
N=4096
STOP=START+N-1
MD='md5:1caff41f82fb18f07826144b9d3f2dee'
NAME='best_bids_n_asks.rds'
META='https://zenodo.org/api/records/10215364/files/'+NAME
def fetch(url):
    q=Request(url,headers={'Range':f'bytes={START}-{STOP}','Accept-Encoding':'identity'})
    with build_opener(SameHost()).open(q,timeout=8) as r:
        cr=r.headers.get('Content-Range')
        assert r.status==206 and cr==f'bytes {START}-{STOP}/{TOTAL}', (r.status,cr)
        b=r.read(N);assert len(b)==N
        return b
def metadata():
    with build_opener(SameHost()).open(Request(META,headers={'Accept':'application/json'}),timeout=8) as r:
        body=r.read(16385);assert len(body)<=16384
        item=json.loads(body)
    assert item['key']==NAME and item['checksum']==MD and item['size']==TOTAL
    u=item['links']['content'];v=urlparse(u)
    assert v.hostname=='zenodo.org' and v.scheme=='https'
    print('official content link metadata matched')
    return u
def attrs(b):
    pos=0;syms=[]
    def u():
        nonlocal pos
        assert pos+4<=len(b)
        x=unpack_from('>I',b,pos)[0];pos+=4;return x
    def obj(depth=0):
        nonlocal pos
        assert depth<12
        z=u();k=z&255;has=bool(z&512);tag=bool(z&1024)
        if k==254:return None
        if k==255:
            i=z>>8 or u()
            assert 0<i<=len(syms);return syms[i-1]
        if k==1:
            s=obj(depth+1);syms.append(s);return s
        if k==2:
            if has:obj(depth+1)
            key=obj(depth+1) if tag else None
            value=obj(depth+1)
            return [(key,value)]+(obj(depth+1) or [])
        if k==9:
            n=u();assert n<=64
            s=b[pos:pos+n].decode('ascii');pos+=n;return s
        if k==16:
            n=u();assert n<=16
            v=[obj(depth+1) for _ in range(n)]
            if has:obj(depth+1)
            return v
        raise ValueError(f'not a supported attribute SEXP: {k}')
    v=obj()
    assert isinstance(v,list)
    safe={'class','tzone','units','names'}
    for k,value in v:
        if k in safe and isinstance(value,list) and all(x in {'POSIXct','POSIXt','UTC','GMT','seconds','minutes',''} for x in value):
            print('recognized attribute',k,value)
        else:print('attribute not semantically interpreted')
    f=u();n=u();print('next field type',f&255,'length',n,'offset',START+pos-8)
def run():
    try:b=fetch(URL)
    except (URLError,TimeoutError,AssertionError) as e:
        print('direct range not verified',type(e).__name__,str(e))
        try:b=fetch(metadata())
        except (URLError,TimeoutError,AssertionError,KeyError,ValueError) as e:
            print('official API fallback not verified',type(e).__name__,str(e));return
    print('exact bytes verified',len(b),START,sha256(b).hexdigest())
    attrs(b)
if __name__=='__main__':run()
