from pathlib import Path
from hashlib import sha256
import zipfile,io,csv,json
import numpy as np
from research.token_grammar.wickchoir import read,summary
from research.token_grammar import triscope as tr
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

ref=Path("exotic54/private_predictions.npz")
assert sha256(ref.read_bytes()).hexdigest()=="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
with np.load(ref,allow_pickle=False) as z: targets,y,prior,base=(z[k] for k in ("t","y","prior","cut"))
assert len(targets)==43800 and targets.max()<stamp("2022")//1000
assert sha256(tr.files(Path("input"),"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
ht,hx=read("H1",Path("input"),3600)
j=np.searchsorted(ht,targets)
assert np.array_equal(ht[j],targets) and np.array_equal(ht[j-1],targets-3600) and np.array_equal(y,hx[j,3]>hx[j-1,3])
origin=(targets-3600)*1000
latest=np.maximum(bh,eh); ix=np.searchsorted(latest,origin,side="right")-1
valid=(ix>=1)
i=np.maximum(ix,1)
assert (latest[i[valid]]<=origin[valid]).all()
age=np.clip((origin-latest[i])//H,0,8).astype(int);phase=((origin//H)%8).astype(int)
cal=np.c_[np.eye(9)[age],np.eye(8)[phase]]
btc=bv[i]/1e4; eth=ev[i]/1e4; common=(btc+eth)/2; spread=btc-eth
old=(bv[i-1]-ev[i-1])/1e4
arms=dict(age=cal,btc=np.c_[cal,btc],cross=np.c_[cal,common,spread],delayed=np.c_[cal,common,old])
train=valid&(targets*1000<stamp("2021")-20*H)
test=valid&(origin>=stamp("2021"))
preds={"base":base[test].copy()}; rep={}
for name,arr in arms.items():
 w=arr[train]; mu=w.mean(0); sig=np.maximum(w.std(0),.001)
 w=np.clip((w-mu)/sig,-6,6)
 coef=np.linalg.solve(w.T@w/len(w)+.1*np.eye(w.shape[1]),w.T@(y[train]-base[train])/len(w))
 v=np.clip(base[test]+.5*np.clip((arr[test]-mu)/sig,-6,6)@coef,0,1)
 preds[name]=v
 r=v>prior[test];q=base[test]>prior[test];yy=y[test]
 rep[name]=[int(sum((r==yy)&(q!=yy))),int(sum((r!=yy)&(q==yy)))]
print(json.dumps(dict(metrics=summary(targets[test]-3600,y[test],prior[test],preds),n_train=int(sum(train)),
 repairs_harms=rep,btc_pins=hb,eth_pins=he),sort_keys=True))
