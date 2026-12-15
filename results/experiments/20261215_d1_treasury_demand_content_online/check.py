from pathlib import Path
from hashlib import sha1,sha256
from importlib.util import spec_from_file_location,module_from_spec
import sys,json
import numpy as np
from datetime import datetime,timezone
from zoneinfo import ZoneInfo
from decimal import Decimal as Dec, ROUND_HALF_UP
D=86400
PIN="2d4af7ac7a48a61535d20cfbdf9a91afc4b4d0ead9b939890443b84b005db383"
def ep(s):
 return int(datetime.fromisoformat(s).replace(tzinfo=timezone.utc).timestamp())
def predict(X0,r0,X1,r1,ts,origin,online):
 A=X0.T@X0;b=X0.T@r0;n=len(r0)
 ridge=np.diag(np.r_[0.,np.ones(X0.shape[1]-1)*.25])
 pp=[];processed=0
 for i,j in enumerate(X1):
  while online and processed<i and ts[processed]<=origin[i]:
   x=X1[processed];A+=np.outer(x,x);b+=x*r1[processed];n+=1
   processed+=1
  assert n-len(r0)<=i
  pp.append(float(j@np.linalg.solve(A/n+ridge,b/n)))
 return np.array(pp),processed
def selftest():
 X0=np.c_[np.ones(4),np.arange(4.)]
 X1=np.c_[np.ones(5),np.arange(5.)]
 r0=np.array([.1,.2,-.1,.2]);r1=np.array([.3,-.4,.4,-.3,.3]);v=r1.copy();v[2]+=.5
 ts=np.arange(1,6)*D
 a,n=predict(X0,r0,X1,r1,ts,ts-D,True)
 b,_=predict(X0,r0,X1,v,ts,ts-D,True)
 np.testing.assert_array_equal(a[:3],b[:3]);assert np.any(a[3:]!=b[3:]) and n==4
def analysis(data):
 path=Path("daily39/private_predictions.npz")
 assert sha256(path.read_bytes()).hexdigest()==PIN
 a0=ep("2020-01-01"); a1=ep("2021-01-01"); a2=ep("2022-01-01")
 with np.load(path) as r:
  ts=r["t"]; m=(ts>=a0)&(ts<a2)
  ts,y,q,pr=[r[k][m] for k in ("t","y","additive","prior")]
 y=y.astype(bool); origin=ts-D
 assert np.isfinite(q).all() and np.isfinite(pr).all()
 base=q>pr; test=ts>=a1
 assert sum(test)==365 and np.all(ts%D==0) and np.all(np.diff(ts)==D)
 avail={}; order=sorted(data)
 for k,r in data.items():
  if "error" in r:continue
  C=Dec(r["CompetitiveAccepted"])
  assert sum(Dec(r[z]) for z in ("PrimaryDealerAccepted","DirectBidderAccepted","IndirectBidderAccepted"))==C
  rc=(Dec(r["TotalTendered"])-Dec(r["SOMATendered"]))/(Dec(r["TotalAccepted"])-Dec(r["SOMAAccepted"]))
  assert rc.quantize(Dec(".01"),rounding=ROUND_HALF_UP)==Dec(r["BidToCoverRatio"])
  rt=int(datetime.fromisoformat(r["AuctionDate"]+"T"+r["ReleaseTime"]).replace(tzinfo=ZoneInfo("America/New_York")).timestamp())
  e=(rt//D+1)*D
  assert 0<e-rt<=D
  avail[k]=(rt,e,np.array([float(r["BidToCoverRatio"]),float(Dec(r["IndirectBidderAccepted"])/C)]))
 paths=[]
 for i in range(2,len(order)):
  win=order[i-2:i+1]
  assert all(k in avail for k in win)
  old,prev,cur=[avail[k] for k in win]
  ep0=cur[1]; ix=np.searchsorted(origin,ep0+np.arange(3)*D)
  assert np.all(ix<len(origin)) and np.array_equal(origin[ix],ep0+np.arange(3)*D)
  assert np.all(origin[ix]>cur[0]) and cur[0]>prev[0]>old[0] and np.all(test[ix]==test[ix[0]])
  paths.append((ix,cur[2]-prev[2],prev[2]-old[2]))
 ids=np.array([i for i,*_ in paths]); a=np.array([x for _,x,_ in paths]); b=np.array([x for _,_,x in paths]);tr=~test[ids[:,0]]; te=~tr
 assert tr.sum()==10 and te.sum()==12 and np.unique(ids).size==ids.size and ts[ids[tr]].max()<=origin[ids[te]].min()
 u0=ids[tr].ravel();u1=ids[te].ravel()
 assert np.all(ts[u1][:-1]<=origin[u1][1:])
 score={};losses={}
 def evaluate(name,delta,n):
  v=q.copy();v[u1]=np.clip(v[u1]+delta,0,1);u=v>pr
  ch=(u!=base)&test; benefit=(u==y)&ch
  eq=(u[test]==y[test]); yy=y[test]
  loss=(v[u1]-y[u1])**2
  losses[name]=loss.reshape(-1,3).mean(1)
  score[name]={"brier_window":float(loss.mean()),"ba_all_pct":50*float(eq[yy].mean()+eq[~yy].mean()),"changed":int(ch.sum()),"repairs":int(benefit.sum()),"harms":int((ch&~benefit).sum()),"new_labels_used":n}
 evaluate("twin",np.zeros(len(u1)),0)
 for n,z in {"calendar":np.zeros((len(ids),0)),"fusion":a,"lagged":b}.items():
  zz=np.repeat(z,3,axis=0); rr=np.repeat(tr,3)
  mu=zz[rr].mean(0);sd=zz[rr].std(0);assert np.all(sd>0)
  X=np.c_[np.ones(len(zz)),(zz-mu)/sd]
  for mode in ("frozen","online"):
   pp,n0=predict(X[rr],y[u0]-q[u0],X[~rr],y[u1]-q[u1],ts[u1],origin[u1],mode=="online")
   evaluate(n+"_"+mode,pp,n0)
 ix=np.random.default_rng(20261215).integers(te.sum(),size=(2000,te.sum()))
 contrast={k:np.quantile((losses[k]-losses["fusion_online"])[ix].mean(1),[.025,.975]).tolist() for k in ("fusion_frozen","calendar_online","lagged_online","twin")}
 return dict(train_editions=int(tr.sum()),test_editions=int(te.sum()),train_origins=len(u0),test_origins=len(u1),all_targets=int(test.sum()),scores=score,brier_fusion_online_gain_ci=contrast)
if __name__=="__main__":
 parent=Path(sys.argv.pop(1)); assert sha1(f"blob {len(parent.read_bytes())}\0".encode()+parent.read_bytes()).hexdigest()=="c55b16dc24322659c7ef772a9fa37f169d5cfecd"
 spec=spec_from_file_location("public_h1_fetcher",parent);m=module_from_spec(spec);spec.loader.exec_module(m)
 selftest();print(json.dumps(analysis(m.read_all()),indent=2))
