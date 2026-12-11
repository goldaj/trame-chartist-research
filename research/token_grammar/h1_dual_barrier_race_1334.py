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
def fixture():
  x=np.array([[2,-2,-2,2],[-2,2,2,-2], [2,3,4,5]])
  y,z=trans(x,1)
  assert np.array_equal(z[0,:3],z[1,:3]) and z[0,3]!=z[1,3]
  assert not y[-1].any() and z[-1,2]==1
  changed=x.copy();changed[:,2:]*=-7
  assert np.array_equal(trans(changed,1)[0][:,:2],y[:,:2])
def main():
  fixture();root=Path(".");f=root/"input"
  assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
  d,pin=tr.hourly(root,54);t,y,p,q=[d[k] for k in ("t","y","prior","cut")]
  assert len(t)==43800 and max(t)<tr.END
  ht,hx=read("H1",f,tr.H1);i=np.searchsorted(ht,t)
  assert np.array_equal(ht[i],t) and np.array_equal(ht[i-1],t-tr.H1) and np.array_equal(y,hx[i,3]>hx[i-1,3])
  end=t-2*tr.H1;r,ok=tr.take(ht,hx[:,3],end,tr.H1,18)
  b=np.maximum(np.median(abs(r[:,:6]),axis=1)*2,.0001)
  a=r[:,6:];lev=a.cumsum(1);ev,vals=trans(lev,b);_,rev=trans(a[:,::-1].cumsum(1),b)
  base=np.c_[lev.max(1)/b,lev.min(1)/b,lev[:,-1]/b,np.log(b)]
  X={"price":base,"hist":np.c_[base,vals[:,:3]],"cross":np.c_[base,vals],"reversed":np.c_[base,rev]}
  pp={k:q.copy() for k in ('base',*X)};adjust=np.zeros(len(t),bool)
  for m in np.unique(tr.month(t)):
    a=int(m.astype('datetime64[s]').astype(int));train=ok&(t<a-20*tr.H1);test=ok&(tr.month(t)==m)
    if train.sum()<720 or not test.any():continue
    assert t[train].max()<min(t[test])-tr.H1
    adjust|=test
    for k,data in X.items():pp[k][test]=tr.fit(data,q,y,train,test)
  z=dict(upstream_sha256=pin,input_sha256=tr.SOURCE,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),usable=int(ok.sum()),adjustable=int(adjust.sum()),has_reply=int((ev[ok]!=0).any(1).sum()),two_replies=int(((ev[ok]!=0).sum(1)>=2).sum()),pooled=summary(t,y,p,pp))
  print(json.dumps(z,indent=2,sort_keys=True,allow_nan=False))
if __name__=="__main__":main()
