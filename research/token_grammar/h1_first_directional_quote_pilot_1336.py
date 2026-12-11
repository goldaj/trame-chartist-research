import csv,gzip,json,sys
from hashlib import sha256
from pathlib import Path
from urllib.request import urlopen,Request
from urllib.parse import urlparse
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime,timezone
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
PIN={"2020-04-01":"99eda3fd0f847524501220523d83c015421fc9e2bdca6facf316f1cbbc607555","2021-04-01":"f0b26e15bb0bc3969cc1b2ee7fa58352a2af2d09c1c6d7eaad53fadef6d64bd2","2020-01-01":"c0ac5a94cb9151c96f895aeb20e7307f15d07a0a3df796fff50d00edfb644350","2021-01-01":"1f3cb33c79765f02bee0b4ded28488f7b4d3e62bc83804f26582476a1dc3332f","2020-07-01":"a08f5403fe834670c0f7c85b8b0ea72ead959ea1131e3fcd692e3ba53212e1ef","2021-07-01":"7886a32e768871f2cae99cd07fe76a9bf5101e042ea5a03f480286e67f312f9f","2020-10-01":"736c10b63b00850c6dfe825c8adeb5733222c431666558fe92ba6da0382d9e6b","2021-10-01":"994d0a11ad180c266d39e6faacb00bad67705e7ad520f0674ba608f2bd4177d9"}
S=10**6; W=900*S; AGE=30*S
def get(folder,day):
 p=folder/f'{day}.csv.gz';tail='/bitstamp/quotes/'+day.replace('-','/')+'/BTCUSD.csv.gz'
 url='https://datasets.tardis.dev/v1'+tail
 if not p.exists():
  with urlopen(Request(url,headers={'User-Agent':'TRAME research public data'}),timeout=14) as r:
   z=urlparse(r.geturl());assert r.status==200 and z.scheme=='https' and (r.geturl()==url or (z.hostname=='s3.us-east-1.wasabisys.com' and z.path.endswith(tail)))
   b=r.read(12*1024*1024+1)
  assert len(b)<=12*1024*1024 and sha256(b).hexdigest()==PIN[day]
  p.write_bytes(b)
 else:assert sha256(p.read_bytes()).hexdigest()==PIN[day]
 return p
def read_quotes(p):
 with gzip.open(p,"rt") as f:
  x=list(csv.DictReader(f));arr=np.array([[float(z[k]) for k in ('local_timestamp','bid_price','ask_price','bid_amount','ask_amount')] for z in x])
 t=arr[:,0].astype('int64');assert np.all(np.diff(t)>=0)
 bid,ask,b,a=arr[:,1:].T;valid=(0<bid)&(bid<ask)&(b>0)&(a>0)
 mid=.5*(bid+ask);spread=(ask-bid)/np.maximum(mid,1e-10);imb=(b-a)/np.maximum(b+a,1e-10)
 return t,mid,spread,imb,valid
def feat(d,left,right):
 t,m,s,z,ok=d
 j=max(0,np.searchsorted(t,left)-1);k=np.searchsorted(t,right)
 tt=t[j:k]
 if len(tt)==0:return None
 nextt=np.r_[tt[1:],right];w=np.maximum(0,np.minimum(np.minimum(tt+AGE,nextt),right)-np.maximum(tt,left))*ok[j:k]
 if w.sum()<.9*(right-left):return None
 valid=np.flatnonzero(w);chosen=(tt>=left)&ok[j:k]
 if not chosen.any():return None
 assert np.max(tt)<right
 px=m[j:k];midret=np.log(px[valid[-1]]/px[valid[0]])*10000
 return [midret,float((s[j:k]@w)/w.sum()*10000),float(np.log1p(chosen.sum())),float(z[j:k]@w/w.sum()),float(z[j:k][chosen].mean())]
def main(folder):
 folder.mkdir(exist_ok=True)
 with ThreadPoolExecutor(max_workers=4) as ex: files=list(ex.map(lambda date:get(folder,date),sorted(PIN)))
 f=Path('input');assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
 d,ref=tr.hourly(Path('.'),54);tt,yy,p,q=[d[k] for k in ("t","y","prior","cut")]
 h,v=read('H1',f,tr.H1);i=np.searchsorted(h,tt)
 assert len(tt)==43800 and max(tt)<tr.END and np.array_equal(h[i],tt) and np.array_equal(h[i-1],tt-tr.H1) and np.array_equal(yy,v[i,3]>v[i-1,3])
 rows=[];missing=0
 for date,file in zip(sorted(PIN),files):
  a=int(datetime.fromisoformat(date).replace(tzinfo=timezone.utc).timestamp())
  z=read_quotes(file)
  for hour in range(4,24):
   origin=a+hour*3600;target=origin+3600
   ix=np.searchsorted(tt,target)
   if ix==len(tt) or tt[ix]!=target:missing+=1;continue
   zz=[]
   for lag in (300,10800):
    end=(origin-lag)*S;assert end<origin*S
    zz.append(feat(z,end-W,end))
   if any(x is None for x in zz):missing+=1;continue
   rows.append((ix,date,*zz))
 i=np.array([r[0] for r in rows]);days=np.array([r[1] for r in rows]);train=days<'2021';mon=~train;y=yy[i].astype(bool)
 assert len(rows)+missing==160 and len(set(days[train]))==len(set(days[mon]))==4
 assert tt[i[train]].max()<tt[i[mon]].min()-tr.H1 and y[mon].any() and not y[mon].all()
 fresh=np.asarray([r[2] for r in rows]);lag=np.asarray([r[3] for r in rows]);base=q[i]
 X={'price':fresh[:,:3],'cross':fresh[:,:4],'messages':fresh[:,[0,1,2,4]],'lag':lag[:,:4],'signal':fresh[:,3:4]}
 pp={'cut':base[mon].copy(),'fixed':np.clip(base[mon]+.05*fresh[mon,3],0,1)}
 for name,x in X.items():
  a=x[train];mu=a.mean(0);scale=np.maximum(a.std(0),.001)
  u=(a-mu)/scale;v=(x[mon]-mu)/scale
  coef=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[train]-base[train])/len(u))
  pp[name]=np.clip(base[mon]+.5*v@coef,0,1)
 pp0=p[i[mon]];actual=y[mon];ref_correct=(pp['cut']>pp0)==actual
 def score(correct,labels):
  return float(.5*(correct[labels].mean()+correct[~labels].mean())) if labels.any() and not labels.all() else None
 scores={}
 for name,v in pp.items():
  z=(v>pp0)==actual;full=(q>p)==yy
  full[i[mon]]=z
  res=dict(ba_matched=score(z,actual),ba_full=score(full,yy),corrected=int((z&~ref_correct).sum()),new_errors=int((~z&ref_correct).sum()),changes=int((z!=ref_correct).sum()))
  res["days"]={k:dict(n=int(ix.sum()),ba=score(z[ix],actual[ix])) for k in sorted(set(days[mon])) if (ix:=days[mon]==k).any()}
  scores[name]=res
 return dict(pins=PIN,cut_sha256=ref,h1_sha256=tr.SOURCE,missing=missing,train=int(train.sum()),test=int(mon.sum()),scores=scores)
if __name__=='__main__':print(json.dumps(main(Path(sys.argv[1])),indent=2,sort_keys=True,allow_nan=False))
