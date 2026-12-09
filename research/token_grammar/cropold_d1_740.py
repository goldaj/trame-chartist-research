"""D1-740: verify four pre-2017 original USDA crop reports."""
import json,re,subprocess,sys
from datetime import date,datetime,time,timedelta
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
from research.token_grammar.cropclock_h1_824 import page,extract
DATE={522:"2013-09-12",523:"2013-11-08",557:"2016-09-12",558:"2016-10-12"}
SHA={522:"7339fd87a4fcfdad55b5abe0d37c61e782f8388e15e335c3d97d02db75672dd9",
     523:"438f294c5c04c01045d266e7b9b3c4920dbeee9f75dbe53650c25e9e22c875bc",
     557:"88b68cb4c02c7b8a4fed3e840e1860026ffe69288eb12f633a62e1a04bfa5bd6",
     558:"001b65b94103462f48a4c00ea912ed15be1ea00f602506f0ebcc1f0c9ad155e5"}
PROTOCOL="f6c32023a9cd9bc7833f68a634c532d789ca52d7"

def run(folder):
    out={}
    for i,day in DATE.items():
        pdf=folder/f"{i}.pdf"
        assert sha256(pdf.read_bytes()).hexdigest()==SHA[i]
        p12,p15=page(pdf,12),re.sub(r"(?m)^[ \t]+SOYBEANS", "SOYBEANS", page(pdf,15))
        assert f"WASDE - {i} - 12" in p12 and f"WASDE - {i} - 15" in p15
        d=date.fromisoformat(day); yr="2013/14" if i<550 else "2016/17"
        assert yr in p12 and yr in p15
        floor=datetime.combine(d+timedelta(days=1),time(),ZoneInfo("America/New_York")).astimezone(ZoneInfo("UTC"))
        out[i]={"date":day,"year":yr,"sha256":SHA[i],"conservative_floor":floor.isoformat(),
                "maize":extract(p12,"CORN"),"soybeans":extract(p15,"SOYBEANS")}
    pairs={}
    for a,b in [(522,523),(557,558)]:
        row=out[a];later=out[b]
        assert row["year"]==later["year"]
        delta={}
        for crop in ("maize","soybeans"):
            assert [row[crop]["stocks"],row[crop]["use"]]==later[crop]["prior_reprint"]
            delta[crop]=100*(later[crop]["ratio"]-row[crop]["ratio"])
        pairs[f"{a}-{b}"]={"days":(date.fromisoformat(later["date"])-date.fromisoformat(row["date"])).days,
                           "ratio_change_pp":delta}
    note=" ".join(page(folder/"523.pdf",1).lower().split())
    assert "not published in october 2013" in note
    return dict(protocol=PROTOCOL,editions=out,pairs=pairs,missing_official=["2013-10"],training=False)

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
