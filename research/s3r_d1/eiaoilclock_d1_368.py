"""Audit dated EIA archive pages without reading live data feeds."""
from hashlib import sha256
from pathlib import Path
from datetime import datetime,timedelta
from html import unescape
import argparse,json,re
PROTOCOL="3ae44d53dc363d1711757034257eb6d9ef5393b5"
INDEX="https://www.eia.gov/petroleum/weekly/includes/archive.php"
ROOT="https://www.eia.gov/petroleum/weekly/archive/2021/"
BATCH={"210901":("1","8/27","2021-08-27"),"210909":("9","3","2021-09-03"),"210915":("15","10","2021-09-10")}

def clean(s):return " ".join(unescape(re.sub(r"<[^>]*>"," ",s)).split())
def sha(b):return sha256(b).hexdigest()

def observation_row(idx,k,rels,obs):
    spans=[s for s in re.findall(r"<tr\b[^>]*>(.*?)</tr>",idx,re.S|re.I) if f"/2021/{k}/includes/analysis_print.php" in s]
    if len(spans)!=1:raise ValueError("archive row not unique")
    cols=[clean(s) for s in re.findall(r"<td\b[^>]*>(.*?)</td>",spans[0],re.S|re.I)]
    if not len(cols)==3 or cols[:2]!=[rels,obs]:raise ValueError("archive dates differ")
    return cols[2]

def run(folder):
    idx=(folder/"archive.html").read_bytes()
    assert len(idx)<=524288
    i=idx.decode("utf-8",errors="replace")
    docs={}
    for k,(rr,oo,dd) in BATCH.items():
        pub=datetime.strptime(k,"%y%m%d").date()
        obs=datetime.fromisoformat(dd).date()
        title=observation_row(i,k,rr,oo)
        b=(folder/f"{k}.html").read_bytes()
        assert 0<len(b)<=524288
        s=clean(b.decode(errors="replace"))
        format_date=f"{pub:%B} {pub.day}, {pub:%Y}"
        assert f"Release Date: {format_date}" in s
        assert obs.weekday()==4 and 0<(pub-obs).days<9
        late=(pub-(obs+timedelta(days=5))).days
        national=bool(re.search(r"(?:U\.S\.|national) (?:commercial )?crude oil (?:stocks|inventories)\s*\(?(?:excluding (?:the )?Strategic Petroleum Reserve|excluding SPR)",s,re.I))
        region=bool(re.search(r"crude oil inventories in the Gulf Coast\s*\(PADD 3\)",s,re.I))
        propane=bool(re.search(r"U\.S\. propane/propylene stocks",s,re.I))
        steer=bool(re.search(r"Short-Term Energy Outlook.+(?:revised|forecast)",s,re.I))
        w=bool(re.search(r'href=["\']/petroleum/supply/weekly/?["\']',b.decode(errors="replace"),re.I))
        docs[k]=dict(source=ROOT+k+"/includes/analysis_print.php",sha256=sha(b),bytes=len(b),
          archive_title=title,observed_week_end=dd,printed_release_date=pub.isoformat(),vs_wednesday_days=late,
          explicit_national_excluding_spr=national,explicit_regional_gulf_padd3=region,
          explicit_propane_propylene=propane,steo_and_forecast_descriptors=steer,
          wpsr_generic_link=w,first_release_time_verified=False)
    return dict(cycle="D1-368",fit=False,protocol=PROTOCOL,implementation_sha256=sha(Path(__file__).read_bytes()),
       archive_index=dict(source=INDEX,sha256=sha(idx),bytes=len(idx)),editions=docs)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("folder",type=Path)
    print(json.dumps(run(p.parse_args().folder),indent=2,sort_keys=True))
