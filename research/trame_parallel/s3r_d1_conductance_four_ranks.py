"""D1-989: measure four-rank non-arithmetic conductance support."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="D1-989-conductance-four-ranks-pre"
W=16
C=24
def cuts(x,y):
    n,w=x.shape
    a=np.full(n,5);b=a.copy();h=np.zeros(n,int);r=h.copy()
    ag=np.zeros(n,bool);old=np.zeros(n,int);tie=old.copy();strict=old.copy()
    lut=np.array([0,12,6,4,3])
    for i in range(w):
        a=np.minimum(a,x[:,i]);b=np.minimum(b,y[:,i])
        h+=lut[x[:,i]]-lut[y[:,i]]
        r+=y[:,i]-x[:,i]
        q=np.sign(b-a)
        dis=ag&(q*h<0)
        old[dis&(old==0)]=i+1
        tie[dis&(r==0)&(tie==0)]=i+1
        strict[dis&(q*r>0)&(strict==0)]=i+1
        ag|=q*h>0
    return old,tie,strict
def rank(r):
    u,v,w=np.quantile(r[:,:C],[.25,.5,.75],axis=1)
    return 4-(r[:,C:]>u[:,None]).astype(np.int8)-(r[:,C:]>v[:,None]).astype(np.int8)-(r[:,C:]>w[:,None]).astype(np.int8)
def check():
    x=np.array([[1]+[3]*14])
    y=np.array([[2]*8+[4]*7])
    assert cuts(x,y)[2][0]==15
def audit():
    check()
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,_=tr.daily_record(root,38);mon=dt["t"];assert len(mon)==1826 and mon.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    days=ht[(ht%tr.DAY==0)&(ht<tr.END)]
    j=np.searchsorted(ht,days); g=j[:,None]-np.arange(23,-1,-1)
    keep=(g[:,0]>=0)&(ht[np.maximum(g,0)]==days[:,None]-tr.H1*np.arange(23,-1,-1)).all(1)
    g=g[keep]; ht=days[keep]
    hx=np.c_[hx[g[:,0],0],hx[g,1].max(1),hx[g,2].min(1),hx[g[:,-1],3],hx[g,4].sum(1)]
    ts=ht[ht>=stamp("2012-01-01")]
    assert np.isin(mon,ts).all()
    grid=ts[:,None]-2*tr.DAY-tr.DAY*np.arange(C+W-1,-1,-1)
    j=np.minimum(np.searchsorted(ht,grid),len(ht)-1)
    o,c,v=[hx[j,k] for k in (0,3,4)]
    ok=(ht[j]==grid).all(1)&(o>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    ok&=np.isfinite(o).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    r=np.where(v[ok]>0,np.log(c[ok]/o[ok]),0.)
    old,tie,strict=cuts(rank(v[ok]),rank(r))
    assert np.all((tie==0)|(tie>=12)) and np.all((strict==0)|(strict>=15))
    train=(ts[ok]>=stamp("2013-01-01"))&(ts[ok]<stamp("2017-01-01")-20*tr.DAY)
    held=np.isin(ts[ok],mon)
    def stat(z):
        return dict(origins=int(z.sum()),any_conductance=int(((old>0)&z).sum()),arithmetic_tie=int(((tie>0)&z).sum()),arithmetic_contradicts=int(((strict>0)&z).sum()))
    result=dict(protocol=PROTOCOL,source_sha256=tr.SOURCE,train=stat(train),monitor=stat(held),support_gate=40,recommend_fit=bool(((strict>0)&train).sum()>=40))
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":
    audit()
