import json
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
def trans(level,b):
  cur=np.zeros(len(level),dtype=int);prev=cur.copy();last=cur.copy();pos=cur.copy();neg=cur.copy();events=[]
  for a in level.T:
    close=(cur!=0)&(a*cur<=0)
    z=np.where(close,cur,0);events.append(z)
    pos+=z>0; neg+=z<0
    prev=np.where(close,last,prev);last=np.where(close,z,last)
    cur=np.where(close,0,np.where(cur!=0,cur,np.where(abs(a)>=b,np.sign(a),0))).astype(int)
  return np.stack(events,1),np.c_[pos,neg,cur,last,prev*last]
def pair(e,g,delay):
  codes=np.zeros((len(e),5))
  previous=np.full(len(e),-1)
  used=np.full(len(e),-1)
  last=np.zeros(len(e),int)
  gg=np.zeros_like(e)
  if delay:gg[:,5::3]=g[:,:-1]
  else:gg[:,2::3]=g
  for k in range(e.shape[1]):
    live=e[:,k]!=0
    previous=np.where(live,k,previous);last=np.where(live,e[:,k],last)
    good=(gg[:,k]!=0)&(previous>used)
    codes[:,0]+=good
    codes[:,1]+=good*(gg[:,k]==last)
    codes[:,2]+=good*(gg[:,k]!=last)
    codes[:,3]+=good*(k-previous)
    codes[:,4]+=(gg[:,k]!=0)&~good
    used=np.where(good,previous,used)
  return codes
def fixture():
  e=np.array([[0,1,0,0,0,0,0,0,-1,0,0,0]])
  g=np.array([[1,-1,1,-1]])
  a,b=pair(e,g,False),pair(e,g,True)
  assert a[0,0]==2 and a[0,4]==2
  assert b[0,0]==2 and b[0,4]==1 and not np.array_equal(a,b)
  z=e.copy();z[0,3:]=0
  assert np.array_equal(pair(e,g*[[1,0,0,0]],False),pair(z,g*[[1,0,0,0]],False))
def main():
  fixture();root=Path(".");f=root/"input"
  assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
  d,pin=tr.hourly(root,54);t,y,p,q=[d[k] for k in ("t","y","prior","cut")]
  assert len(t)==43800 and max(t)<tr.END
  ht,hx=read("H1",f,tr.H1);i=np.searchsorted(ht,t)
  assert np.array_equal(ht[i],t) and np.array_equal(ht[i-1],t-tr.H1) and np.array_equal(y,hx[i,3]>hx[i-1,3])
  end=t-2*tr.H1;r,ok=tr.take(ht,hx[:,3],end,tr.H1,24)
  rr=r.reshape(-1,8,3).sum(2)
  b1=np.maximum(np.median(abs(r[:,:12]),axis=1)*2,.0001)
  b3=np.maximum(np.median(abs(rr[:,:4]),axis=1)*2,.0001)
  ev,x=trans(r[:,12:].cumsum(1),b1)
  cv,y3=trans(rr[:,4:].cumsum(1),b3)
  a=pair(ev,cv,False);w=pair(ev,cv,True)
  base=np.c_[x,y3]
  X={"hist":base,"cross":np.c_[base,a],"delayed":np.c_[base,w]}
  pp={k:q.copy() for k in ('base',*X)};adjust=np.zeros(len(t),bool)
  for m in np.unique(tr.month(t)):
    start=int(m.astype('datetime64[s]').astype(int));train=ok&(t<start-20*tr.H1);test=ok&(tr.month(t)==m)
    if train.sum()<720 or not test.any():continue
    assert t[train].max()<min(t[test])-tr.H1
    adjust|=test
    for k,data in X.items():pp[k][test]=tr.fit(data,q,y,train,test)
  z=dict(upstream_sha256=pin,input_sha256=tr.SOURCE,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),usable=int(ok.sum()),adjustable=int(adjust.sum()),has_reply=int((ev[ok]!=0).any(1).sum()),matched=int((a[ok,0]>0).sum()),matched_delayed=int((w[ok,0]>0).sum()),different=int((a[ok]!=w[ok]).any(1).sum()),pooled=summary(t,y,p,pp))
  print(json.dumps(z,indent=2,sort_keys=True,allow_nan=False))
if __name__=="__main__":main()

