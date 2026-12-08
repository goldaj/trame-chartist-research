"""H1-674: read dated EIA vintage workbooks, never market data."""
from datetime import date, datetime, time, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
from zoneinfo import ZoneInfo
from openpyxl import load_workbook

PROTOCOL="e029319037b6d03647bef29863f10c64c6aa7232"
SOURCES=[
  [
    "2020-04-15",
    "2020-04-10"
  ],
  [
    "2020-04-22",
    "2020-04-17"
  ],
  [
    "2020-04-29",
    "2020-04-24"
  ],
  [
    "2020-05-06",
    "2020-05-01"
  ],
  [
    "2020-05-13",
    "2020-05-08"
  ],
  [
    "2020-05-20",
    "2020-05-15"
  ],
  [
    "2020-05-28",
    "2020-05-22"
  ],
  [
    "2020-06-03",
    "2020-05-29"
  ],
  [
    "2020-06-10",
    "2020-06-05"
  ],
  [
    "2020-06-17",
    "2020-06-12"
  ],
  [
    "2020-06-24",
    "2020-06-19"
  ],
  [
    "2021-04-14",
    "2021-04-09"
  ],
  [
    "2021-04-21",
    "2021-04-16"
  ],
  [
    "2021-04-28",
    "2021-04-23"
  ],
  [
    "2021-05-05",
    "2021-04-30"
  ],
  [
    "2021-05-12",
    "2021-05-07"
  ],
  [
    "2021-05-19",
    "2021-05-14"
  ],
  [
    "2021-05-26",
    "2021-05-21"
  ],
  [
    "2021-06-03",
    "2021-05-28"
  ],
  [
    "2021-06-09",
    "2021-06-04"
  ],
  [
    "2021-06-16",
    "2021-06-11"
  ],
  [
    "2021-06-23",
    "2021-06-18"
  ]
]
DIGESTS={
  "2020-04-15": "a87175a4d19cc59aaf22de869047f863b6c596e289af35e4497dafacf35e4ba5",
  "2020-04-22": "c830ce7c5a73ddac50846bfc7729b7d7e84a49275c2e7db0fa3af629772fcb5f",
  "2020-04-29": "09b9797a205b459d92caed34ef7420e55d5e7c9b7c5a507d0eb87399d3a1c5d1",
  "2020-05-06": "a1417f9c3cd34d269daefeb64a25642cd27fa36791b58ef1e673e7291e522c23",
  "2020-05-13": "9f2a1c3126750a1267adbf19c0234e8aeb5b0bddc35f19ead2180050e94872e3",
  "2020-05-20": "5ce85610a70a16a83b6680f273c5a2aa5f8e0a583183b0c4e4b6dde29fd1c2b5",
  "2020-05-28": "7b435dcd9643d58f014a3ad810f3a5eeca10bbf867ddcfa465b7048dcb3d2c83",
  "2020-06-03": "791ec8155fd108c29df4b13149126a1a6a97750862d55e47c65888290316e374",
  "2020-06-10": "c737a46f9fd91e80b6a1c996016434fa5b96690b265c6e387332adc2e8c86140",
  "2020-06-17": "e864b373fb771977e497b0f98ae48a5807675a287b802f4d617fa8f9b29e2bcf",
  "2020-06-24": "d8e5adb16ce9ebb6436fc7526dc0bd93a632e8e532a0b60aad7674bcabc17349",
  "2021-04-14": "ee8cbdb7923bdcea259a20b8dacd81e008ca8fc42b79ec489cc36021a1b3c250",
  "2021-04-21": "bee154c18e4576f49dfc361c4bf8394717aea05537ceadbfd655d5dc6f888ce7",
  "2021-04-28": "5cfbc36a02f239ee0ee3107b7abaaf56336fa5a13888a65c8bc227a45039ad15",
  "2021-05-05": "381c3f955c63696e5949433c21a9601da467ace2a3b3734c9c490b8a1348195e",
  "2021-05-12": "b0fbd3f189bdadc0ee64b48c3f7eed295c4d31ae79bb08c5e4f59f9d4eb7994b",
  "2021-05-19": "82513d9ef4bd587fc24b6754766013e734c094ce79a0d658895214be200b27a9",
  "2021-05-26": "b66817ce28a4addac1ddeb3dbdfd715dacfbee6aaf0cab2d8d2a0f3b22b9685c",
  "2021-06-03": "f4e8201527b1407f884fdb7aa0a2930190ce7908c2ec4910ccfd0b02d73203db",
  "2021-06-09": "a671428c2aa1ff9b7198cf01460ab9995b357e1fad86c4ff65df256d5cd4bc7c",
  "2021-06-16": "6d53365e74c8061039c83dd9397fb51d50b68fc4fae255ad3ccbb2b3234b989f",
  "2021-06-23": "cedd8942355d145ce46498fdc8ff5e27c24e5a042e2567315af8c993860d928a"
}
def gate(day):
    cut=datetime.combine(day+timedelta(days=1),time(),ZoneInfo("America/New_York"))
    return (cut.astimezone(timezone.utc)+timedelta(hours=1)).isoformat()

