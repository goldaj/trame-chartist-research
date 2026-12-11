"""Paired source eligibility at exact BTC label origins; no fitting."""
import json,sys,numpy as np
from pathlib import Path
from hashlib import sha256
from research.trame_parallel.valid_d1_nominal_bitfinex import native,tr,read,gather,summary
from research.trame_parallel.valid_d1_bitfinex_matched_train import train_source,d
from research.trame_parallel.gram_paired_asset_causal_token import align,pack,fixture
PINS={"train":["ebe027d6c5cda73dddc33a1dbd68e07c8a4af8c6405922c09730afd859fc8973","dc620397413dda21990da4567a0573a0822d76ae357da25b620494daf7de7039"],"monitor":["9be7c2811c7b41b393b1ff6228252d7727a596aade6204f9eb60287e5ad479f3","17da5431d219fc92a724785ec417b64255ec8dfa5cb07f3f121f805bcaff94bb"]}
def eth_source(period):
    root=Path("bitfinex_eth_d1_pre2022")/period
    raw=(root/"response.json").read_bytes()
    dat=(root/"daily.json").read_bytes()
    assert [sha256(raw).hexdigest(),sha256(dat).hexdigest()]==PINS[period]
    a=np.asarray(json.loads(dat));t=a[:,0].astype(int)+tr.DAY
    assert (t%tr.DAY==0).all() and (np.diff(t)>0).all() and (a[:,4]>0).all()
    return t,a[:,4]
def matrices():
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    ht,hx=read("H1",f,tr.H1);ts=ht[(ht>=d("2012-01-01"))&(ht%tr.DAY==0)]
    hist,valid=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yhist=hist[:,-1]>hist[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yhist[ii],y) and t.max()<tr.END
    ut,uv=train_source();vt,vv=native();bt=np.r_[ut,vt];bx=np.r_[uv[:,3],vv[:,3]]
    et,ev=eth_source("train");ft,fv=eth_source("monitor")
    et=np.r_[et,ft];ex=np.r_[ev,fv];k=et<tr.END;et=et[k];ex=ex[k]
    assert (np.diff(bt)>0).all() and (np.diff(et)>0).all()
    a,aa=align(bt,bx,ts-3*tr.DAY,tr.DAY)
    b,bb=align(et,ex,ts-3*tr.DAY,tr.DAY)
    c,cc=align(et,ex,ts-4*tr.DAY,tr.DAY)
    common=aa&bb&cc&valid
    f,v,h=pack(a,b);g,w,z=pack(a,c)
    train=(ts>=d("2013-01-01"))&(ts<d("2017-01-01")-20*tr.DAY)&common&v&w
    mon=(t>=d("2020-01-01"))&(common&v&w)[ii]
    spans={}
    for name,m in [("train",(ts>=d("2013-01-01"))&(ts<d("2017-01-01")-20*tr.DAY)),("monitor",np.isin(ts,t[t>=d("2020-01-01")]))]:
        spans[name]={k:int((m&n).sum()) for k,n in dict(BTC=aa,ETH=bb,grid=aa&bb,lag_grid=aa&bb&cc,eligible=common&v&w,closures=common&v&w&h).items()}
    assert train.sum()==spans["train"]["eligible"] and mon.sum()==spans["monitor"]["eligible"]
    return dict(train=train,mon=mon,ii=ii,features=f,lag=g,clos=h,t=t,y=y,p=p,q=q,yy=yhist,base=base,spans=spans)
def main():
    fx=fixture();m=matrices()
    j=dict(spans=m["spans"],source_pins=PINS,reference_sha256=m["base"],fixture=fx,fit=False)
    print(json.dumps(j,sort_keys=True,indent=2))
if __name__=="__main__":main()
