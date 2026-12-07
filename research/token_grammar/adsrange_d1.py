"""One bounded range request; metadata only."""
import argparse
import hashlib
import io
import json
from pathlib import Path
import re
import urllib.error
import urllib.request

URL = ('https://www.philadelphiafed.org/-/media/FRBP/Assets/Surveys-And-Data/'
       'ads/ADS_All_Vintages-zip.zip?hash=4E6B77E5055CA510D1E653F4DD7395C2&la=en&sc_lang=en')
SIZE = 4096

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def assess(status, headers, body):
    if status != 206:
        return {'status':status, 'bytes_read':0, 'verdict':'no partial response'}
    match = re.fullmatch(r'bytes 0-(\d+)/(\d+)', headers.get('Content-Range',''))
    if not match or headers.get('Content-Encoding','identity').lower() != 'identity':
        return {'status':status, 'bytes_read':0, 'verdict':'range or encoding not qualified'}
    end,total = map(int, match.groups())
    if not 0 <= end < SIZE or not end < total:
        return {'status':status, 'bytes_read':0, 'verdict':'range or encoding not qualified'}
    prefix = body.read(SIZE+1)
    if len(prefix) != end+1 or prefix[:4] != b'PK\x03\x04':
        return {'status':status, 'bytes_read':len(prefix), 'verdict':'unexpected size or signature'}
    return {'status':status, 'bytes_read':len(prefix), 'total_advertised_bytes':total,
            'prefix_sha256':hashlib.sha256(prefix).hexdigest(),
            'verdict':'ZIP prefix only'}

def fixtures():
    assert assess(200,{},None)['bytes_read']==0
    assert assess(206,{'Content-Range':'bytes 0-3/100'},io.BytesIO(b'PK\x03\x04'))['verdict']=='ZIP prefix only'
    assert assess(206,{'Content-Range':'bytes 0-8191/10000'},None)['bytes_read']==0
    return 3

def fetch():
    req=urllib.request.Request(URL,headers={'Range':'bytes=0-4095','Accept-Encoding':'identity',
                                            'User-Agent':'TRAME-source-audit/1.0'})
    try:
        with urllib.request.build_opener(NoRedirect()).open(req, timeout=16) as r:
            return assess(r.status,r.headers,r)
    except urllib.error.HTTPError as ex:
        return {'status':ex.code,'bytes_read':0,'verdict':'no partial response'}
    except (urllib.error.URLError, TimeoutError) as ex:
        return {'error_type':type(ex).__name__,'bytes_read':0,'verdict':'transport error'}

if __name__=='__main__':
    p=argparse.ArgumentParser()
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--fetch',action='store_true')
    a=p.parse_args()
    passed=fixtures()
    if a.fetch and not a.cache.exists():
        a.cache.write_text(json.dumps(fetch()))
    print(json.dumps(dict(json.loads(a.cache.read_text()),btc_fit=False,fixtures_passed=passed),
                     sort_keys=True, indent=2))
