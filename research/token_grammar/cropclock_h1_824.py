"""H1-824: bounded extraction of four original USDA crop reports."""
import json,re,subprocess,sys
from datetime import date,datetime,time,timedelta
from hashlib import sha256
from pathlib import Path
from zoneinfo import ZoneInfo
DATE={584:"2018-12-11",585:"2019-02-08",616:"2021-09-10",617:"2021-10-12"}
SHA={584:"9742e770c1bb1beec45894dc5bec06a79aa156a3050970c6c8fefa9aeb7e0315",
     585:"ac793c2d7c5e72a53ced7880ca07a5b410d2c1963e3b61d010d545adfd58610c",
     616:"db6e1ad8434487346556ff8024ce27df7d73efd8e7d1dca8ce4da0357a3def3b",
     617:"5f376935ef4da08ffb5d033bd549d9581b5f4624ebe44102d2a8bc43f7baf2d5"}
PROTOCOL="99d2a62f5ccb99a7ecab654c5c2481c7dfdadd77"


def page(pdf,n):
    return subprocess.check_output(["pdftotext","-layout","-f",str(n),"-l",str(n),str(pdf),"-"],
                                   text=True)


def extract(text,subhead):
    data=text.split("\n"+subhead,1)[1]
    nums=lambda key:[int(x.replace(",","")) for x in re.search(r"(?im)^\s*"+key+r"\s+([0-9, \t]+)$",data)[1].split()]
    u=nums(r"Use, Total");s=nums("Ending Stocks")
    assert len(u)==len(s)==4 and u[-1]>0 and s[-1]>0
    return {"use":u[-1],"stocks":s[-1],"prior_reprint":[s[-2],u[-2]],"ratio":s[-1]/u[-1]}


def run(folder):
    out={}
    for i,day in DATE.items():
        pdf=folder/f"{i}.pdf"
        assert sha256(pdf.read_bytes()).hexdigest()==SHA[i]
        p12,p15=page(pdf,12),page(pdf,15)
        assert f"WASDE - {i} - 12" in p12 and f"WASDE - {i} - 15" in p15
        d=date.fromisoformat(day); yr="2018/19" if i<600 else "2021/22"
        assert yr in p12 and yr in p15
        floor=datetime.combine(d+timedelta(days=1),time(),ZoneInfo("America/New_York")).astimezone(ZoneInfo("UTC"))
        out[i]={"date":day,"year":yr,"sha256":SHA[i],"conservative_floor":floor.isoformat(),
                "maize":extract(p12,"CORN"),"soybeans":extract(p15,"SOYBEANS")}
    pairs={}
    for a,b in [(584,585),(616,617)]:
        row=out[a];later=out[b]
        assert row["year"]==later["year"]
        delta={}
        for crop in ("maize","soybeans"):
            assert [row[crop]["stocks"],row[crop]["use"]]==later[crop]["prior_reprint"]
            delta[crop]=100*(later[crop]["ratio"]-row[crop]["ratio"])
        pairs[f"{a}-{b}"]={"days":(date.fromisoformat(later["date"])-date.fromisoformat(row["date"])).days,
                           "ratio_change_pp":delta}
    return dict(protocol=PROTOCOL,editions=out,pairs=pairs,training=False)

if __name__=="__main__":
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
