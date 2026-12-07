"""Follow an M2 monthly row through two weekly releases."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
from lxml import html
from research.token_grammar.m2firstlot_d1 import parse,check,clean,acquire,CAP

PROTOCOL="90ed0a09fc12fce42e8189fe0b996fbc36a3d18c"
DAYS=("2017-02-09","2017-02-16","2017-02-23")
OLD="4f40dc41d4bded1b6b4bdaffdedcfa54728a15f0a3b50d150e902874e9318346"

def note(body):
    tree=html.fromstring(body)
    t=tree.xpath("//table[@id='t1tg1']")
    rows=[row for table in t for row in table.xpath(".//tr")
          if any(re.match(r"^Jan\. 2017\b",clean(c.text_content())) for c in row.xpath("./th"))]
    assert len(rows)<=1
    if not rows:return None
    h=clean(rows[0].xpath("./th")[0].text_content())
    return dict(exact_label=h=="Jan. 2017",
                any_link=bool(rows[0].xpath(".//sup|.//a")),
                preliminary_word=bool(re.search(r"preliminary|provisional|estimated",
                                                rows[0].text_content(),re.I)))

def run(root,old,replay):
    check()
    assert note(b"<table id='t1tg1'><tr><th>Jan. 2017 <sup>p</sup></th><td>12</td></tr></table>")["any_link"]
    prev=old.read_bytes();assert sha256(prev).hexdigest()==OLD
    root.mkdir(exist_ok=True,parents=True)
    rep={DAYS[0]:dict(source_sha256=OLD,reused=True)}
    obs={}
    for day in DAYS:
        if day==DAYS[0]: b=prev
        else:
            bp=root/(day+".body");mp=root/(day+".meta")
            if not replay and not mp.exists():
                u="https://www.federalreserve.gov/releases/h6/"+day.replace("-","")+"/"
                mp.write_text(json.dumps(acquire(u,bp,CAP)))
            z=rep[day]=json.loads(mp.read_text())
            if z.get("status")!=200 or not bp.exists():continue
            b=bp.read_bytes();z.update(bytes=len(b),source_sha256=sha256(b).hexdigest())
        try:
            a,h=parse(b,day)
            markers=note(b)
            rep[day].update(months=sorted(a),explicit_time=h,january_row_markers=markers)
            if markers is not None and not markers["exact_label"]:
                rep[day]["parse_warning"]="January label annotated: not usable as exact"
            obs[day]=a
        except (ValueError,AssertionError) as e:
            rep[day].update(parse_error=type(e).__name__)
    changes={}
    for d,e in zip(DAYS,DAYS[1:]):
        if d not in obs or e not in obs:continue
        a,b=obs[d],obs[e]
        changes[e]=dict(newly_visible=sorted(b.keys()-a.keys()),
                        same_month_revision_pct={k:round(100*(b[k]/a[k]-1),7)
                                                 for k in sorted(a.keys()&b.keys())})
    return dict(protocol=PROTOCOL,btc_fit=False,fixture_assertions=3,days=rep,adjacent_comparisons=changes)

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--private",type=Path,required=True)
    p.add_argument("--previous",type=Path,required=True)
    p.add_argument("--replay",action="store_true")
    a=p.parse_args()
    print(json.dumps(run(a.private,a.previous,a.replay),sort_keys=True,indent=2))
