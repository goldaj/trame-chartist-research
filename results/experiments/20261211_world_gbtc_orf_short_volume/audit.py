from urllib.request import urlopen
from concurrent.futures import ThreadPoolExecutor
import csv,io,json,hashlib,sys
from pathlib import Path
DATES=('20190329','20200331','20201231','20210331','20210630','20210930','20211231')
def q(d):
    assert d<'20220101'
    u=f'https://cdn.finra.org/equity/regsho/daily/FORFshvol{d}.txt'
    try:
        with urlopen(u,timeout=6) as f:
            assert f.geturl()==u
            b=f.read(200001); mod=f.headers.get('Last-Modified')
        assert len(b)<=200000
        r=[x for x in csv.DictReader(io.StringIO(b.decode("utf-8-sig")),delimiter='|') if x.get("Symbol")=="GBTC"]
        assert all(x['Date']==d and x['Market']=='O' for x in r) and len(r)<=1
        if not r:return d,dict(rows=0,sha=hashlib.sha256(b).hexdigest())
        x=r[0];s,e,t=map(lambda k:int(x[k]),("ShortVolume","ShortExemptVolume","TotalVolume"))
        assert 0<=e<=s<=t and t>0
        if len(sys.argv)>1:
            dst=Path(sys.argv[1]);dst.mkdir(exist_ok=True,parents=True);(dst/f"{d}.json").write_text(json.dumps(x))
        return d,dict(rows=len(r),short_volume_pct=100*s/t,last_modified=mod,sha=hashlib.sha256(b).hexdigest())
    except Exception as e:
        return d,dict(error=type(e).__name__,status=getattr(e,'code',None))
with ThreadPoolExecutor(max_workers=2) as p:
    rows=list(p.map(q,DATES))
ok=[x for d,x in rows if x.get('rows')==1]
print(json.dumps(dict(files=[(d,{k:v for k,v in x.items() if k!='short_volume_pct'}) for d,x in rows],p_min=min([r['short_volume_pct'] for r in ok],default=None),p_max=max([r['short_volume_pct'] for r in ok],default=None))))
