from hashlib import sha256
from pathlib import Path
import json,sys
import numpy as np
from research.token_grammar.release_order_running_balance_d1_1161 import make,check,tr,read,gather,fit,summary
from research.token_grammar import release_order_running_balance_d1_1161 as d1
from research.token_grammar.release_order_running_balance_d1_1161 import C,W,letters,cuts


PINS={"2019":"03e330eda8b8dbf4062faac4474ba2d959df7a59f4cae62664ab00fbe146ff9d","2020":"400ff6c4896af6a91b3e32e66a9a8754423d55ee62df29acd790f774388cdb2f","2021":"1610dc2787d8859398e6e99e2f7f2f0c59f4f9ff1cd380d2c220079efb0070be"}

def native():
    all_={}
    for year,digest in PINS.items():
        p=Path("euroview_sources")/f"btceur-ohlc-{year}.json"
        data=p.read_bytes()
        assert sha256(data).hexdigest()==digest
        meta=json.loads(data)["data"]
        assert meta.get("market",meta.get("pair"))=="BTC/EUR"
        for row in meta["ohlc"]:
            t=int(row["timestamp"])
            assert int(year)==int(str(np.datetime64(t,"s"))[:4]) and t%tr.DAY==0 and t<tr.END
            a=np.array([float(row[x]) for x in ("open","high","low","close","volume")])
            o,hi,l,c,v=a
            assert np.isfinite(a).all() and 0<l<=min(o,c)<=max(o,c)<=hi and v>0
            assert t+tr.DAY not in all_
            all_[t+tr.DAY]=a
    t=np.array(sorted(all_))
    return t,np.array([all_[x] for x in t])

def make_daily(t,rows,end):
    grid=end[:,None]-tr.DAY*np.arange(C+W,-1,-1)
    j=np.minimum(np.searchsorted(t,grid),len(t)-1)
    o,h,l,c,v=[rows[j,k] for k in range(5)]
    valid=(t[j]==grid).all(1)&(o>0).all(1)&(l>0).all(1)&(c>0).all(1)&(v>=0).all(1)
    valid&=np.isfinite(o).all(1)&np.isfinite(h).all(1)&np.isfinite(l).all(1)&np.isfinite(c).all(1)&np.isfinite(v).all(1)
    o,h,l,c,v=[z[valid] for z in (o,h,l,c,v)]
    log=np.log(c)
    span=h-l;u=(h-np.maximum(o,c))-(np.minimum(o,c)-l)
    diff=np.diff(log,axis=1)
    wk=np.divide(u,span,out=np.zeros_like(u),where=span>0)
    a=letters(diff);b=letters(wk[:,1:]);d=letters(wk[:,:-1])
    v=letters(np.diff(np.log1p(v),axis=1))
    mark=lambda x,y: 2*(x>=2)+((y==0)|(y==3))
    u=mark(a,b);k,m,g,r=cuts(u)
    context=np.c_[np.ones(len(a)),*[np.mean(z==j,1) for z in (a,b) for j in range(4)]]
    out={};zero=np.zeros(len(k),int)
    def token(t,p,m,r):return np.c_[t/W,p/W,m/W,r/W]
    for name,val in dict(front=token(k,m,g,r),masked=token(k,m,zero,r),best_only=token(*cuts(u,"nominal")),middle=token(*cuts(u,"robust")),scalar=token(*cuts(u,"balance")),lag=token(*cuts(mark(a,d))),wick=token(*cuts(mark(a,v))),duration=token(k,zero,zero,zero),histogram=token(zero,zero,zero,zero),reversed=token(*cuts(u,"reverse"))).items():
        z=np.zeros((len(end),context.shape[1]+4));z[valid]=np.c_[context,val];out[name]=z
    return out,valid,out["front"][:,-4]>0


def run(out):
    check();root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    x,xv,xm=make(ht,hx,ts-3*tr.DAY)
    X=x["best_only"]
    train=(ts>=stamp("2013-01-01"))&(ts<stamp("2017-01-01")-20*tr.DAY)&oo&xv&xm
    assert train.sum()==348
    a=X[train];mu=a.mean(0);sd=np.maximum(1.,a.std(0));u=(a-mu)/sd
    f=np.linalg.solve(u.T@u/len(u)+.1*np.eye(u.shape[1]),u.T@(yy[train]-yy[train].mean())/len(u))
    dec=lambda z:((z-mu)/sd)@f
    bs=dec(X[ii]); np.testing.assert_array_equal(bs,fit(X,yy,train,ii))
    route=xm[ii]&xv[ii]&oo[ii]
    pred_stamp=q.copy();pred_stamp[route]=np.clip(q[route]+.5*bs[route],0,1)
    replay=summary(t,y,p,{"base":q,"cross":pred_stamp})
    raw=replay["scores"]["cross"]["ba"]
    assert abs(raw-.55639)<.00001
    bt,bx=native()
    v,vok,vm=make_daily(bt,bx,t-3*tr.DAY)
    scaled=bx.copy();scaled[:,:4]*=2
    w,wok,wm=make_daily(bt,scaled,t-3*tr.DAY)
    assert np.array_equal(vok,wok)
    scale_mask_changes=int((vm!=wm).sum())
    scale_field_changes=int((v["best_only"]!=w["best_only"]).any(1).sum())
    common=xv[ii]&vok&oo[ii]&(t>=stamp("2020-01-01"))
    assert 500<common.sum()<=731
    st,bi=route[common],vm[common]
    Z=v["best_only"][common];Q=q[common];s=bs[common];b=dec(Z)
    def use(mask,correction):
        r=Q.copy();r[mask]=np.clip(Q[mask]+.5*correction[mask],0,1);return r
    arms={"base":Q,"stamp":use(st,s),"cross":use(bi,b),"eur_on_stamp_mask":use(st,b),"stamp_on_eur_mask":use(bi,s),
          "both_eur":use(bi&st,b),"only_eur":use(bi&~st,b),"only_stamp":use(st&~bi,s)}
    flags=x["front"][ii[common],-4]!=v["front"][common,-4]
    report=summary(t[common],y[common],p[common],arms)
    counts=dict(stamp=int(st.sum()),eur=int(bi.sum()),both=int((st&bi).sum()),stamp_only=int((st&~bi).sum()),eur_only=int((bi&~st).sum()),different_frontiers=int(flags.sum()),
                both_different_length=int((flags&bi&st).sum()))
    result=dict(common=int(common.sum()),pins=PINS,scale_mask_changes=scale_mask_changes,scale_field_changes=scale_field_changes,bitstamp_full_replay=raw,weights_sha256=sha256(np.r_[mu,sd,f].tobytes()).hexdigest(),
        source_sha256=sha256(Path(d1.__file__).read_bytes()).hexdigest(),reference_sha=base,counts=counts,pooled=report)
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
