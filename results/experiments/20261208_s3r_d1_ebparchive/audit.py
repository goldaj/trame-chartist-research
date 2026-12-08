"""EBP archival-vintage check; prints only structure, hashes and counts."""
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import csv,re
from urllib.request import urlopen
BASE="https://www.federalreserve.gov/econresdata/notes/feds-notes/2016/files/ebp_csv.csv"
STAMPS=("20180722115827","20200516050750")
MISSING=("OCT2017","NOV2017","DEC2017","JAN2018","FEB2018","MAR2018")
def get(t):
    url="https://web.archive.org/web/"+t+"id_/"+BASE
    with urlopen(url,timeout=15) as r:
        assert r.status==200 and r.geturl()==url
        b=r.read(1000000)
    rows=csv.DictReader(b.decode("utf-8-sig").splitlines())
    assert rows.fieldnames==["date","gz_spread","ebp","est_prob"]
    d={x["date"]:x["ebp"] for x in rows if re.fullmatch(r"[A-Z]{3}\d{4}",x.get("date",""))}
    return sha256(b).hexdigest(),d
if __name__=="__main__":
    with ThreadPoolExecutor(max_workers=2) as pool:a,b=pool.map(get,STAMPS)
    for t,(h,d) in zip(STAMPS,(a,b)):
        print(t,h,len(d),next(reversed(d)),sum(bool(d.get(x,"").strip()) for x in MISSING))
    s=set(a[1])&set(b[1])
    print("common, revised printed cell",len(s),sum(a[1][x]!=b[1][x] for x in s))
