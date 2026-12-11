"""H1-1250 M1 shape survives repartitioned intervals."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="H1-1250-phase-consensus-area-M1-before-fit"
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
    c,r=calc(x,h,K); a=c+r; gap=1 if K==3 else K//4
    def alternate(K,shift):
        ans=[]
        for end in (K,2*K,3*K):
            idx=[0]+list(range(K+shift,end,K))+[end]
            ds=np.stack([x[:,i:j].sum(1) for i,j in zip(idx,idx[1:])],axis=1)
            hs=np.stack([h[:,i:j].sum(1) for i,j in zip(idx,idx[1:])],axis=1)
            net=ds.cumsum(1)
            ans.append(((hs*(2*net-ds)).sum(1)-hs.sum(1)*net[:,-1])/np.maximum(np.abs(x[:,:end]).sum(1)*hs.sum(1),1e-12))
        return np.stack(ans,axis=1)
    g=np.stack([alternate(K,-gap),c,alternate(K,gap)],axis=2)
    s=lambda v: np.where(np.abs(v)>1e-10,np.sign(v),0)
    count=(s(g)*s(a[:,:,None])<0).sum(axis=2)
    zCount=np.ones_like(count)*3
    def pack(cond,sel="full"):
        cond=cond.copy();cond[:,0]=False
        hit=cond.any(axis=1);k=cond.argmax(axis=1);row=np.arange(len(c))
        if sel=="no_clock":k=np.where(hit,2,0)
        if sel in ("duration","no_clock"):
            q=np.zeros_like(hit)
            return np.c_[hit,np.where(hit,(k+1)/3,0),q,q,q]
        return np.c_[hit,np.where(hit,(k+1)/3,0),np.where(hit,c[row,k],0),np.where(hit,a[row,k],0),np.where(hit,count[row,k]/3,0)]
    fr=count==3
    f={"front":pack(fr),"duration":pack(fr,"duration"),"same_support_last":pack(fr,"no_clock"),
       "middle":pack(s(c)*s(a)<0),"majority":pack(count>=2),"any_phase":pack(count>=1),
       "phase_conflict":pack((s(g)!=0).all(axis=2)&(s(g)>0).any(axis=2)&(s(g)<0).any(axis=2)&(s(a)!=0))}
    f["coarse"]=np.zeros_like(f["front"]);f["coarse"][:,2]=c[:,-1]
    ctx=np.c_[x.reshape(-1,3,K).sum(axis=2)/(np.abs(x).sum(axis=1,keepdims=True)+1e-12),np.log1p(h.reshape(-1,3,K).sum(axis=2))]
    return {k:np.c_[ctx,z] for k,z in f.items()}
def check():
    w=(np.arange(4**9)[:,None]>>np.arange(0,18,2))&3
    x=np.where(w<2,-1.,1.);h=1+2*(w%2)
    a=features(x,h,K=3)
    for k,n in {"front":934,"middle":36092,"any_phase":143248,"majority":29098,"phase_conflict":102380}.items():assert a[k][:,-5].sum()==n,(k,a[k][:,-5].sum())
def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int));ts=ht[ht>=stamp("2012-01-01")]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    parts={};mask=[]
    for j in range(0,len(ts),512):
        want=(ts[j:j+512]-3*tr.H1)[:,None]-60*np.arange(180,-1,-1)
        ix=np.minimum(np.searchsorted(mt,want),len(mt)-1)
        closes=mx[ix,3]; vol=mx[ix[:,1:],4]
        keep=(mt[ix]==want).all(axis=1)&(closes>0).all(axis=1)&np.isfinite(closes).all(axis=1)&(vol>=0).all(axis=1)&np.isfinite(vol).all(axis=1)&(np.where(np.isfinite(vol),vol,0).reshape(-1,3,60).sum(axis=2)>0).all(axis=1)
        x=np.diff(np.log(np.where(keep[:,None],closes,1)),axis=1)
        h=np.where(keep[:,None],vol,0)
        m=features(x,h)
        for k,z in m.items():parts.setdefault(k,[]).append(z)
        mask.append(keep)
    arms={k:np.concatenate(v) for k,v in parts.items()};ok=np.concatenate(mask)&oo
    emb=stamp("2017-01-01")-20*tr.H1
    early=(ts<emb)&ok;long=early&(ts>=stamp("2013-01-01"));short=long&(ts>=stamp("2015-01-01"))
    mon=ok[ii];count={}; pp={"base":q.copy()};active=ok&(arms["front"][:,-5]>0)
    for k,z in arms.items():
        count[k]=[int(((z[:,-5]>0)&mask).sum()) for mask in (early,long,short)]+[int(((z[ii,-5]>0)&mon).sum())]
        for tag,train in (("long",long),("early",early),("short",short)):
            pr=q.copy()
            if train.sum()>=40 and (k in ("coarse","fixed") or (train&(z[:,-5]>0)).sum()>=40):pr[mon]=np.clip(q[mon]+.5*fit(z,yy,train,ii[mon]),0,1)
            pp[k+"_"+tag]=pr
    pp["cross"]=pp.pop("front_long")
    j=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(mon.sum()),closures=int(active[ii].sum()),counts=count,n_early=int(early.sum()),n_long=int(long.sum()),n_short=int(short.sum()),matched=summary(t[mon],y[mon],p[mon],{k:v[mon] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(j,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,valid=mon,**pp)
if __name__=="__main__":run(Path(sys.argv[1]))
