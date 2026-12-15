from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256, sha1
from pathlib import Path
import json,re,subprocess,sys,xml.etree.ElementTree as ET
def get(pair):
    key,q=pair
    assert re.fullmatch(r"https://www\.treasurydirect\.gov/xml/R_202[01][0-9]{4}_[0-9]+\.xml",q["url"])
    p=Path(sys.argv[2])/(key+".xml")
    if p.exists(): data=p.read_bytes()
    else:
        z=subprocess.run(["curl","-fsSL","--max-time","8","--max-filesize","100000",q["url"]],capture_output=True,timeout=10)
        if z.returncode: return key,{"error":z.stderr.decode(errors="replace").strip()}
        data=z.stdout
    if sha256(data).hexdigest()!=q["sha256"]:return key,{"error":"sha256_mismatch"}
    p.write_bytes(data)
    a={x.tag.split("}")[-1]:(x.text or "").strip() for x in ET.fromstring(data).iter() if not len(x)}
    return key,a
def read_all():
    r=Path(sys.argv[1]).read_bytes()
    s=Path(sys.argv[3]).read_bytes()
    assert sha1(f"blob {len(r)}\0".encode()+r).hexdigest()=="eb271b2d98a362b2dc926fca1e9a49cea618aed3"
    assert sha1(f"blob {len(s)}\0".encode()+s).hexdigest()=="f201c8d202054f5c10371c560f6dc58501aa0d0a"
    q={**json.loads(r),**json.loads(s)["verified"]}
    assert len(q)==24
    with ThreadPoolExecutor(max_workers=4) as ex:
        rows=dict(ex.map(get,q.items()))
    return rows
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
import numpy as np
from decimal import Decimal as Dec, ROUND_HALF_UP
H=3600
P="ef9cb0b126b7f84dd77efb9b2438103e83d34fdbb9a41a96514378b3c9d02546"
def ep(s):
 return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def analysis(rows):
 path=Path("exotic54/private_predictions.npz")
 assert sha256(path.read_bytes()).hexdigest()==P
 a0=ep("2020-01-01"); a1=ep("2021-01-01"); a2=ep("2022-01-01")
 with np.load(path) as r:
  ts=r["t"]; m=(ts>=a0+H)&(ts<a2)
  ts,y,q,pr=[r[k][m] for k in ("t","y","cut","prior")]
 y=y.astype(bool); origin=ts-H
 assert np.isfinite(q).all() and np.isfinite(pr).all()
 base=q>pr; test=origin>=a1
 assert sum(test)==8759
 avail={}; order=sorted(rows)
 for k,r in rows.items():
  if "error" in r:continue
  C=Dec(r["CompetitiveAccepted"])
  assert sum(Dec(r[z]) for z in ("PrimaryDealerAccepted","DirectBidderAccepted","IndirectBidderAccepted"))==C
  rc=(Dec(r["TotalTendered"])-Dec(r["SOMATendered"]))/(Dec(r["TotalAccepted"])-Dec(r["SOMAAccepted"]))
  assert rc.quantize(Dec(".01"),rounding=ROUND_HALF_UP)==Dec(r["BidToCoverRatio"])
  rt=int(datetime.fromisoformat(r["AuctionDate"]+"T"+r["ReleaseTime"]).replace(tzinfo=ZoneInfo("America/New_York")).timestamp())
  e=(rt//H+1)*H
  assert 0<e-rt<=H
  avail[k]=(rt,e,np.array([float(r["BidToCoverRatio"]),float(Dec(r["IndirectBidderAccepted"])/C)]))
 paths=[]; missed=0
 for i in range(2,len(order)):
  win=order[i-2:i+1]
  if not all(k in avail for k in win):
   missed+=1
   continue
  old,prev,cur=[avail[k] for k in win]
  ep0=cur[1]; ix=np.searchsorted(origin,ep0+np.arange(12)*H)
  if np.any(ix==len(origin)) or not np.array_equal(origin[ix],ep0+np.arange(12)*H):
   missed+=1
   continue
  assert np.all(origin[ix]>cur[0]) and cur[0]>prev[0]>old[0] and np.all(test[ix]==test[ix[0]])
  paths.append((ix,cur[2]-prev[2],prev[2]-old[2]))
 assert len(paths)>=10
 id=np.array([v[0] for v in paths]); a=np.array([v[1] for v in paths]); b=np.array([v[2] for v in paths]);tr=~test[id[:,0]]; te=~tr
 assert tr.sum()>=5 and te.sum()>=5 and np.unique(id).size==id.size and ts[id[tr]].max()<=origin[id[te]].min()
 target=(y[id[tr]]-q[id[tr]]).mean(1)
 def fit(z):
  x=z[tr]; sd=x.std(0); assert np.all(sd>0)
  mean=x.mean(0)
  z=(z-mean)/sd
  X=np.c_[np.ones(len(z)),z]
  A=X[tr]; ridge=np.diag(np.r_[0.,np.ones(z.shape[1])*.25])
  B=np.linalg.solve(A.T@A/len(A)+ridge,A.T@target/len(A))
  return B,X[te]@B
 variants={"cut":np.empty((len(id),0)),"calendar":np.empty((len(id),0)),
     "ratio":a[:,:1],"indirect":a[:,1:],"fusion":a,"lagged":b}
 scores={};losses={}
 jj=id[te]; tf=np.flatnonzero(test)
 for name,xx in variants.items():
  if name=="cut": coef=np.array([0.]);delta=np.zeros(te.sum())
  else:coef,delta=fit(xx)
  v=q.copy();v[jj]=np.clip(v[jj]+delta[:,None],0,1);u=v>pr
  ch=(u!=base)&test; benefit=(u==y)&ch
  eq=u[tf]==y[tf]; yy=y[tf]
  scores[name]={"brier_window":float(np.square(v[jj]-y[jj]).mean()),"brier_all":float(np.square(v[tf]-y[tf]).mean()),"ba_all_pct":50*float(eq[yy].mean()+eq[~yy].mean()),"changed":int(ch.sum()),"repairs":int(benefit.sum()),"harms":int((ch&~benefit).sum()),"coefficients":coef.tolist()}
  losses[name]=np.square(v[jj]-y[jj]).mean(1)
 ix=np.random.default_rng(20261215).integers(te.sum(),size=(2000,te.sum()))
 contrast={k:np.quantile((losses[k]-losses["fusion"])[ix].mean(1),[.025,.975]).tolist() for k in ("calendar","lagged","cut")}
 return dict(train_editions=int(tr.sum()),test_editions=int(te.sum()),train_n=int(tr.sum()*12),test_n=int(te.sum()*12),all_test_n=int(test.sum()),skipped_windows=missed,unavailable_files=sorted(set(rows)-set(avail)),scores=scores,brier_fusion_gain_ci=contrast)
if __name__=="__main__":
 rows=read_all()
 if any("error" in x for x in rows.values()): rows=read_all()
 print(json.dumps(analysis(rows),indent=2))
