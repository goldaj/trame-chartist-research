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
def run():
 root=Path("input");ts,p,_=read("H1",root); assert sha256(files(root,"H1")[0].read_bytes()).hexdigest()==SOURCE
 src=ts+H1
 train=np.arange(t("2012-01-01"),t("2017-01-01")-20*DAY,DAY)
 tx,complete=arms(train-DAY,src,p)
 ix=np.searchsorted(src,train); i0=np.searchsorted(src,train-DAY)
 y0=p[ix]>p[i0]; ok=complete&(src[ix]==train)&(src[i0]==train-DAY)
 key=tx["lexicon"];z,_=fit_gate(key,y0,train,ok); result=[]
 for yr in (2015,2016):
  start,end=t(f"{yr}-01-01"),t(f"{yr+1}-01-01")
  fit=ok&(train<start-20*DAY); suit=ok&(train>=start)&(train<end-20*DAY)
  m=table(key,y0,fit); rows=[]
  for d in range(2,5):
   kid=key[suit,d-1]; par=key[suit,0]
   n,u=m[d]; pn,pu=m[1]; nn,uu=m[0]
   pchild=(u[kid]+1)/(n[kid]+2); ppar=(pu[par]+1)/(pn[par]+2); proot=(uu[0]+1)/(nn[0]+2)
   flag=z[d-1,kid]&(~z[0,par])
   a=loss(y0[suit],ppar)-loss(y0[suit],pchild)
   b=loss(y0[suit],np.full(len(kid),proot))-loss(y0[suit],ppar)
   rows.append(dict(depth=d,cases=int(flag.sum()),released_children=int(len(set(kid[flag]))),against_parent_direction=int(((pchild-proot)*(ppar-proot)<0)[flag].sum()),parent_vs_root_bits=float(b[flag].sum()),child_vs_parent_bits=float(a[flag].sum()),child_vs_root_bits=float((a+b)[flag].sum())))
  result.append(dict(fold=yr,fit=int(fit.sum()),assess=int(suit.sum()),depths=rows))
 print(json.dumps(dict(pre_2017=True,selection_reused=True,gates=z.sum(axis=1).tolist(),blocks=result),sort_keys=True))
if __name__=="__main__":run()
