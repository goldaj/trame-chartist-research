"""Edition-clock next-leader test from the existing frozen CPI corpus."""
from pathlib import Path
from decimal import Decimal
from hashlib import sha256
from datetime import datetime,timedelta
from zoneinfo import ZoneInfo
import json
import numpy as np
from research.token_grammar.cpicomposition_d1_849 import extract,glyph,CATS,PIN
from research.token_grammar.worldtoken_d1_839 import cond,freq

def read(root):
    h=(root/"cpi-headline-2017-2021.json").read_bytes()
    assert sha256(h).hexdigest()==PIN
    out=[]
    for d in json.loads(h)["rows"]:
        assert "2017"<=d["day"]<"2022"
        p=(root/(d["source"].rsplit("/",1)[1]+".prefix")).read_bytes()
        assert sha256(p).hexdigest()==d["prefix_sha256"] and len(p)==d["prefix_bytes"]
        actual=Decimal(str(d["headline_pct"]))
        v=glyph(extract(p.decode("utf-8","replace"),actual))
        assert v["dominant"] in CATS
        gate=datetime.fromisoformat(d["day"]+"T"+d["time_et"]).replace(tzinfo=ZoneInfo("America/New_York")).astimezone(ZoneInfo("UTC"))+timedelta(minutes=90)
        out.append((gate,int(actual>0)-int(actual<0)+1,CATS.index(v["dominant"])))
    assert len(out)==56 and all(a[0]<b[0] for a,b in zip(out,out[1:]))
    return out

def adjacent(a,b):
    return b.year*12+b.month-(a.year*12+a.month)==1

def models(y,headline,leader,lag,train):
    base=np.broadcast_to(freq(y[train],4),(len(y),4))
    simple=cond(headline,y,train,4,base)
    return {"frequency":base,"headline":simple,
            "plus_previous_leader":cond(headline*4+leader,y,train,4,simple),
            "plus_delayed_leader":cond(headline*4+lag,y,train,4,simple)}

def run():
    data=read(Path("printtime_sources"))
    rows=[]
    for a,b,c in zip(data,data[1:],data[2:]):
        if adjacent(a[0],b[0]) and adjacent(b[0],c[0]):
            rows.append((c[0].year,c[2],b[1],b[2],a[2]))
    t,y,h,z,z0=np.array(rows).T;train=t<2021;test=t==2021
    assert train.sum()>=25 and test.sum()>=8 and t.max()==2021
    p=models(y,h,z,z0,train)
    y_alt=y.copy();y_alt[test]=(y[test]+1)%4
    q=models(y_alt,h,z,z0,train)
    for k in p:np.testing.assert_array_equal(p[k],q[k])
    assert adjacent(datetime(2020,12,10),datetime(2021,1,13))
    assert not adjacent(datetime(2021,1,13),datetime(2021,3,13))
    score={k:{"bits":float(-np.log2(v[test][np.arange(test.sum()),y[test]]).mean()),
              "exact":int((v[test].argmax(1)==y[test]).sum())} for k,v in p.items()}
    print(json.dumps({"editions":len(data),"eligible_train":int(train.sum()),"eligible_test":int(test.sum()),
                      "rejected_gaps_or_warmup":len(data)-len(rows),"classes":CATS,"monitored_leader_histogram":np.bincount(y[test],minlength=4).tolist(),
                      "scores":score,"source_manifest_sha256":PIN,"code_sha256":sha256(Path(__file__).read_bytes()).hexdigest()},sort_keys=True,indent=2))
if __name__=="__main__":run()
