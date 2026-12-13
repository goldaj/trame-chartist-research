from pathlib import Path
from hashlib import sha256
import zipfile,io,csv,json
import numpy as np
H=3600000
stamp=lambda s:int(np.datetime64(s,"ms").astype(int))
def load(folder,asset):
    a=[];pins={};rejected=0
    for year in (2020,2021):
     for m in range(1,13):
        key=f"{year}-{m:02d}"
        p=Path(folder)/f"{asset}USDT-fundingRate-{key}.zip"
        raw=p.read_bytes()
        h,n=Path(str(p)+".CHECKSUM").read_text().split();assert n.lstrip("*")==p.name and sha256(raw).hexdigest()==h
        pins[key]=h
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
          assert z.namelist()==[p.stem+".csv"]
          r=csv.DictReader(io.StringIO(z.read(z.namelist()[0]).decode()))
          assert r.fieldnames==["calc_time","funding_interval_hours","last_funding_rate"]
          for row in r:
            t=int(row["calc_time"]); interval=int(row["funding_interval_hours"]);rate=float(row["last_funding_rate"])
            if not stamp("2020")<=t<stamp("2022"):
                rejected+=1; continue
            assert np.isfinite(rate)
            a.append((t,interval,rate))
    a=np.array(a); t=a[:,0].astype(np.int64)
    assert (np.diff(t)>0).all()
    slot=(t+4*H)//(8*H)*(8*H)
    assert np.unique(slot).size==t.size and (abs(t-slot)<=60000).all() and (a[:,1]==8).all()
    return dict(zip(slot,zip(t,np.rint(1e8*a[:,2]).astype(np.int64)))),pins

b,hb=load("funding_sources","BTC")
e,he=load("ethfunding_sources","ETH")
t=np.array(sorted(b.keys()&e.keys()),dtype=np.int64)
assert len(t)>2000 and (t<stamp("2022")).all()
bts,bv=np.array([b[k] for k in t]).T
ets,ev=np.array([e[k] for k in t]).T
ceil=lambda x:(x+2*H-1)//H*H
bh,eh=ceil(bts),ceil(ets)
g=np.arange(stamp("2020"),stamp("2022"),H)
idx=lambda ready:np.searchsorted(ready,g,side="right")-1
bi,ei,ai,ni=(idx(x) for x in (bh,eh,np.maximum(bh,eh),t+H))
ok=(bi>=0)&(ei>=0)&(ai>=0)&(ni>=0)
ind=bv[bi]-ev[ei]; joint=bv[ai]-ev[ai]; nominal=bv[ni]-ev[ni]
n=lambda x:int(np.sum(ok&x))
print(json.dumps(dict(btc_rows=len(b),eth_rows=len(e),paired_slots=len(t),grid=int(ok.sum()),
 mixed=n(bi!=ei),changed=n(ind!=joint),changed_sign_including_zero=n(np.sign(ind)!=np.sign(joint)),
 strict_sign_inverted=n(np.sign(ind)*np.sign(joint)==-1),
 nominal_vs_joint_changed=n(nominal!=joint),nominal_vs_joint_newer=n(ni!=ai),
 same_computation_ms=int(sum(bts==ets)), btc_pins=hb,eth_pins=he),sort_keys=True))
