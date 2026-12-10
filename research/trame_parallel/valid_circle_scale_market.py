"""Measure geometry consensus without touching forecasting labels."""
from hashlib import sha256
from pathlib import Path
import json
from collections import Counter
import numpy as np
from research.token_grammar import circlepivot_h1_987 as h,circlepivot_d1_899 as d

def detect(p):
    prior=np.ones(len(p),dtype=int);history=[]
    for k in range(1,p.shape[1]):
        z,_=h.geometry(p[:,:k+1])
        history.append((prior==3)&(z==2));prior=z
    return np.column_stack(history)

def audit(x,y):
    p=np.stack((x,y),axis=2).astype(np.int16).cumsum(1,dtype=np.int16)
    p=np.concatenate([np.zeros((len(p),1,2),dtype=np.int16),p],axis=1)
    a,b,c=(detect(p*scale) for scale in ((1,1),(2,1),(1,2)))
    np.testing.assert_array_equal(a[:128],detect(p[:128]*2))
    t=np.stack([q.argmax(1)+1 for q in (a,b,c)],axis=1)
    have=np.column_stack([q.any(1) for q in (a,b,c)]);t*=have
    j=(a&b&c).any(1); same=have.all(1)&(t[:,0]==t[:,1])&(t[:,0]==t[:,2])
    assert (j|~same).all()
    return dict(n=len(x),equal_axis=int(have[:,0].sum()),heavy_price=int(have[:,1].sum()),heavy_volume=int(have[:,2].sum()),
        all_sometime=int(have.all(1).sum()),first_agree=int(same.sum()),ever_simultaneous=int(j.sum()),
        count_x_y_change=int((t[:,1]!=t[:,2]).sum()))
def market(model,t,rows,end):
    grid=end[:,None]-h.tr.H1*np.arange(model.W+1,-1,-1)
    ix=np.minimum(np.searchsorted(t,grid),len(t)-1);p=rows[ix,:5]
    ok=(t[ix]==grid).all(1)&np.isfinite(p).all((1,2))&(p[:,:,:4]>0).all((1,2))&(p[:,:,4]>=0).all(1)
    assert ok.all()
    body=(np.log(p[:,:,3])-np.log(p[:,:,0]))[:,2:]
    v=p[:,:,4];big=np.maximum(v[:,:-1],v[:,1:]);dv=np.divide(np.diff(v,axis=1),big,out=np.zeros_like(big),where=big>0)
    x=h.discretize(body,.0015);y=h.discretize(dv[:,1:],.05)
    z=Counter()
    for k in range(0,len(x),4096):z.update(audit(x[k:k+4096],y[k:k+4096]))
    return dict(z)
def run():
    t0=Path(".");f=t0/"input";tr=h.tr
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    ht,hx=h.read("H1",f,tr.H1);a,_=tr.hourly(t0,54);b,_=tr.daily_record(t0,38)
    assert a["t"].max()<tr.END and b["t"].max()<tr.END
    d.check_midnight(1577836800)
    x=market(h,ht,hx,a["t"]-3*tr.H1);y=market(d,ht,hx,b["t"]-2*tr.DAY)
    assert (x["equal_axis"],y["equal_axis"])==(13203,1236)
    return dict(h1=x,d1=y,source=tr.SOURCE)
if __name__=="__main__":print(json.dumps(run(),sort_keys=True,indent=2))
