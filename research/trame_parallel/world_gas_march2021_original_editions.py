from urllib.request import urlopen,Request
from html import unescape
import re,hashlib,json

def read(tag,shown):
    u="https://www.eia.gov/naturalgas/weekly/archivenew_ngwu/2021/"+tag+"/"
    with urlopen(Request(u,headers={"Accept":"text/html"}),timeout=7) as f:
        b=f.read(750001)
    assert len(b)<=750000
    h=re.sub(r"<!--.*?-->"," ",b.decode("utf-8","replace"),flags=re.S)
    s=" ".join(unescape(re.sub(r"<[^>]+>"," ",h)).split())
    assert "Release date: "+shown in s
    m=re.findall(r"Total (1,\d{3}) (1,\d{3})( R)? (-?\d+) (?:R=Revised )?Source: Form EIA-912",s)
    assert len(m)==1,m
    y,x,rev,n=m[0]
    return dict(sha256=hashlib.sha256(b).hexdigest(),release_day=shown,current=int(y.replace(",","")),previous=int(x.replace(",","")),net=int(n),previous_is_marked_revised=bool(rev))
if __name__=="__main__":
    print(json.dumps([read("03_25","March 25, 2021"),read("04_01","April 1, 2021")],indent=2))
