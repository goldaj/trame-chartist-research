"""Reconcile 2020 ECB decision editions and exceptional PEPP increments."""
from datetime import date,timedelta
from hashlib import sha256
import json
from pathlib import Path
import re
import sys
from research.token_grammar.ecbfork_d1 import body,validated
from research.token_grammar.ecbclock_h1 import Metadata
from research.token_grammar.ecbreconcile_d1 import rates,qualified

PROTOCOL="f59568f504fe6a81fff6e7f478d1f590cd56d8d2"
BASE="https://www.ecb.europa.eu/press/pr/date/2020/html/"
ENTRIES=[
    ("ecb.mp200123~ae33d37f6e.en.html",None),
    ("ecb.mp200312~8d3aec3ff2.en.html",None),
    ("ecb.mp200430~1eaa128265.en.html",None),
    ("ecb.mp200604~a307d3429c.en.html","extension"),
    ("ecb.mp200716~fc5fbe06d9.en.html",None),
    ("ecb.mp200910~f4a8da495e.en.html",None),
    ("ecb.mp201029~4392a355f4.en.html",None),
    ("ecb.mp201210~8c2778b843.en.html",None),
]
EMERGENCY="ecb.pr200318_1~3949d6f266.en.html"

def pepp(s):
    m=re.search(r"envelope for the pandemic emergency purchase programme \(PEPP\) will be increased by €([0-9,]+) billion to a total of €([0-9,]+) billion",s,re.I)
    if not m:
        m=re.search(r"increase the envelope of the pandemic emergency purchase programme \(PEPP\) by €([0-9,]+) billion to a total of €([0-9,]+) billion",s,re.I)
    if m: return tuple(int(k.replace(",","")) for k in m.groups())
    return None

def check():
    assert pepp("the envelope for the pandemic emergency purchase programme (PEPP) will be increased by €600 billion to a total of €1,350 billion")==(600,1350)
    assert pepp("the envelope for the pandemic emergency purchase programme (PEPP) will be increased by €600 million to a total of €1,350 billion") is None
    try: qualified(b"4 June 2020 Monetary policy decisions PRESS RELEASE",date(2020,6,14))
    except ValueError: pass
    else: raise AssertionError("incorrectly valid")

def run(out):
    check()
    pin=Path("daily326/metrics.json")
    cal=json.loads(pin.read_text())["editions"]["20_rev"]["2020"]
    rows={}; changes={}
    for i,(slug,cached) in enumerate(ENTRIES,1):
        d=date.fromisoformat(cal[str(i)][0])
        assert d.strftime("%y%m%d") in slug
        source=Path("daily325/private")/(cached+".html") if cached else out.parent/"private"/f"{i}.html"
        raw=source.read_bytes()
        s=qualified(raw,d)
        try: q=rates(s)
        except ValueError: q=None
        change=pepp(s)
        if change: changes[str(d)]=change
        rows[str(d)]=dict(source=BASE+slug,sha256=sha256(raw).hexdigest(),
                     rate_triplet_mro_mlf_deposit_bp=q,pepp_extension_and_total_eur_bn=change,
                     first_simulated_origin=(d+timedelta(days=2)).isoformat()+"T00:00Z")
    raw=Path("daily325/private/pepp.html").read_bytes()
    s=body(raw)
    validated(s,"18 March 2020",["€750 billion","overall envelope","Pandemic Emergency Purchase Programme"])
    m=Metadata();m.feed(raw.decode("utf-8"))
    assert ("article:published_time","2020-03-18") in m.fields and "2020-03-18" not in rows
    emergency=dict(source=BASE+EMERGENCY,sha256=sha256(raw).hexdigest(),formal_date="2020-03-18",
                   first_simulated_origin="2020-03-20T00:00Z",envelope_eur_bn=750)
    assert set(changes)=={"2020-06-04","2020-12-10"}
    last=750
    for inc,total in changes.values():
        assert last+inc==total
        last=total
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
                calendar_sha256=sha256(pin.read_bytes()).hexdigest(),regular=rows,emergency=emergency,
                verified_regular_triplets=sum(v["rate_triplet_mro_mlf_deposit_bp"] is not None for v in rows.values()),
                final_pepp_envelope_eur_bn=last,fit=False)
if __name__=="__main__":
    if sys.argv[1]=="urls":
        for i,(slug,cached) in enumerate(ENTRIES,1):
            if not cached: print(i,BASE+slug)
    else:
        o=Path(sys.argv[1]);o.write_text(json.dumps(run(o),sort_keys=True,indent=2)+"\n")
