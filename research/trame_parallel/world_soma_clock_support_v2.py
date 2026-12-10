"""Quantify publication-clock exposure for the archived SOMA macro block."""
import json
from datetime import datetime,date,time,timedelta
from pathlib import Path
from hashlib import sha256
from zoneinfo import ZoneInfo
import numpy as np
N=ZoneInfo("America/New_York")
ROOT=Path("experiments-local/world_soma_summary_clock")
def events():
    daily={}
    for y,m in json.loads((ROOT/"a.json").read_text()).items():
        raw=(ROOT/"source"/(y+".json")).read_bytes()
        assert sha256(raw).hexdigest()==m["sha256"]
        for a in json.loads(raw)["seclending"]["operations"]:
            if a.get("operationType")!="Securities Lending" or a.get("auctionStatus")!="Results":continue
            day=date.fromisoformat(a["operationDate"]);assert 2013<=day.year<=2021
            close=datetime.combine(day,time.fromisoformat(a["closeTime"]),N)
            upd=datetime.fromisoformat(a["lastUpdated"]).replace(tzinfo=N)
            daily.setdefault(day,[]).append(max(close,upd))
    out=[]
    for day,a in sorted(daily.items()):
        late=max(a);guard=datetime.combine(max(day,late.date())+timedelta(days=1),time(0),N)
        out.append([int(x.timestamp()) for x in (datetime.combine(day,time(0),N),late,guard)])
    return np.array(out)
def run():
    e=events();assert (np.diff(e,axis=0)>0).all()
    out={}
    for hz,name,step,shift,pin in (
        ("H1","rationalgrid_h1_1045",3600,3*3600,"a96124aef5af113c78019e8c7087b6f16a4514130527f665e077a71264f46cc5"),
        ("D1","rationalgrid_d1_945",86400,2*86400,"10cdb0c251f29e63e88be68316319ba3ec66b001c8b3b7bafffee9693521485e")):
        p=Path("experiments-local",name,"a","private_predictions.npz")
        assert sha256(p.read_bytes()).hexdigest()==pin
        with np.load(p,allow_pickle=False) as r:orig=r["t"]-shift
        assert ((np.diff(orig)>0)&(np.diff(orig)%step==0)).all() and orig.max()<int(datetime(2022,1,1,tzinfo=N).timestamp())
        t=[np.searchsorted(e[:,k],orig,side="right")-1 for k in range(3)]
        a,b,c=t;assert (a>=b).all() and (b>=c).all()
        stale=(orig-e[c,2])>96*3600
        new=np.r_[False,np.diff(c)>0]
        out[hz]=dict(n=len(orig),date_vs_reported=int((a!=b).sum()),reported_vs_guard=int((b!=c).sum()),
             date_vs_guard=int((a!=c).sum()),guard_older_96h=int(stale.sum()),distinct_known=int(len(np.unique(c))),
             guard_change_opportunities=int(new.sum()),known_gap_max_days=float((orig-e[c,2]).max()/86400))
    return out
if __name__=="__main__":print(json.dumps(run(),indent=2,sort_keys=True))
