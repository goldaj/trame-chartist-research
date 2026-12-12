from io import BytesIO
from struct import pack,unpack
from collections import Counter
from hashlib import sha256
from urllib.request import build_opener,Request
from urllib.error import URLError
from previous_input import SameHost,URL,TOTAL
import re
CHUNK=1048576
class Reader:
    def __init__(self,f,cap):self.f=f;self.cap=cap;self.pos=0
    def take(self,n):
        if not 0<=n<=self.cap-self.pos:raise EOFError('cap or EOF')
        parts=[]
        while n:
            b=self.f.read(n)
            if not b:raise EOFError('truncated stream')
            parts.append(b);self.pos+=len(b);n-=len(b)
        return b''.join(parts)
    def tagged(self):return unpack('>Ii',self.take(8))
    def entry(self):
        flag,n=self.tagged()
        if flag&255!=9:raise ValueError('not CHARSXP')
        if not -1<=n<=1024:raise ValueError('unsupported CHAR length')
        return None if n==-1 else self.take(n)
def fixture():
    s=[b'btc_usd',b'bitstamp',b'',None,b'BTC']
    data=b''.join(pack('>Ii',9,-1 if v is None else len(v))+(v or b'') for v in s)
    nxt=pack('>Ii',14,len(s))
    class Fragment(BytesIO):
        def read(self,n):return super().read(min(n,3))
    r=Reader(Fragment(data+nxt),len(data+nxt))
    assert [r.entry() for _ in s]==s and r.pos==len(data) and r.tagged()==(14,len(s))
    for raw,errors,steps in [(data[:-1],EOFError,5),(data+nxt[:-1],EOFError,6),(pack('>Ii',9,-2),ValueError,1),(pack('>Ii',14,8),ValueError,1)]:
        rr=Reader(Fragment(raw),len(raw))
        try:
            for i in range(steps):rr.entry() if i<5 else rr.tagged()
        except errors:pass
        else:raise AssertionError('negative fixture accepted')
    print('positive fragmented stream and four negative fixtures passed')
def classify(s):
    if s is None:return 'NA'
    k=s.lower()
    good={b'btc_usd',b'xbt_usd',b'btc_eur',b'xbt_eur',b'btc_jpy',b'btc/usd',b'xbt/usd',b'btcusdt',b'ethusdt',b'eth_usd',
          b'bitfinex',b'binance',b'bitmex',b'coinbase',b'bitstamp',b'bittrex',b'kraken'}
    if k in good:return k.decode()
    if re.fullmatch(rb'[A-Za-z]{3}[-_/][A-Za-z]{3}',s):return '3-separator-3'
    if re.fullmatch(rb'[A-Za-z0-9._:/-]+',s):return 'other identifier'
    return 'other'
def run():
    fixture()
    req=Request(URL,headers={'Range':f'bytes=0-{CHUNK-1}','Accept-Encoding':'identity'})
    try:
        with build_opener(SameHost()).open(req,timeout=10) as r:
            assert r.status==206 and r.headers['Content-Range']==f'bytes 0-{CHUNK-1}/{TOTAL}'
            x=r.read(CHUNK);assert len(x)==CHUNK
    except (URLError,TimeoutError,AssertionError) as e:
        print('archive not read',type(e).__name__,str(e));return
    r=Reader(BytesIO(x),len(x))
    assert r.take(2)==b'X\n';assert unpack('>III',r.take(12))[0]==2
    f,n=r.tagged();assert f&255==19 and n==4
    f,n=r.tagged();assert f&255==16 and n==14008241
    count=0;kinds=Counter();lengths=Counter()
    for _ in range(n):
        try:s=r.entry()
        except EOFError:break
        count+=1;kinds[classify(s)]+=1;lengths[-1 if s is None else len(s)]+=1
    print('bytes',len(x),'sha256',sha256(x).hexdigest(),'complete entries',count,'lengths',lengths,'classes',kinds)
if __name__=='__main__':run()
