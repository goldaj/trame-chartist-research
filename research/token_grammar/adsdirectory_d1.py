"""Look up the outer ZIP directory only, without opening any member."""
import argparse
from collections import Counter
import hashlib
import io
import json
from pathlib import Path, PurePosixPath
import re
import struct
import urllib.error
import urllib.request
import zipfile

URL=('https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/'
     'ads/ADS_All_Vintages-zip.zip?hash=4E6B77E5055CA510D1E653F4DD7395C2&la=en&sc_lang=en')
TOTAL = 171809792
TAIL = 65557
SIG = b'PK\x05\x06'
PROTOCOL = 'c586d03b52074522f127a2bd4c9a1273232045bf'

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a,**kw):
        return None

def catalog(blob,total):
    end = len(blob)
    while True:
        off = blob.rfind(SIG,0,end)
        if off < 0:
            raise ValueError('EOCD not found')
        if off+22 <= len(blob):
            _,disk,cd_disk,on_disk,count,size,start,comment = struct.unpack_from('<4s4H2LH',blob,off)
            if off+22+comment == len(blob):
                break
        end=off
    if disk or cd_disk or on_disk!=count or count==65535 or max(size,start)==4294967295:
        raise ValueError('not ordinary single-disk ZIP')
    if total<len(blob) or start+size!=total-len(blob)+off or count*46>size:
        raise ValueError('inconsistent central directory bounds')
    r=dict(member_count=count, directory_bytes=size, tail_sha256=hashlib.sha256(blob).hexdigest(),
           values_read=0)
    if start < total-len(blob):
        return dict(r,verdict='directory outside requested range')
    with zipfile.ZipFile(io.BytesIO(blob)) as z:
        a=z.infolist()
        if len(a)!=count or not all(i.header_offset < start+len(blob)-total for i in a):
            raise ValueError('inconsistent member metadata')
        plain=[i for i in a if not i.is_dir()]
        out=dict(extensions=dict(Counter(PurePosixPath(i.filename).suffix.lower() for i in plain)),
                 compressed_sizes=sorted(i.compress_size for i in plain),
                 uncompressed_sizes=sorted(i.file_size for i in plain),
                 named_pre2022=sum(len(y)==1 and 2017<=int(y[0])<=2021
                     for i in plain if (y:=re.findall(r'(?<!\d)(?:19|20)\d\d(?!\d)',i.filename))))
        return dict(r,verdict='central directory only',**out)

def check():
    for comment in (b'',b'qualification only'):
        b=io.BytesIO()
        with zipfile.ZipFile(b,'w') as z:
            z.writestr('ads_2019.xlsx',b'fake content')
            z.comment=comment
        p=b.getvalue()
        assert catalog(p[-130:],len(p))['named_pre2022']==1
        assert catalog(p[-(22+len(comment)):],len(p))['verdict']=='directory outside requested range'
        try:
            catalog(p[:-1],len(p)-1)
        except ValueError:
            pass
        else:
            raise AssertionError('truncated footer accepted')
    return 6

def fetch():
    want=f'{TOTAL-TAIL}-{TOTAL-1}'
    req=urllib.request.Request(URL,headers={'Range':f'bytes={want}','Accept-Encoding':'identity',
                                            'User-Agent':'TRAME-source-audit/1.0'})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=16) as r:
            if r.status!=206 or r.headers.get('Content-Range')!=f'bytes {want}/{TOTAL}' or r.headers.get('Content-Encoding','identity').lower()!='identity':
                return dict(http_status=r.status, bytes_read=0,verdict='range not qualified')
            blob=r.read(TAIL+1)
            if len(blob)!=TAIL:
                return dict(http_status=r.status,bytes_read=len(blob),verdict='range length not qualified')
            try:
                return dict(http_status=r.status,bytes_read=len(blob),**catalog(blob,TOTAL))
            except (ValueError,zipfile.BadZipFile,UnicodeError) as e:
                return dict(http_status=r.status,bytes_read=len(blob),verdict='directory not qualified',
                            parse_error=type(e).__name__)
    except urllib.error.HTTPError as e:
        return dict(http_status=e.code,bytes_read=0,verdict='HTTP error')
    except (TimeoutError,urllib.error.URLError) as e:
        return dict(error_type=type(e).__name__,bytes_read=0,verdict='transport error')

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--fetch',action='store_true')
    o=p.parse_args()
    passed=check()
    if o.fetch and not o.cache.exists():
        o.cache.write_text(json.dumps(fetch()))
    print(json.dumps(dict(json.loads(o.cache.read_text()),protocol=PROTOCOL,btc_fit=False,
                          fixture_assertions=passed),indent=2,sort_keys=True))
