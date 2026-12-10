from urllib.request import urlopen,Request
from urllib.error import URLError
from html import unescape
import re,hashlib,json

def read(tag,shown):
    u="https://www.eia.gov/naturalgas/weekly/archivenew_ngwu/2017/"+tag+"/"
    try:
        with urlopen(Request(u,headers={"Accept":"text/html"}),timeout=7) as f:
            b=f.read(750001)
    except (URLError,TimeoutError) as e:
        return dict(path=tag,failed=type(e).__name__,http=getattr(e,"code",None))
    assert len(b)<=750000
    h=re.sub(r"<!--.*?-->"," ",b.decode("utf-8","replace"),flags=re.S)
    s=" ".join(unescape(re.sub(r"<[^>]+>"," ",h)).split())
    m=re.findall(r"Total (3,\d{3}) (3,\d{3})( R)? (-?\d+) (?:R=Revised )?Source: U.S. Energy Information Administration",s)
    note=bool(re.search(r"revis.{0,70}(?:August 4|August 10|June 30)",s))
    out=dict(sha256=hashlib.sha256(b).hexdigest(),shown=shown,date_verified="Release date: "+shown in s,revision_note_text_pattern=note,total_rows=m[:3], lead=re.findall(r"total (3,\\d{3}) Bcf",s,re.I)[:1])
    return out
if __name__=="__main__":
    print(json.dumps([read("08_03","August 3, 2017"),read("08_10","August 10, 2017")],indent=2))
