from urllib.request import build_opener, HTTPRedirectHandler
from urllib.parse import urlsplit
class Pin(HTTPRedirectHandler):
    def redirect_request(self,req,fp,code,msg,headers,newurl):
        u=urlsplit(newurl)
        expected=urlsplit(req.full_url).path.removeprefix("/v1/")
        assert u.scheme=="https" and u.hostname=="s3.us-east-1.wasabisys.com" and u.path.endswith("/"+expected), "unexpected redirect"
        return super().redirect_request(req,fp,code,msg,headers,newurl)
from datetime import datetime,timezone
import sys,gzip,csv,io,hashlib,json
from pathlib import Path
for d in (sys.argv[2:] or ('2020/03/01','2020/06/01','2020/09/01','2020/12/01')):
    url=f'https://datasets.tardis.dev/v1/bitmex/derivative_ticker/{d}/XBTUSD.csv.gz'
    t=int(datetime.fromisoformat(d.replace('/','-')).replace(tzinfo=timezone.utc).timestamp()*1e6)
    try:
        with build_opener(Pin()).open(url,timeout=8) as f:
            b=f.read(2000001)
        assert len(b)<=2000000, 'compressed size cap'
        with gzip.GzipFile(fileobj=io.BytesIO(b)) as g:
            plain=g.read(32000001)
        assert len(plain)<=32000000, 'expanded size cap'
        rows=list(csv.DictReader(io.StringIO(plain.decode())))
        assert all(t<=int(x['local_timestamp'])<t+86400*1000000 for x in rows), 'receipt window'
        assert all(x['symbol']=='XBTUSD' for x in rows), 'symbol mismatch'
        if len(sys.argv)>1:
            out=Path(sys.argv[1]);out.mkdir(exist_ok=True,parents=True);(out/(d.replace('/','-')+'.csv.gz')).write_bytes(b)
        fields=[k for k in rows[0] if 'funding' in k or k in ('open_interest','index_price','mark_price')]
        print(d,json.dumps(dict(total=len(rows),fields={k:sum(bool(x[k]) for x in rows) for k in fields},sha256=hashlib.sha256(b).hexdigest())))
    except Exception as e:
        print(d,json.dumps(dict(error=type(e).__name__,status=getattr(e,'code',None),reason=str(e) if isinstance(e,AssertionError) else None)))
