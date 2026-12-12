from urllib.request import Request,urlopen
from urllib.error import HTTPError,URLError
from hashlib import sha256
import struct,zlib
URL='https://zenodo.org/records/10215364/files/best_bids_n_asks.rds?download=1'
LIMIT=131072
def go():
    rq=Request(URL,headers={'Range':f'bytes=0-{LIMIT-1}','Accept-Encoding':'identity'})
    try:
        with urlopen(rq,timeout=10) as r:
            rg=r.headers.get('Content-Range')
            print('status',r.status,'range',rg,'length',r.headers.get('Content-Length'))
            if r.status!=206 or rg!=f'bytes 0-{LIMIT-1}/533936591':
                print('no range: no body read');return
            b=r.read(LIMIT)
            print('prefix size and hash',len(b),sha256(b).hexdigest())
            if b.startswith(b'\x1f\x8b'):
                s=zlib.decompressobj(31).decompress(b,16)
                print('gzip signature',s[:2], 'R serialization version',struct.unpack('>i',s[2:6])[0] if s.startswith(b'X\n') else None)
            else:print('compression magic',b[:4].hex())
    except (HTTPError,URLError,TimeoutError) as e:
        print(type(e).__name__,getattr(e,'code',None),getattr(e,'reason',''))
if __name__=='__main__':go()
