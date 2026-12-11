import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.s3r_d1.lexicon_d1_129 import arms,record,read,files,H1,SOURCE,DAY
from research.token_grammar.wickchoir import summary
N=81
def t(s):return int(np.datetime64(s,"s").astype(int))
def counts(k,y):
 return np.bincount(k,minlength=N),np.bincount(k,weights=y,minlength=N)
def table(k,y,fit):
 rows=[counts(np.zeros(fit.sum(),int),y[fit])]
 return rows+[counts(x[fit],y[fit]) for x in k.T]
def loss(y,p):
 z=np.clip(p,1e-8,1-1e-8)
 return -(y*np.log2(z)+(1-y)*np.log2(1-z))
def fit_gate(k,y,tt,ok):
 wins=np.ones((4,N),bool);diag=[]
 for yr in (2015,2016):
  start,end=t(f"{yr}-01-01"),t(f"{yr+1}-01-01")
  fit=ok&(tt<start-20*DAY)
  suit=ok&(tt>=start)&(tt<end-20*DAY)
  assert fit.any() and suit.any() and tt[fit].max()<tt[suit].min()-20*DAY+1
  model=table(k,y,fit); trace=[]
  for d in range(1,5):
   kid=k[suit,d-1]
   parent=k[suit,d-2] if d>=2 else np.zeros(len(kid),int)
   n,u=model[d]; nn,uu=model[d-1]
   lp=loss(y[suit],(uu[parent]+1)/(nn[parent]+2))
   lc=loss(y[suit],(u[kid]+1)/(n[kid]+2))
   m=np.bincount(kid,minlength=N); benefit=np.bincount(kid,weights=lp-lc,minlength=N)
   good=(n>=12)&(m>=6)&(benefit>0)
   wins[d-1]&=good
   trace.append(dict(fit=int(fit.sum()),valid=int(suit.sum()),good=int(good.sum()),covered=int(m[good].sum())))
  diag.append(trace)
 return wins,diag
def pick(pred,keys,model,root,depth_max=4,gates=None):
 out=pred.copy();depth=np.zeros(len(pred),int);live=np.ones(len(pred),bool)
 for d in range(1,depth_max+1):
  kid=keys[:,d-1];n,u=model[d]
  good=(n[kid]>=12)&live
  if gates is not None:
   good &= gates[d-1,kid];live=good
  out[good]=np.clip(pred[good]+.5*((u[kid[good]]+1)/(n[kid[good]]+2)-root),0,1)
  depth[good]=d
 return out,depth
def run(out):
 root=Path(".");f=root/"input"
 assert sha256(files(f,"H1")[0].read_bytes()).hexdigest()==SOURCE
 ts,p,_=read("H1",f); stored,ih=record(root,38)
 when,y,prior,base=[stored[k] for k in ("t","y","prior","additive")]
 assert len(when)==1826 and when.max()<t("2022-01-01")
 src=ts+H1; h1=H1
 def from_price(days):
  index=np.minimum(np.searchsorted(src,days),len(src)-1);ix0=np.minimum(np.searchsorted(src,days-DAY),len(src)-1)
  valid=(src[index]==days)&(src[ix0]==days-DAY)
  return p[index]>p[ix0],valid
 cy,cyok=from_price(when)
 assert cyok.all() and np.array_equal(cy,y)
 train=np.arange(t("2012-01-01"),t("2017-01-01")-20*DAY,DAY)
 tx,complete=arms(train-DAY,src,p); y0,full=from_price(train)
 key=tx["lexicon"];ok=complete&full; model=table(key,y0,ok)
 assert train.max()<when.min()-20*DAY and ok.sum()>1000
 z,gdiag=fit_gate(key,y0,train,ok)
 b=base.copy(); preds={"base":b}; used={}; txv,valid=arms(when-DAY,src,p)
 baseline=(int(y0[ok].sum())+1)/(int(ok.sum())+2)
 placebo=np.zeros_like(z)
 for d in range(4):
  cnt,_=model[d+1]
  pos=np.flatnonzero(z[d]);pool=set(np.flatnonzero((cnt>=12)&(~z[d])).tolist())
  for i in pos:
   if not pool:break
   j=min(pool,key=lambda k:(abs(int(cnt[k])-int(cnt[i])),(k*19)%83,k))
   placebo[d,j]=True;pool.remove(j)
 for k,maxd,gate in (("cross",4,z),("one",1,None),("freq",4,None),("placebo",4,placebo)):
  preds[k]=b.copy();p,d=pick(b[valid],txv["lexicon"][valid],model,baseline,maxd,gate)
  preds[k][valid]=p;used[k]=np.bincount(d,minlength=5).tolist()
 freq=pick(b[valid],txv["lexicon"][valid],model,baseline,4,None)[0]
 yflip=~y
 z2,_=fit_gate(key,y0,train,ok)
 np.testing.assert_equal(z,z2)
 np.testing.assert_equal(preds["freq"][valid],freq)
 j=dict(protocol="VALID-lexicon-prune-20261211-pre",hash=SOURCE,baseline_hash=ih,train=int(ok.sum()),n=int(len(when)),eligible=int(valid.sum()),gate=z.sum(1).tolist(),placebo=placebo.sum(1).tolist(),diagnostics=gdiag,depth=used,log_loss={k:float(loss(y,v).mean()) for k,v in preds.items()},pooled=summary(when,y,prior,preds))
 out.mkdir(parents=True,exist_ok=True)
 (out/"metrics.json").write_text(json.dumps(j,sort_keys=True,indent=2))
if __name__=="__main__":run(Path(sys.argv[1]))
