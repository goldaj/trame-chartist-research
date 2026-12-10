from urllib.request import urlopen,Request
from urllib.error import URLError
from html import unescape
import re,hashlib,json

def read(tag,shown):
    u="https://www.eia.gov/naturalgas/weekly/archivenew_ngwu/2018/"+tag+"/"
    try:
        with urlopen(Request(u,headers={"Accept":"text/html"}),timeout=7) as f:
            b=f.read(750001)
    except (URLError,TimeoutError) as e:
        return dict(path=tag,failed=type(e).__name__,http=getattr(e,"code",None))
    assert len(b)<=750000
    h=re.sub(r"<!--.*?-->"," ",b.decode("utf-8","replace"),flags=re.S)
    s=" ".join(unescape(re.sub(r"<[^>]+>"," ",h)).split())
    m=re.findall(r"Total (2,\d{3}) (2,\d{3})( R)? (-?\d+) (?:R=Revised )?Source: Form EIA-912",s)
    note=bool(re.search(r"September 10, 2018, at 3:00 p.m.",s))
    out=dict(sha256=hashlib.sha256(b).hexdigest(),shown=shown,date_verified="Release date: "+shown in s,note_15_ET=note,total_rows=m[:3])
    return out
if __name__=="__main__":
    print(json.dumps([read("09_06","September 6, 2018"),read("09_13","September 13, 2018")],indent=2))
