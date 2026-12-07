"""Two-vintage Fed H.6 qualification without market data."""
import argparse, json, re
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen, Request
from urllib.error import HTTPError, URLError
from lxml import html

RELEASES={"20211123":"November 23, 2021","20211228":"December 28, 2021"}
MONTHS=("Sept. 2021","Oct. 2021","Nov. 2021")
CAP=512*1024
PROTOCOL="d45b35f286200338dc61370565e90580d3c22e3e"

def parse(body,name):
    tree=html.fromstring(body)
    def clean(s): return " ".join(s.split())
    visible=clean(tree.text_content())
    assert re.search(r"Release Date:\s*"+re.escape(RELEASES[name]),visible)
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
                out[cells[0]]=float(cells[2].replace(",",""))
        assert set(MONTHS[:2])<=out.keys() and all(1000<v<100000 for v in out.values())
        return out
    raise AssertionError("M2 table 1 not found")

def run(root,out,replay):
    root.mkdir(exist_ok=True,parents=True)
    records={}
    for name in RELEASES:
        bp=root/(name+".html")
        mp=root/(name+".status")
        if not replay and not mp.exists():
            url="https://www.federalreserve.gov/releases/H6/"+name+"/"
            try:
                try:
                    r=urlopen(Request(url,headers={"User-Agent":"TRAME-historical-research/1.0"}),timeout=12)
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
            meta["m2_sa_billions"]=parse(body,name)
        except (ValueError,AssertionError) as exc:
            meta["parse_error"]=str(exc) or type(exc).__name__
            break
    comp={}
    if all("m2_sa_billions" in records.get(k,{}) for k in RELEASES):
        a,b=[records[k]["m2_sa_billions"] for k in RELEASES]
        comp={"october_mom_pct_nov_release":100*(a[MONTHS[1]]/a[MONTHS[0]]-1),
              "october_mom_pct_dec_release":100*(b[MONTHS[1]]/b[MONTHS[0]]-1),
              "shared_month_revision_billions":{k:round(b[k]-a[k],3) for k in MONTHS[:2]},
              "november_present_only_in_later_release":MONTHS[2] not in a and MONTHS[2] in b}
        if MONTHS[2] in b: comp["november_mom_pct_dec_release"]=100*(b[MONTHS[2]]/b[MONTHS[1]]-1)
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
