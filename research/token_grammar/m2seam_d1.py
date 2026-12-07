"""Audit the historical weekly/monthly H.6 seam."""
import argparse, json, re
from hashlib import sha256
from pathlib import Path
from urllib.request import build_opener, Request
from research.token_grammar.refugeopen_h1 import NoRedirect
from urllib.error import HTTPError, URLError
from lxml import html

RELEASES={"20210211":"February 11, 2021","20210223":"February 23, 2021"}
MONTHS=("Nov. 2020","Dec. 2020","Jan. 2021")
CAP=512*1024
PROTOCOL="ff816f6abfb1f625fa6e3ca2ff0dff5fb618010e"

def parse(body,name):
    tree=html.fromstring(body)
    def clean(s): return " ".join(s.split())
    visible=clean(" ".join(tree.xpath("//text()")))
    assert any(clean(x)=="Release Date: "+RELEASES[name] for x in tree.xpath("//text()"))
    assert "Money Stock Measures" in visible and "Billions of dollars" in visible
    for table in tree.xpath("//table[@id='t1tg1']"):
        desc=clean(table.text_content())
        if not ("Seasonally adjusted" in desc and "M2" in desc):
            continue
        out={}
        for row in table.xpath(".//tr"):
            cells=[clean(c.text_content()) for c in row.xpath("./th|./td")]
            if len(cells)>=3 and cells[0] in MONTHS:
                assert cells[0] not in out
                out[cells[0]]=[float(c.replace(",","")) for c in cells[1:3]]
        assert set(MONTHS[:2])<=out.keys() and all(1000<m1<=m2<100000 for m1,m2 in out.values())
        return out
    raise AssertionError("M2 table 1 not found")

def run(root,out,replay):
    root.mkdir(exist_ok=True,parents=True)
    records={}
    for name in RELEASES:
        bp=root/(name+".html")
        mp=root/(name+".status")
        if not replay and not mp.exists():
            url="https://www.federalreserve.gov/releases/h6/"+name+"/"
            try:
                try:
                    r=build_opener(NoRedirect()).open(Request(url,headers={"User-Agent":"TRAME-historical-research/1.0"}),timeout=12)
                except HTTPError as error:
                    r=error
                with r:
                    body=r.read(CAP+1)
                    meta={"status":r.code,"same_url":r.geturl()==url}
                if len(body)<=CAP: bp.write_bytes(body)
                else: meta["over_cap"]=True
            except (TimeoutError,URLError,OSError) as exc:
                meta={"error":type(exc).__name__}
            mp.write_text(json.dumps(meta))
        meta=json.loads(mp.read_text())
        records[name]=meta
        if bp.exists():
            body=bp.read_bytes()
            meta.update(bytes=len(body),response_sha256=sha256(body).hexdigest())
        if meta.get("status")!=200 or not meta.get("same_url") or not bp.exists(): break
        try:
            meta["money_sa_billions"]=parse(body,name)
        except (ValueError,AssertionError) as exc:
            meta["parse_error"]=str(exc) or type(exc).__name__
            break
    comp={}
    if all("money_sa_billions" in records.get(k,{}) for k in RELEASES):
        a,b=[records[k]["money_sa_billions"] for k in RELEASES]
        shared=[k for k in MONTHS if k in a and k in b]
        comp={"relative_revision_pct":{k:[100*(vv/uu-1) for uu,vv in zip(a[k],b[k])] for k in shared},
              "new_months":sorted(b.keys()-a.keys()),
              "growth_dec_within_release_pct": {day:100*(r["money_sa_billions"]["Dec. 2020"][1]/
                  r["money_sa_billions"]["Nov. 2020"][1]-1) for day,r in records.items()}}
    results=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),releases=records,comparison=comp,trained=False)
    out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(results,sort_keys=True,indent=2)+"\n")
    print(out.read_text())

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    x=p.parse_args()
    run(x.private,x.out,x.replay)
