"""Reconcile five editions of the ECB reserve-maintenance announcement calendar."""
from datetime import datetime, date, timedelta
from hashlib import sha256
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import sys
from research.token_grammar.ecbfork_d1 import body, validated

PROTOCOL="8a7d646bd92b00fc73a57efb2b10353fc0fe4d7d"
BASE="https://www.ecb.europa.eu/press/pr/date/"
ED={
    "1718":("2016/html/pr160914.en.html","14 September 2016",(2017,2018)),
    "19":("2018/html/ecb.pr180711.en.html","11 July 2018",(2019,)),
    "20_orig":("2019/html/ecb.pr190809~2d8ae717fa.en.html","9 August 2019",(2020,)),
    "20_rev":("2020/html/ecb.pr200610_2~a7e09a3fbe.en.html","10 June 2020",(2020,)),
    "21":("2020/html/ecb.pr200610_1~caa2fc0a02.en.html","10 June 2020",(2021,)),
}

def clean(s): return " ".join(s.split())

def day(s):
    if not re.fullmatch(r"[0-9]{1,2} [A-Za-z]+ [0-9]{4}",s):
        raise ValueError(s)
    return datetime.strptime(s,"%d %B %Y").date()

class Rows(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.rows=[]
        self.row=None
        self.cell=None
    def handle_starttag(self,tag,attrs):
        if tag=="tr": self.row=[]
        if tag in ("td","th") and self.row is not None: self.cell=[]
    def handle_endtag(self,tag):
        if tag in ("td","th") and self.cell is not None:
            self.row.append(clean(" ".join(self.cell)))
            self.cell=None
        if tag=="tr" and self.row is not None:
            self.rows.append(self.row); self.row=None
    def handle_data(self,data):
        if self.cell is not None: self.cell.append(data)

def parse(raw,years):
    all_rows=Rows(); all_rows.feed(raw.decode("utf-8"))
    by={y:{} for y in years}
    for r in all_rows.rows:
        if len(r)<4 or not r[0].isdigit(): continue
        if r[3].endswith("*"):
            if not (years==(2021,) and r[0]=="8"): raise ValueError(f"unrecognized footnote {r}")
            r=r.copy(); r[3]=r[3][:-1].strip()
        try: d,e,f=map(day,r[1:4])
        except ValueError: continue
        if d.year not in by: continue
        idx=int(r[0])
        if not (1<=idx<=8 and d<e<=f and idx not in by[d.year]): raise ValueError(r)
        by[d.year][idx]=[d,e,f]
    for year,rows in by.items():
        if sorted(rows)!=list(range(1,9)): raise ValueError(f"{year} count {len(rows)}")
        for i in range(1,8):
            if not rows[i][0]<rows[i+1][0] or rows[i][2]+timedelta(days=1)!=rows[i+1][1]:
                raise ValueError(f"chronology {year} {i}")
    return by

def diff(a,b):
    return {i:[j for j in range(3) if a[i][j]!=b[i][j]] for i in a if a[i]!=b[i]}

def check():
    x=["23 January 2020","29 January 2020","17 March 2020"]
    d=list(map(day,x)); e=d.copy(); e[2]+=timedelta(days=1)
    assert diff({1:d},{1:e})=={1:[2]}
    try: parse(b"<tr><td>1</td><td>23 January 2020</td><td>29 January 2020</td><td>17 March 2020</td></tr>",(2021,))
    except ValueError: pass
    else: raise AssertionError("calendar without true matching dates")

def main(out):
    check()
    loaded={}; pin={}
    for name,(path,ann,years) in ED.items():
        raw=(out.parent/"private"/(name+".html")).read_bytes()
        validated(body(raw),ann,["reserve maintenance period"])
        d=day(ann)
        loaded[name]=parse(raw,years)
        if name=="20_rev":
            validated(body(raw),"10 June 2020",["from 2 February 2021 to 26 January 2021"])
        if name=="21":
            validated(body(raw),"10 June 2020",["8 February 2022*", "Dates changed", "24 Sept 2021"])
        pin[name]=dict(url=BASE+path,sha256=sha256(raw).hexdigest(),bytes=len(raw),
                       announced=d.isoformat(),edition_date_plus_guard_not_for_amended_fields=(d+timedelta(days=2)).isoformat()+"T00:00Z")
    original,amended=loaded["20_orig"][2020],loaded["20_rev"][2020]
    changes=diff(original,amended)
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
        sources=pin,regular_scheduled_total=40,current_table_diff_2020=changes,
        narrative_2020_row8=dict(old_end="2021-02-02",new_end="2021-01-26",amendment_public_date="2020-06-10",
        baseline_page_now_matches_revision=original[8][2]==amended[8][2]),
        meeting_changes_2020=[i for i,j in changes.items() if 0 in j],
        editions={key:{y:{i:[d.isoformat() for d in row] for i,row in ed.items()} for y,ed in block.items()} for key,block in loaded.items()},
        calendar_2021_row8_footnote=dict(field="end_of_maintenance",amendment_public_date="2021-09-24",first_origin_simulated="2021-09-26T00:00Z",original_end_unknown=True),model_fit=False)
if __name__=="__main__":
    if sys.argv[1]=="urls":
        for key,(url,_,_) in ED.items(): print(key,BASE+url)
    else:
        o=Path(sys.argv[1]); o.write_text(json.dumps(main(o),sort_keys=True,indent=2)+"\n")
