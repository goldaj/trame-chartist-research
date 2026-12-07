"""Bounded acquisition of Cboe historical VIX3M closing values; no redistribution."""
import argparse
import csv
from datetime import datetime
from hashlib import sha256
from pathlib import Path
from urllib.request import Request,urlopen

URL="https://cdn-api.cboe.com/api/global/us_indices/daily_prices/VIX3M_History.csv"
START=datetime(2015,1,1).date()
END=datetime(2022,1,1).date()


def fetch(path):
    req=Request(URL,headers={"User-Agent":"TRAME-historical-research/1"})
    rows=[]
    with urlopen(req,timeout=12) as res:
        assert res.status==200 and res.geturl()==URL
        header=next(res).decode("ascii").strip()
        assert header=="DATE,OPEN,HIGH,LOW,CLOSE"
        prior=None
        for line in res:
            date=datetime.strptime(line.split(b",",1)[0].decode("ascii"),"%m/%d/%Y").date()
            assert prior is None or prior<date
            prior=date
            if date>=END:
                break
            if date<START:
                continue
            row=next(csv.reader([line.decode("ascii")]))
            val=float(row[4])
            assert 0<val<1000
            rows.append((date,val))
            assert len(rows)<=1800
    assert len(rows)>=1600 and rows[-1][0].year==2021
    data="date,close\n"+"".join(f"{d},{p:.8f}\n" for d,p in rows)
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(data)
    print(len(rows),rows[0][0],rows[-1][0],sha256(path.read_bytes()).hexdigest())


if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--out",type=Path,required=True)
    fetch(p.parse_args().out)
