from pathlib import Path
from hashlib import sha256
import zipfile,io,csv,json
import numpy as np
H=3600000
stamp=lambda s:int(np.datetime64(s,"ms").astype(int))
a=[];pins={};rejected=0
for year in (2020,2021):
 for m in range(1,13):
    key=f"{year}-{m:02d}"
    p=Path("funding_sources")/f"BTCUSDT-fundingRate-{key}.zip"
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
nom=(t+4*H)//(8*H)*(8*H); off=t-nom
ok=(a[:,1]==8)&(abs(off)<=60_000)
assert ok.all() and len(np.unique(nom))==len(nom)
from collections import defaultdict
masked=defaultdict(list); precise=defaultdict(list); D=24*H
for ms,model,rt in zip(t,nom,a[:,2]):
    day_nom=model//D*D
    day_act=ms//D*D
    masked[day_nom].append((int(model),rt))
    precise[day_act].append((int(ms),rt))
assert masked.keys()==precise.keys() and len(masked)==731
ready1={};ready2={};slack=[];changed=0
for day in sorted(masked):
    assert [int((s-day)//H) for s,_ in masked[day]]==[0,8,16] and len(precise[day])==3
    d1=day+D
    latest=max(t for t,_ in precise[day])+H
    d2=max(d1,(latest+D-1)//D*D)
    slack.append(int(d1-latest)); changed+=(d1!=d2)
    if d1<stamp("2022"):
        ready1[d1]=np.mean([r for _,r in masked[day]])
    if d2<stamp("2022"):
        ready2[d2]=np.mean([r for _,r in precise[day]])
assert all(np.isfinite(list(ready1.values())))
grid=range(stamp("2020"),stamp("2022"),D)
pool1=[d for d in grid if all(d-i*D in ready1 for i in range(1,28))]
pool2=[d for d in grid if all(d-i*D in ready2 for i in range(1,28))]
print(json.dumps(dict(raw_events=len(t),source_days=len(masked),admissible_complete_days=len(ready1),changed_ready_day=int(changed),
  changed_means=int(sum(ready1[k]!=ready2[k] for k in ready1.keys()&ready2.keys())),min_slack_ms=min(slack),
  window_eligible_nominal=len(pool1),window_eligible_exact=len(pool2),window_key_diff=len(set(pool1)^set(pool2)),
  pins=pins),sort_keys=True))
