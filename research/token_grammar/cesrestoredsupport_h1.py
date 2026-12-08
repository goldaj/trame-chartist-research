"""H1-655: replay H1-648 availability with the 11 individually corroborated releases."""
from hashlib import sha256
from pathlib import Path
import json
from research.token_grammar.jobflowsupport_h1 import releases,audit,H,D
P="702eb3aecceca1733ef23bbaa87f6fd931ffef85"
SOURCES=[
  {
    "path": "results/experiments/20261208_s3r_d1_cesmillion/metrics.json",
    "blob": "9a13ded83b8db2f31d9327cb3485465e3fb1375a",
    "rows": [
      [
        "2020-06-05",
        "250b8261a1d4f50e1d7ec02d71ee42c0054cb43677d3e5fef9497223245a785b",
        2509,
        130403,
        132912,
        "2020-06-05T12:30:00+00:00"
      ],
      [
        "2020-07-02",
        "da8005a6db1dfba2ed147136f735c2dbd80a090d0a3db8553ded7b4b74279200",
        4800,
        133002,
        137802,
        "2020-07-02T12:30:00+00:00"
      ],
      [
        "2020-08-07",
        "51248a82f29759da895a06259146d5baa97e62e3180f9ffee623b0ee83435f0b",
        1763,
        137819,
        139582,
        "2020-08-07T12:30:00+00:00"
      ],
      [
        "2020-09-04",
        "4a5fd06292b26a2e02df7592d5b2e37904e5e9bd49a76f21c688531af30c0bf1",
        1371,
        139543,
        140914,
        "2020-09-04T12:30:00+00:00"
      ]
    ]
  },
  {
    "path": "results/experiments/20261208_s3r_d1_cesparenthesis/metrics.json",
    "blob": "5bbac57fd087ab4124d45b239d1994e21071ad2f",
    "rows": [
      [
        "2019-06-07",
        "1fe572d3b3047729e24cffdcffd55d50d78fc08810ec9187e48c89232fd5311d",
        75,
        151020,
        151095,
        "2019-06-07T12:30:00+00:00"
      ],
      [
        "2021-02-05",
        "91023b22a8c2369c11fe0966bafabaefc81fc45cff59634538d3e136a4ece674",
        49,
        142582,
        142631,
        "2021-02-05T13:30:00+00:00"
      ]
    ]
  },
  {
    "path": "results/experiments/20261208_s3r_d1_ceshousehold/metrics.json",
    "blob": "3a39563ff449160f989dbfe6d123ae7122ddadc2",
    "rows": [
      [
        "2019-12-06",
        "3f2822b494c1fc9865fbbb0d2055deb82cd85ffaf6a2388da606e01ca0051828",
        266,
        151986,
        152252,
        "2019-12-06T13:30:00+00:00"
      ],
      [
        "2020-01-10",
        "bf3dbae354b5ff78de3e664f4f03f94fbcb8152c38e23fdfbc37e6ba08a5e1c7",
        145,
        152238,
        152383,
        "2020-01-10T13:30:00+00:00"
      ],
      [
        "2020-02-07",
        "977bffbb6a54030946a11d965bb4f76e2c3a194f1264c136f22d123d221844af",
        225,
        151961,
        152186,
        "2020-02-07T13:30:00+00:00"
      ],
      [
        "2020-03-06",
        "42d0e530d546ae4ba97751e7f62f409eda1fb303bc3bb6227124abf5eb5df114",
        273,
        152271,
        152544,
        "2020-03-06T13:30:00+00:00"
      ],
      [
        "2020-04-03",
        "56482b29cf8a72eca63f7fbe1ed9f2d30f1e42d7695dc66968be1077e2fa97a5",
        -701,
        152487,
        151786,
        "2020-04-03T12:30:00+00:00"
      ]
    ]
  }
]
def main():
    original=releases(); dates={u.date().isoformat():(u,ok) for u,ok,_ in original}
    patched={}
    for source in SOURCES:
        for d,digest,k,before,after,clock in source["rows"]:
            u,ok=dates[d]
            assert u.isoformat()==clock and not ok and d not in patched
            raw=(Path("workprint_sources")/f"empsit_{u:%m%d%Y}.htm.prefix").read_bytes()
            assert sha256(raw).hexdigest()==digest and after-before==k
            patched[d]=k
    assert len(patched)==11 and "2020-05-08" not in patched and not dates["2020-05-08"][1]
    current=[(u,ok or u.date().isoformat() in patched,e) for u,ok,e in original]
    horizons={}
    for label,step,n in (("h1",H,72),("d1",D,6)):
        before=audit(original,step,n);after=audit(current,step,n)
        assert before["coverage"]["calendar"]==after["coverage"]["calendar"]
        for a,b in zip(before["editions"],after["editions"]):
            assert (a["month"],a["latest_dates"])==(b["month"],b["latest_dates"])
            assert a["eligible"]<=b["eligible"] and a["paired"]<=b["paired"]
        cc=after["coverage"]
        after["lost_vs_calendar"]={key:[e["month"] for e in after["editions"][1:] if not e[key]]
                                   for key in ("eligible","paired")}
        after["eligible_monitor_years"]={arm:[y for y,r in records.items() if r["origins"]]
                                          for arm,records in cc.items()}
        horizons[label]=dict(before=before,after=after,
          latest_two_years=len(after["eligible_monitor_years"]["latest"])>=2,
          paired_two_years=len(after["eligible_monitor_years"]["matched_both"])>=2)
    print(json.dumps(dict(protocol=P,sources=SOURCES,horizons=horizons,
      implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      restored_releases=len(patched),may_08_still_excluded=True,no_fit=True,market_data_read=False,
      reserve_opened=False),indent=2,sort_keys=True))
if __name__=="__main__":main()
