"""Verify archived EIA balance sheets by their published weeks and numeric identities."""
import csv,io,json,re
from datetime import datetime,timedelta
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from research.s3r_d1.eiaoilclock_d1_368 import BATCH,clean
PROTOCOL="89dd9bb9f1fafe140bc60b369292db2ba2b266ae"
INDEX="https://www.eia.gov/petroleum/supply/weekly/archive/2021/"
TARGETS=("Crude Oil","Commercial (Excluding SPR)","Strategic Petroleum Reserve (SPR)")

def digest(x):return sha256(x).hexdigest()

def parse(b,obs):
    try:text=b.decode("utf-8-sig")
    except UnicodeDecodeError:text=b.decode("cp1252")
    rows=list(csv.reader(io.StringIO(text)))
    assert len(rows[0])==8 and rows[0][0]=="STUB_1" and rows[0][3:5]==["Difference","Percent Change"]
    assert datetime.strptime(rows[0][1],"%m/%d/%y")==obs
    assert datetime.strptime(rows[0][2],"%m/%d/%y")==obs-timedelta(days=7)
    assert [r[0] for r in rows[1:4]]==list(TARGETS)
    assert all(len(r)==8 for r in rows[1:4])
    a,b,c=([Decimal(s.replace(",","")) for s in r[1:4]] for r in rows[1:4])
    residual=max(abs(a[i]-b[i]-c[i]) for i in range(2))
    delta=max(abs(x[0]-x[1]-x[2]) for x in (a,b,c))
    assert residual<=Decimal(".002") and delta<=Decimal(".002")
    return b, float(residual),float(delta)

def run(root):
    docs={};parts=[]
    for d,(_,_,dd) in BATCH.items():
        p=datetime.strptime(d,"%y%m%d");o=datetime.fromisoformat(dd)
        k=p.strftime("%Y_%m_%d");stem=INDEX+k+"/";page=stem+f"wpsr_{k}.php";csvurl=stem+"csv/table1.csv"
        h=(root/f"{k}.html").read_bytes()
        b=(root/f"{k}.csv").read_bytes()
        assert 0<max(len(h),len(b))<=524288
        status=(root/f"{k}.http").read_text().split();cs=(root/f"{k}.csv.http").read_text().split()
        assert status[0]==cs[0]=="200" and status[-1]==page and cs[-1]==csvurl
        text=clean(h.decode(errors="replace"))
        def fmt(d):return f"{d:%B} {d.day}, {d:%Y}"
        assert f"Data for week ending {fmt(o)}" in text and f"Release Date: {fmt(p)}" in text
        assert re.search(r'href=["\']csv/table1\.csv["\']',h.decode(errors="replace"),re.I)
        vals,warn,diff=parse(b,o);parts.append(vals)
        docs[k]=dict(publication=p.date().isoformat(),week_end=o.date().isoformat(),
           additional_days_from_wednesday=(p-o).days-5,page=page,table=csvurl,page_sha256=digest(h),
           table_sha256=digest(b),partition_error_max=warn,printed_difference_error_max=diff,
           stock_down=vals[2]<0,first_hour_verified=False)
    assert all(v[0]==w[1] for v,w in zip(parts,parts[1:]))
    return dict(cycle="D1-369",protocol=PROTOCOL,fit=False,editions=docs,prior_column_exact=True,
           window_relative_change=float(parts[-1][0]/parts[0][0]-1),
           implementation_sha256=digest(Path(__file__).read_bytes()))
if __name__=="__main__":
    print(json.dumps(run(Path("daily369/private")),indent=2,sort_keys=True))
