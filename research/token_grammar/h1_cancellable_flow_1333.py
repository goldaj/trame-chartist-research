from research.trame_parallel.gram_persistence_cancel_order import parse
from pathlib import Path
import numpy as np,json,sys
from hashlib import sha256
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.trame_parallel.gram_h1_origin_timestamp_guard import clock,audit,check
from research.trame_parallel.world_perp_spot_minute_same_cutoff import load,MONTHS
def run():
  check()
  root=Path('.');f=root/'input'
  assert sha256(tr.files(f,'H1')[0].read_bytes()).hexdigest()==tr.SOURCE
  pins=tr.validate_minute_sources(f,root/'input-manifest.json')
  d,proof=tr.hourly(root,54)
  t,y,p,q=[d[k] for k in ('t','y','prior','cut')]
  ht,hx=read('H1',f,tr.H1);i=np.searchsorted(ht,t)
  assert np.array_equal(ht[i],t) and np.array_equal(ht[i-1],t-tr.H1) and np.array_equal(y,hx[i,3]>hx[i-1,3])
  assert max(t)<tr.END
  m=(t-tr.H1).astype('datetime64[s]').astype('datetime64[M]')
  take=np.isin(m,np.array(MONTHS,dtype='datetime64[M]'))
  t,y,p,q,m=(a[take] for a in (t,y,p,q,m))
  mt,mx=read('M1',f,60);zips={};sources=[]
  for folder in ('binance_minute_5','perp_minute_nov'):
    tmp=[load(Path(folder),mo) for mo in MONTHS]
    zips[folder]=dict(zip(MONTHS,[r[0] for r in tmp]))
    sources.append([np.concatenate([r[1][k] for r in tmp]) for k in range(3)])
  # Full spot kline fields are required for matched price/range/transaction controls.
  import csv,zipfile
  rows=[]
  for mo in MONTHS:
    with zipfile.ZipFile(Path('binance_minute_5')/f'BTCUSDT-1m-{mo}.zip') as z:
      rows.extend(csv.reader(z.read(z.namelist()[0]).decode().splitlines()))
  g=np.asarray(rows,float); g=g[np.isin(g[:,0].astype('int64'),sources[0][0])]
  assert np.array_equal(g[:,0],sources[0][0])
  ok=np.ones(len(t),bool);models={}
  for tag,delay in [('fresh',300),('old',10800)]:
    _,want=clock(t,step=60,n=15,publication_guard=delay); audit(t,want,delay)
    close=want[:,1:]; start=(close-60)*1000
    flows=[]
    for a,v,b in sources:
      i=np.minimum(np.searchsorted(a,start),len(a)-1);s=v[i].sum(1)
      ok&=(a[i]==start).all(1)&(s>0)
      vv=v[i].reshape(-1,5,3).sum(2);bb=b[i].reshape(-1,5,3).sum(2)
      flows.append(2*bb/np.maximum(vv,1e-20)-1)
    i=np.minimum(np.searchsorted(mt,close),len(mt)-1);j=np.minimum(np.searchsorted(sources[0][0],start),len(g)-1)
    h=mx[i];z=g[j]; ok&=(mt[i]==close).all(1)&(h[:,:,4].sum(1)>0)
    x=np.c_[np.log(z[:,-1,4]/z[:,0,1]),np.log(h[:,-1,3]/h[:,0,0]),np.log(z[:,:,2].max(1)/z[:,:,3].min(1)),np.log1p(z[:,:,5].sum(1)),np.log1p(z[:,:,8].sum(1))]
    a,b=flows
    s=((a>.05)&(b<-.05)).astype(int)-((a<-.05)&(b>.05)).astype(int)
    hist=np.c_[(s==1).sum(1),(s==-1).sum(1)]
    fwd=np.asarray([parse(row) for row in s]);rev=np.asarray([parse(row[::-1]) for row in s])
    def counts(v):return np.c_[(v==1).sum(1),(v==-1).sum(1)]
    models.update({tag+'_price':x,tag+'_hist':np.c_[x,hist],tag+'_forward':np.c_[x,hist,counts(fwd)],tag+'_reversed':np.c_[x,hist,counts(rev)]})
  trn=ok&(m==np.datetime64(MONTHS[0])); obs=ok&~trn
  assert min(trn.sum(),obs.sum())>650
  yy=y[obs].astype(bool);cut=q[obs]>p[obs]
  ba=lambda pred,lab: .5*((pred[lab]).mean()+(~pred[~lab]).mean())
  weeks=(t[obs]-tr.H1)//(86400*7);groups=[np.flatnonzero(weeks==w) for w in np.unique(weeks)]
  rng=np.random.default_rng(1332); draws=[np.concatenate([groups[j] for j in rr]) for rr in rng.integers(len(groups),size=(1000,len(groups)))]
  base=ba(cut,yy)
  scores={'cut':float(base)}
  for k,x in models.items():
    u=x[trn];mu=u.mean(0);sd=np.maximum(u.std(0),.001)
    u=np.clip((u-mu)/sd,-6,6);v=np.clip((x[obs]-mu)/sd,-6,6)
    c=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(y[trn]-q[trn])/len(u))
    pred=np.clip(q[obs]+.5*v@c,0,1)>p[obs]
    scores[k]=dict(ba=float(ba(pred,yy)),changes=int((pred!=cut).sum()),ci95=(np.quantile([ba(pred[j],yy[j])-ba(cut[j],yy[j]) for j in draws if yy[j].any() and not yy[j].all()],[.025,.975])).tolist())
  return dict(reference_sha256=proof,h1_pin=tr.SOURCE,m1_pins=pins,archives=zips,train=int(trn.sum()),monitor=int(obs.sum()),week_blocks=len(groups),scores=scores)
if __name__=='__main__':print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))

