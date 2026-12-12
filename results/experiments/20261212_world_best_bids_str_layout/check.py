from urllib.request import Request,urlopen,build_opener,HTTPRedirectHandler
from urllib.parse import urlparse
import struct
import re
from collections import Counter
URL='https://zenodo.org/records/10215364/files/best_bids_n_asks.rds?download=1'
TOTAL=533936591
CHUNK=16384
class SameHost(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        u=urlparse(newurl)
        if u.scheme!='https' or u.hostname!='zenodo.org':
            raise ValueError('redirect outside expected publisher')
        return super().redirect_request(req,fp,code,msg,headers,newurl)
def read(start):
    end=start+CHUNK-1
    req=Request(URL,headers={'Range':f'bytes={start}-{end}','Accept-Encoding':'identity'})
    with build_opener(SameHost()).open(req,timeout=10) as r:
        assert r.status==206 and r.headers['Content-Range']==f'bytes {start}-{end}/{TOTAL}', (r.status,r.headers.get('Content-Range'))
        x=r.read(CHUNK);assert len(x)==CHUNK
        return x
def entry(x,o):
    flag,n=struct.unpack_from('>Ii',x,o)
    if flag&255!=9: raise ValueError('non-CHARSXP')
    if n < -1: raise ValueError('negative string length')
    e=o+8+max(n,0)
    if e>len(x):raise EOFError
    return n,x[o+8:e],e
iso=re.compile(rb'\d{4}-\d{2}-\d{2}[ T]\d{2}:\d{2}:\d{2}(\.\d+)?(Z|[+-]\d{2}:?\d{2})?$')
def scan(x,start):
    o=start; lengths=Counter(); kinds=Counter()
    while o+8<=len(x):
        try:n,s,end=entry(x,o)
        except EOFError:break
        except ValueError:return lengths,kinds,o,False
        lengths[n]+=1
        kinds['NA' if n<0 else 'ISO-datetime' if iso.fullmatch(s) else 'numeric ASCII' if s.isdigit() else 'other']+=1
        o=end
    return lengths,kinds,o,True
def run():
    x=read(0);assert x.startswith(b'X\n')
    vals=struct.unpack_from('>4I',x,14)
    assert (vals[0]&255,vals[1],vals[2]&255,vals[3])==(19,4,16,14008241)
    counts,classes,_,ok=scan(x,30)
    print('prefix complete entry lengths',counts,'kinds',classes,'all chars',ok)
    if not(ok and len(counts)==1):return
    n=next(iter(counts));step=8+max(n,0)
    dest=30+vals[3]*step
    assert 0<dest-16*step<dest<TOTAL-CHUNK
    edge=read(dest-16*step)
    o=0
    for _ in range(16):
        lens,_,o=entry(edge,o)
        assert lens==n
    assert o==16*step
    flags,n=struct.unpack_from('>II',edge,o)
    print('second column position',dest,'sexptype',flags&255,'length field',n,'matches first n',n==vals[3])
if __name__=='__main__':run()
