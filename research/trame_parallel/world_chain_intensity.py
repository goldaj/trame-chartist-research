"""Audit duplicate on-chain extracts and ratio aliases on dates of measurement."""
import json,sys,hashlib,math
from pathlib import Path
from datetime import date,timedelta
from decimal import Decimal
FIELDS=("TxCnt","BlkCnt","FeeTotNtv")
PIN="592b4584453fb63e4b8169d032e6aef9bd9c723ca90211459945e12ca060a303"
def read(path):
    raw=Path(path).read_bytes();data=json.loads(raw)
    assert not data.get("next_page_token")
    r={}
    for x in data["data"]:
        d=date.fromisoformat(x["time"][:10])
        assert d<date(2022,1,1) and x["asset"]=="btc" and d not in r and "T00:00:00" in x["time"]
        z=[Decimal(x[k]) for k in FIELDS]
        assert all(j>0 for j in z)
        r[d]=z
    return hashlib.sha256(raw).hexdigest(),r
def cl(a,b):
    v=math.log(float(a/b))
    return int(v>.05)-int(v<-.05)
def word(a,b):
    h,j,k=a; x,y,z=b
    return cl(h/j,x/y),cl(k/h,z/x)
def main(paths):
    (p,a),(q,b)=map(read,paths);assert q==PIN
    dates=sorted(a.keys()&b.keys());assert len(dates)==1824 and min(dates)==date(2017,1,1) and max(dates)==date(2021,12,29)
    m=[sum(a[d][j]!=b[d][j] for d in dates) for j in range(3)]
    pnt=ratio=tn=fe=revision=0
    for d in dates:
        prev=d-timedelta(days=1)
        if prev not in a or prev not in b:continue
        x=word(b[d],b[prev]);y=word(a[d],a[prev])
        tn+=x[0]==cl(b[d][0],b[prev][0])
        fe+=x[1]==cl(b[d][2],b[prev][2])
        ratio+=(x[0]==cl(b[d][0],b[prev][0])) and (x[1]==cl(b[d][2],b[prev][2]))
        revision+=x!=y
        pnt+=1
    print(json.dumps(dict(n=len(dates),updates=dict(zip(FIELDS,m)),old_sha=p,new_sha=q,
               pairs=pnt,ratio_match_tx=tn,ratio_match_fee=fe,full_raw_alias=ratio,word_changed_between_downloads=revision),sort_keys=True,indent=2))
if __name__=="__main__":main(sys.argv[1:])
