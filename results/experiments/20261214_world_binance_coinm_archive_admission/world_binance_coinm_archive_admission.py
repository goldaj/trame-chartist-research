from urllib.request import urlopen,Request
from urllib.error import HTTPError,URLError
from urllib.parse import urlparse
from pathlib import Path
from datetime import datetime
import hashlib,io,zipfile,csv,time,re,json,sys
F='BTCUSD_PERP-aggTrades-2020-09-01.zip'
BASE='https://data.binance.vision/data/futures/cm/daily/aggTrades/BTCUSD_PERP/'
def get(s,limit):
    try:
        with urlopen(Request(BASE+s),timeout=10) as h:
            assert urlparse(h.geturl()).hostname=='data.binance.vision'
            return h.status,h.read(limit+1)
    except (HTTPError,URLError,TimeoutError) as e:
        return getattr(e,'code',0) or 0,b''
def run(out):
    start=time.monotonic()
    s,h=get(F+'.CHECKSUM',4096)
    d=dict(checksum_http=s)
    if s!=200 or len(h)>4096:return d
    fields=h.decode('ascii').split()
    if len(fields)!=2 or not re.fullmatch(r'[0-9a-f]{64}',fields[0]) or fields[1].lstrip('*')!=F:
        return d|dict(status='incorrect_checksum_manifest')
    time.sleep(max(0.,1.05-(time.monotonic()-start)))
    s,z=get(F,8_000_000);d.update(archive_http=s,expected_sha256=fields[0])
    if s!=200 or len(z)>8_000_000:return d|dict(capped=s==200)
    sha=hashlib.sha256(z).hexdigest();d.update(zip_bytes=len(z),sha256=sha)
    if sha!=fields[0]:return d|dict(status='mismatch')
    with zipfile.ZipFile(io.BytesIO(z)) as archive:
        L=archive.infolist()
        if len(L)!=1 or L[0].filename!=F.replace('.zip','.csv') or L[0].file_size>80_000_000:
            return d|dict(status='zip_not_admitted')
        with archive.open(L[0]) as R:b=R.read(80_000_001)
    if len(b)>80_000_000:return d|dict(status='raw_cap')
    t0=int(datetime.fromisoformat('2020-09-01T00:00:00+00:00').timestamp())*1000
    n=bad=side=back=ties=gaps=over=0;prev=None;mins=set();header=None
    for r in csv.reader(io.StringIO(b.decode('utf-8-sig'))):
        if not r[0].isdigit():
            assert n==0 and header is None
            header=r;continue
        assert len(r)==7
        a,f,l,t=map(int,(r[0],r[3],r[4],r[5]))
        n+=1
        if not t0<=t<t0+86400000:
            bad+=1;continue
        m=(t-t0)//60000;mins.add(m)
        side+=r[6].lower() in ('true','false')
        if prev is not None:
            b1,g1,h1=prev
            ties+=t==h1;back+=t<h1;gaps+=a!=b1+1 or f!=g1+1;over+=a<=b1 or f<=g1
        assert l>=f
        prev=(a,l,t)
    if n and not bad and n==side and not over and not back:out.write_bytes(z)
    return d|dict(n=n,invalid_utc_day=bad,with_side=side,adjacent_ties=ties,time_backwards=back,
                  breaks_between_id_ranges=gaps,overlaps=over,minutes_nonempty=len(mins),
                  first_minute=min(mins) if mins else None,last_minute=max(mins) if mins else None,header=header)
if __name__=='__main__':print(json.dumps(run(Path(sys.argv[1])),indent=2))
