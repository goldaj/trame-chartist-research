from hashlib import sha256
from pathlib import Path
import json,sys
import numpy as np
from research.token_grammar.release_order_running_balance_d1_1161 import make,check,tr,read,gather,fit,summary
from research.token_grammar import release_order_running_balance_d1_1161 as d1
from research.token_grammar.release_order_running_balance_d1_1161 import C,W,letters,cuts


PINS={"Bitfinex-raw":"584fa772a8ed417663bc89534d906697e85ee58e0cc421e6d3da05fdf1373ec7","Bitfinex-daily":"fdd7c0eea7ee5c018446cbf954f9c0864ec42d71de47f196cd1bc8248a44300e"}
def native():
    root=Path("bitfinex_d1_nominal_pre2022")
    raw=(root/"response.json").read_bytes(); data=(root/"daily.json").read_bytes()
    assert sha256(raw).hexdigest()==PINS["Bitfinex-raw"] and sha256(data).hexdigest()==PINS["Bitfinex-daily"]
    a=np.array(json.loads(data)); opened=a[:,0].astype(int)
    assert len(a)==764 and (np.diff(opened)==tr.DAY).all() and (opened%tr.DAY==0).all() and (opened<tr.END).all()
    # Provider keys day open in UTC; reference H1 aggregation keys day close.
    end=opened+tr.DAY; k=end<tr.END
    rows=a[:,[3,2,1,4,5]]
    assert np.isfinite(rows).all() and (rows[:,1]>=rows[:,0]).all() and (rows[:,0]>=rows[:,2]).all()
    return end[k],rows[k]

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
    assert common.sum()==730 and not bool(common[np.searchsorted(t,stamp('2020-01-01'))])
    st,bi=route[common],vm[common]
    Z=v["best_only"][common];Q=q[common];s=bs[common];b=dec(Z)
    def use(mask,correction):
        r=Q.copy();r[mask]=np.clip(Q[mask]+.5*correction[mask],0,1);return r
    arms={"base":Q,"stamp":use(st,s),"cross":use(bi,b),"bitfinex_on_stamp_mask":use(st,b),"stamp_on_bitfinex_mask":use(bi,s),
          "both_bitfinex":use(bi&st,b),"only_bitfinex":use(bi&~st,b),"only_stamp":use(st&~bi,s)}
    flags=x["front"][ii[common],-4]!=v["front"][common,-4]
    tt=t[common]
    bv,bt_good=gather(bt,np.log(bx[:,3]),tt,tr.DAY,1)
    assert bt_good.all()
    yb=bv[:,-1]>bv[:,0]
    ys=y[common].astype(bool)
    report=summary(tt,ys,p[common],arms)
    own=summary(tt,yb,p[common],arms)
    close_bs=old[ii[common]]
    delta_bs=np.diff(close_bs,axis=1)[:,0]
    delta_bf=np.diff(bv,axis=1)[:,0]
    different=yb!=ys
    agreement=dict(n=int(len(tt)),different=int(different.sum()),different_10bp_on_either=int((different&(np.minimum(abs(delta_bf),abs(delta_bs))<=.001)).sum()),different_25bp_on_either=int((different&(np.minimum(abs(delta_bf),abs(delta_bs))<=.0025)).sum()),different_25bp_on_both=int((different&(np.maximum(abs(delta_bf),abs(delta_bs))<=.0025)).sum()))
    counts_by_class={}
    yv=y[common].astype(bool)
    for name,pred in arms.items():
        fixed=(pred>p[common]);orig=Q>p[common]
        win=(fixed==yv)&(orig!=yv);lose=(fixed!=yv)&(orig==yv)
        counts_by_class[name]=dict(corrected=int(win.sum()),new_errors=int(lose.sum()),corrected_by_class=[int((win&(yv==k)).sum()) for k in (0,1)],lost_by_class=[int((lose&(yv==k)).sum()) for k in (0,1)])
    assert all(v["corrected"]+v["new_errors"]==report["scores"][k]["changed_vs_reference"] for k,v in counts_by_class.items())
    counts=dict(stamp=int(st.sum()),bitfinex=int(bi.sum()),both=int((st&bi).sum()),stamp_only=int((st&~bi).sum()),bitfinex_only=int((bi&~st).sum()),different_frontiers=int(flags.sum()),
                both_different_length=int((flags&bi&st).sum()))
    result=dict(common=int(common.sum()),pins=PINS,scale_mask_changes=scale_mask_changes,scale_field_changes=scale_field_changes,bitstamp_full_replay=raw,weights_sha256=sha256(np.r_[mu,sd,f].tobytes()).hexdigest(),
        source_sha256=sha256(Path(d1.__file__).read_bytes()).hexdigest(),reference_sha=base,counts=counts,pooled=report,bitfinex_labels=own,label_agreement=agreement,class_counts=np.bincount(yv.astype(int)).tolist(),changes_by_arm=counts_by_class)
    assert result["weights_sha256"]=="85de87acedaef0b51a8c24137d36463a44ca88e202659a6b55fde8a065790e36"
    out.mkdir(exist_ok=True,parents=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
if __name__=="__main__":
    run(Path(sys.argv[1]))