def value(s,day,kind):
    rows=[r[0].row for r in s.iter_rows(min_col=1,max_col=1)
          if (str(r[0].value).startswith("Cushing") if kind=="cushing" else r[0].value=="U.S. TOTAL")]
    if not rows:return None
    r,=rows
    c,=[x.column for x in s[r] if isinstance(x.value,datetime) and x.value.date()==day]
    assert all(f in str(s.cell(r+k,1).value) for k,f in ((3,"Net stocks"),(4,"Working storage capacity"),(5,"Net stocks percent")))
    n,w,p=(s.cell(r+k,c).value for k in (3,4,5))
    r_exact=n/w
    gap=abs(r_exact-p)
    assert gap<1e-10 or (abs(p-round(p,2))<1e-10 and gap<=.005+1e-10)
    return dict(net=n,capacity=w,ratio=r_exact,published_ratio=p,rounded=gap>=1e-10,pct_cell=s.cell(r+5,c).coordinate)
def run(folder):
    assert gate(date(2020,4,8))=="2020-04-09T05:00:00+00:00"
    assert gate(date(2020,1,7))=="2020-01-08T06:00:00+00:00"
    editions=[]
    failed=[]
    windows={}
    changes=[]
    prev=None
    for d,day in SOURCES:
        ds=d.replace("-","_")
        p=folder/f"{ds}.xlsx"
        if d not in DIGESTS:
            failed.append(d);prev=None;continue
        h=sha256(p.read_bytes()).hexdigest()
        assert h==DIGESTS[d]
        s=load_workbook(p,data_only=True)["Crude oil storage capacity"]
        obs=date.fromisoformat(day)
        a,b=(value(s,obs,k) for k in ("cushing","national"))
        start=gate(date.fromisoformat(d))
        editions.append(dict(release=d,week=day,first_safe_hour=start,cushing=a,national=b,
            sha256=h,workbook=f"https://www.eia.gov/petroleum/supply/weekly/archive/{d[:4]}/{ds}/wcrudeoilstorage.xlsx"))
        if a is None or b is None:prev=None;continue
        cap=(a["capacity"],b["capacity"])
        if prev is not None and d[:4]==prev[0][:4] and cap!=prev[1]:
            changes.append(dict(earlier=prev[0],release=d,old=prev[1],new=cap))
        prev=d,cap
        start=datetime.fromisoformat(start)
        for k in range(72):
            o=start+timedelta(hours=k)
            assert o not in windows
            windows[o]=d
    usable=[]
    for o,d in windows.items():
        cutoff=o.replace(day=1,hour=0)-timedelta(hours=20)
        n=sum(h+timedelta(hours=1)<cutoff for h in windows)
        if n>=720:usable.append((o,d))
    return dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      editions=editions,not_retrieved=failed,capacity_changes=changes,raw_hours=len(windows),
      trainable_hours=len(usable),trainable_episodes=len(set(d for _,d in usable)),
      trainable_by_year={y:sum(t.year==y for t,_ in usable) for y in (2020,2021)},predictive_fit=False)
if __name__=="__main__":
    import sys
    print(json.dumps(run(Path(sys.argv[1])),indent=2,sort_keys=True))
