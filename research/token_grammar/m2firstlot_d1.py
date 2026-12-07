"""Small bounded Fed H.6 contemporaneous archive check."""
import argparse
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path
import re
from lxml import html
from research.token_grammar.dealerstamp_d1 import acquire
from research.token_grammar.m2manifest_d1 import calendar

PROTOCOL="5d0345924f7bb8a2883799bbbc3832b22727d624"
DAYS=("2017-01-26","2017-02-02","2017-02-09")
MONTHS=("Nov. 2016","Dec. 2016","Jan. 2017")
CAP=512*1024

def clean(s):
    return " ".join(s.split())

def parse(data,day):
    h=html.fromstring(data)
    exp=datetime.fromisoformat(day).strftime("%B %d, %Y").replace(" 0"," ")
    snippets=[clean(s) for s in h.xpath("//text()")]
    txt=" ".join(snippets)
    assert ("Release Date: "+exp in snippets or "Release Date: "+exp.replace(" "," 0",1) in snippets)
    assert "Money Stock Measures" in txt and "Billions of dollars" in txt
    out={}
    for t in h.xpath("//table[@id='t1tg1']"):
        desc=clean(t.text_content())
        assert "Seasonally adjusted" in desc and "M2" in desc
        for row in t.xpath(".//tr"):
            cell=[clean(c.text_content()) for c in row.xpath("./th|./td")]
            if len(cell)>=3 and cell[0] in MONTHS:
                assert cell[0] not in out
                a,b=(float(c.replace(",","")) for c in cell[1:3])
                assert 1000<a<=b<100000
                out[cell[0]]=b
    assert set(MONTHS[:2])<=out.keys()
    stamp=re.search(r"(?:[Ff]or release at|[Rr]elease time:)\s*(\d{1,2}:\d{2}\s*(?:[ap]\.m\.|[AP]M))",txt)
    return out,stamp[1] if stamp else None

def check():
    x=b"""<html><title>Money Stock Measures</title><p>Release Date: January 26, 2017</p>
    <p>Billions of dollars</p><table id='t1tg1'><caption>Seasonally adjusted M2</caption>
    <tr><th>Nov. 2016</th><td>3000</td><td>12000</td></tr>
    <tr><th>Dec. 2016</th><td>3001</td><td>12001</td></tr></table></html>"""
    vals,h=parse(x,DAYS[0]); assert len(vals)==2 and h is None
    try: parse(x,DAYS[1])
    except AssertionError: pass
    else: raise AssertionError("incorrect release date accepted")

def run(root,manifest,replay):
    check()
    assert set(DAYS)<=set(calendar(manifest.read_bytes())["archive_date_links"])
    report={}; vals={}
    root.mkdir(exist_ok=True,parents=True)
    for day in DAYS:
        bp=root/(day+".body"); mp=root/(day+".meta")
        if not replay and not mp.exists():
            u="https://www.federalreserve.gov/releases/h6/"+day.replace("-","")+"/"
            mp.write_text(json.dumps(acquire(u,bp,CAP)))
        z=report[day]=json.loads(mp.read_text())
        if z.get("status")!=200 or not bp.exists(): continue
        b=bp.read_bytes(); z.update(source_sha256=sha256(b).hexdigest(),bytes=len(b))
        try:
            obs,h=parse(b,day)
            z.update(months=sorted(obs),explicit_time=h)
            vals[day]=obs
        except (ValueError,AssertionError) as e:
            z.update(parse_error=type(e).__name__)
    changes={}
    for d,e in zip(DAYS,DAYS[1:]):
        if d not in vals or e not in vals: continue
        a,b=vals[d],vals[e]
        changes[e]=dict(newly_visible=sorted(b.keys()-a.keys()),
                        same_month_revision_pct={k:round(100*(b[k]/a[k]-1),7)
                                                 for k in sorted(a.keys()&b.keys())})
    return dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=2,days=report,adjacent_comparisons=changes)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--manifest",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.manifest,a.replay),sort_keys=True,indent=2))
