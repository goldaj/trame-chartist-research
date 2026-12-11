from datetime import datetime
from urllib.request import urlopen,Request
from urllib.parse import urljoin,urlsplit
from hashlib import sha256
from pathlib import Path
from html import unescape
import re,json,sys
url="https://www.kansascityfed.org/data-and-trends/lmci/lmci-archive/"
def audit(raw):
    s=raw.decode()
    dates={}
    pat=r'([A-Z][a-z]+ \d{1,2}, (?:201[4-9]|202[01]))\s*:\s*(.*?)\|\s*(.*?)</(?:p|li)>'
    for m in re.finditer(pat,s,flags=re.S):
        date=datetime.strptime(m[1],"%B %d, %Y").date()
        if date.strftime("%Y-%m-%d") in dates:raise ValueError("duplicate")
        refs=[re.search(r'href="([^"]+)"',g) for g in (m[2],m[3])]
        if any(x is None for x in refs):continue
        rel,data=[urljoin(url,unescape(x[1])) for x in refs]
        assert urlsplit(rel).hostname==urlsplit(data).hostname=="www.kansascityfed.org"
        dates[date.isoformat()]={"release":urlsplit(rel).path,"data":urlsplit(data).path}
    assert "2016-12-08" in dates and "2020-11-12" in dates and len(dates)>70
    return dict(sha256=sha256(raw).hexdigest(),counts_by_year={str(y):sum(k.startswith(str(y)) for k in dates) for y in range(2014,2022)},dates=dict(sorted(dates.items())))
if __name__=="__main__":
    path=Path(sys.argv[1])
    if not path.exists():
        with urlopen(Request(url,headers={"Accept":"text/html"}),timeout=10) as f:
            b=f.read(4_000_001)
        assert len(b)<=4_000_000
        path.write_bytes(b)
    print(json.dumps(audit(path.read_bytes()),sort_keys=True,indent=2))
