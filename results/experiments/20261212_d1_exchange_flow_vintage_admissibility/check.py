from urllib.request import Request,urlopen
from urllib.parse import urlparse
from hashlib import sha256
from struct import unpack
import re,zlib
URL='https://zenodo.org/records/10215364/files/clean_flows_and_balances_hourly.rds?download=1'
LIMIT=65536
def run():
    try:
        req=Request(URL,headers={'Range':f'bytes=0-{LIMIT-1}','Accept-Encoding':'identity'})
        with urlopen(req,timeout=10) as r:
            rg=r.headers.get('Content-Range','')
            assert r.status==206 and re.fullmatch(r'bytes 0-65535/\d+',rg) and urlparse(r.geturl()).hostname=='zenodo.org'
            raw=r.read(LIMIT);assert len(raw)==LIMIT
        f='gzip' if raw[:2]==b'\x1f\x8b' else 'uncompressed'
        b=zlib.decompressobj(31).decompress(raw,64) if f=='gzip' else raw[:64]
        print('bytes and range',len(raw),rg,sha256(raw).hexdigest(),'compression',f)
        if b.startswith(b'X\n'):
            v,w,m=unpack('>3I',b[2:14]); k=14
            if v==3:k+=4+unpack('>I',b[14:18])[0]
            print('XDR version',v,'root type and length',unpack('>2I',b[k:k+8]))
    except Exception as e:print('not verified',type(e).__name__,str(e))
if __name__=='__main__':run()
