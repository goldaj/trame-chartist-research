"""H1-1257 causal recent regime router learned from earlier market blocks."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1257-m1-fixed-train-router-pre"
def calc(x,h,K=60):
    d=x.reshape(-1,3,K);w=h.reshape(-1,3,K)
    D=d.sum(axis=2);H=w.sum(axis=2);ab=np.abs(d).sum(axis=2).cumsum(axis=1)
    within=(w*(2*np.cumsum(d,axis=2)-d)).sum(axis=2)-D*H
    net=D.cumsum(axis=1);clock=H.cumsum(axis=1)
    coarse=(H*(2*net-D)).cumsum(axis=1)-net*clock
    residual=within.cumsum(axis=1)
    den=np.maximum(ab*clock,1e-12)
    return coarse/den,residual/den
def features(x,h,K=60):
    c,r=calc(x,h,K); a=c+r
    ru=calc(x,np.ones_like(h),K)
    f={}
    def pack(c,r,mode,rev=1):
        a=c+rev*r
        s=lambda v: np.where(np.abs(v)>1e-10,np.sign(v),0)
        cond=s(c)*s(a)<0
        if mode=="local":cond=s(r)*s(a)<0
        if mode=="fixed":cond[:]=False;cond[:,2]=True
        cond[:,0]=False
        hit=cond.any(axis=1);k=cond.argmax(axis=1)
        ix=np.arange(len(c))
        return np.c_[hit,np.where(hit,(k+1)/3,0),np.where(hit,c[ix,k],0),np.where(hit,a[ix,k],0),np.where(hit,rev*r[ix,k],0)]
    f["front"]=pack(c,r,"front");f["duration"]=f["front"].copy();f["duration"][:,2:]=0
    f["reversed"]=pack(c,r,"front",-1)
    f["uniform"]=pack(*ru,"front")
    f["local"]=pack(c,r,"local");f["fixed"]=pack(c,r,"fixed")
    f["coarse"]=np.zeros_like(f["fixed"]);f["coarse"][:,2]=c[:,-1]
    ctx=np.c_[x.reshape(-1,3,K).sum(axis=2)/(np.abs(x).sum(axis=1,keepdims=True)+1e-12),np.log1p(h.reshape(-1,3,K).sum(axis=2))]
    return {k:np.c_[ctx,z] for k,z in f.items()}
def check():
    w=(np.arange(4**9)[:,None]>>np.arange(0,18,2))&3
    x=np.where(w<2,-1.,1.);h=1+2*(w%2)
    a=features(x,h,K=3);assert a["front"][:,-5].sum()==36092
    assert a["uniform"][:,-5].sum()==8192
    xr=x.reshape(-1,3,3)[:,:,::-1].reshape(-1,9)
    hr=h.reshape(-1,3,3)[:,:,::-1].reshape(-1,9)
    np.testing.assert_allclose(a["reversed"],features(xr,hr,K=3)["front"],atol=1e-15)
def compact(x,h):
    c,r=calc(x,h);a=c+r;sign=lambda q:np.where(np.abs(q)>1e-10,np.sign(q),0)
    cond=sign(c)*sign(a)<0;cond[:,0]=False
    yes=cond.any(axis=1);k=cond.argmax(axis=1);i=np.arange(len(x))
    dx=x.reshape(-1,3,60).sum(axis=2)
    ctx=np.c_[dx/(np.abs(x).sum(axis=1,keepdims=True)+1e-12),np.log1p(h.reshape(-1,3,60).sum(axis=2))]
    v=np.c_[yes,np.where(yes,(k+1)/3,0),*[np.where(yes,y[i,k],0) for y in (c,a,r)]]
    coarse=np.c_[ctx,c[:,-1]]
    simple=np.c_[np.sign(dx),np.sign(x[:,-1]),np.sign(x[:,-5:].sum(axis=1)),np.sign(x[:,-15:].sum(axis=1))]
    return dict(front=np.c_[ctx,v],coarse=coarse,signs=simple),yes
def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60);logs=np.log(np.maximum(mx[:,3],1e-300))
    stamp=lambda x:int(np.datetime64(x,"s").astype(int));ts=ht[ht>=stamp("2012-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    parts={};join=[];events=[]
    rules=(("old",120),("hour",60),("near",2),("ideal",0))
    for j in range(0,len(ts),512):
        origin=ts[j:j+512]-tr.H1
        want=origin[:,None]-60*np.arange(300,-1,-1)
        ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
        exists=(mt[ix]==want)&np.isfinite(logs[ix])&(mx[ix,3]>0)
        valid=exists[:,0]&True
        a0=[]
        for name,age in rules:
            e=301-age;b=e-181
            np.testing.assert_array_equal(want[:,e-1],origin-60*age)
            w=ix[:,b:e];vs=mx[w[:,1:],4]
            ok=exists[:,b:e].all(1)&np.isfinite(vs).all(1)&(vs>=0).all(1)&(np.where(np.isfinite(vs),vs,0).reshape(-1,3,60).sum(axis=2)>0).all(1)
            valid&=ok
            d=np.diff(np.where(ok[:,None],logs[w],0),axis=1);h=np.where(ok[:,None],vs,0)
            z,hit=compact(d,h);a0.append(hit)
            for k,v in z.items():parts.setdefault(name+"_"+k,[]).append(v)
        join.append(valid);events.append(np.stack(a0,axis=1))
    arms={k:np.concatenate(s) for k,s in parts.items()};ok=np.concatenate(join)&oo
    es=np.concatenate(events,axis=0);m=ok[ii]
    emb=stamp("2017-01-01")-20*tr.H1;early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
    names=("front","coarse","signs");gate=np.zeros((4,2),int);logs=[]
    def regimes(train):
        threshold=float(np.median(arms["near_coarse"][train,5]))
        return 2*es[:,2].astype(int)+(arms["near_coarse"][:,5]>threshold).astype(int)
    for yr in (2015,2016):
        a,b=stamp(f"{yr}-01-01"),stamp(f"{yr+1}-01-01")
        tr0=ok&(ts<a-20*tr.H1);ev=ok&(ts>=a)&(ts<b-20*tr.H1);ix=np.flatnonzero(ev)
        reg=regimes(tr0)[ix];prior0=float(yy[tr0].mean())
        pp={n:np.clip(prior0+.5*fit(arms["near_"+n],yy,tr0,ix),0,1) for n in names}
        yy0=yy[ix];rows=[]
        for r in range(4):
            q0=reg==r;nr=int(q0.sum())
            def ba(v):
                hit=v>prior0
                return float(.5*(hit[q0&yy0].mean()+(~hit[q0&~yy0]).mean()))
            base0=pp["coarse"];bs=float(np.mean((base0[q0]-yy0[q0])**2));bacc=ba(base0)
            for k,n in enumerate(("front","signs")):
                obj=pp[n];db=bs-float(np.mean((obj[q0]-yy0[q0])**2));da=ba(obj)-bacc
                flag=nr>=200 and db>0 and da>0
                gate[r,k]+=flag;rows.append((r,n,nr,db,da,int(flag)))
        logs.append(rows)
    choice=np.where(gate[:,0]==2,1,np.where(gate[:,1]==2,2,0))
    reg=regimes(long)[ii]
    preds={"base":q.copy()};active=m&(choice[reg]>0)
    for n in names:
        z=q.copy();z[m]=np.clip(q[m]+.5*fit(arms["near_"+n],yy,long,ii[m]),0,1)
        preds[n]=z
    cross=q.copy();matched=q.copy();alwaysshape=q.copy()
    for k,n in enumerate(("front","signs"),1):
        a=active&(choice[reg]==k)
        cross[a]=preds[n][a]
    matched[active]=preds["coarse"][active];alwaysshape[active]=preds["front"][active]
    preds["cross"]=cross;preds["matched_coarse"]=matched;preds["matched_front"]=alwaysshape
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(m.sum()),closures=int(active.sum()),grammar_closures=int(es[ii[m],2].sum()),train_gate=gate.tolist(),choice=choice.tolist(),train_diagnostics=logs,monitor_regime=np.bincount(reg[m],minlength=4).tolist(),n_long=int(long.sum()),pooled=summary(t,y,p,preds))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,valid=m,**preds)
if __name__=="__main__":run(Path(sys.argv[1]))
