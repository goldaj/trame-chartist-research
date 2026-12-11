"""Unequal-rate tokens: two compositions with identical available market observations."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.valid_two_token_scheduled_bands import parse
from research.trame_parallel.gram_async_world_refresh_barrier import refresh

def as_daily(t,y):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days[:,None]+tr.H1*np.arange(24))
    j=np.minimum(j,len(t)-1)
    ok=(t[j]==days[:,None]+tr.H1*np.arange(24)).all(1)&np.isfinite(y[j]).all((1,2))
    q=y[j[ok]]
    return days[ok],np.c_[q[:,0,0],q[:,:,1].max(1),q[:,:,2].min(1),q[:,-1,3],q[:,:,4].sum(1)]

WARM=64; C=24
stamp=lambda x:int(np.datetime64(x,"s").astype(int))
def streams(t,rows,u):
    p=rows[:,3]; use=np.isfinite(p)&(p>0);t,p=t[use],p[use]
    for part in np.split(np.arange(len(t)),np.flatnonzero(np.diff(t)!=u)+1):
        if len(part)<C+WARM+5:continue
        dates=t[part]; z=np.log(p[part])
        change=np.diff(z)
        v=np.lib.stride_tricks.sliding_window_view(change,C+1)
        mid=np.median(np.abs(v[:,:-1]),axis=1)
        r=v[:,-1]; at=np.arange(C+1,len(part))
        xf=np.abs(r)>1.5*mid
        xs=dates[at]%(3*u)==0
        slow=(z[at]-z[at-3]); m3=np.sqrt(3)*mid
        flag=lambda g,d:np.where(g>0,2+(np.abs(g)>d),1-(np.abs(g)>d)).astype(int)
        f=flag(r,2.5*mid);s=flag(slow,m3)
        fdates=dates[at][xf];sdates=dates[at][xs]
        rec=[(int(t0),0,int(t0),0,int(v0)) for t0,v0 in zip(fdates,f[xf])]
        rec.extend((int(t0),1,int(t0),0,int(v0)) for t0,v0 in zip(sdates,s[xs]))
        yield dates,rec
def features(parts,cut,unit):
    mods=("barrier","fast","slow","open")
    dest={k:np.zeros((len(cut),11)) for k in mods}; marks={k:[] for k in mods}
    for clock,rec in parts:
        a=refresh(rec);b=refresh(rec,"fast")
        c=tuple((t,old[::-1],lead[::-1],-z) for t,old,lead,z in refresh([(t,1-k,o,v,x) for t,k,o,v,x in rec],"fast"))
        lo=clock[C+WARM];hi=clock[-1]
        dates={}
        for name,rows in zip(mods[:3],(a,b,c)):
            sel=[z for z in rows if None not in z[1]]
            if not sel:continue
            ts=np.array([z[0] for z in sel]);marks[name].extend(ts[ts>=lo].tolist())
            where=np.flatnonzero((cut>=lo)&(cut<=hi)); k=np.searchsorted(ts,cut[where],"right")-1
            q=k>=1;where,k=where[q],k[q]
            def snap(j):
                tick,values,_,order=sel[j]
                u,v=values
                return (u[0],u[-1],v[0],v[-1],tick,order)
            out=np.array([snap(i) for i in k],dtype=float)
            f,s=(2*(out[:,i]>=2)-1 for i in (1,3))
            fa=(cut[where]-out[:,0])/unit; sa=(cut[where]-out[:,2])/unit
            age=(cut[where]-out[:,4])/unit
            dest[name][where]=np.c_[np.ones(len(k)),f,s,(out[:,1]==0)|(out[:,1]==3),(out[:,3]==0)|(out[:,3]==3),f*s,np.minimum(fa,12)/12,np.minimum(sa,12)/12,np.minimum(age,12)/12,out[:,5],np.sign(fa-sa)]
            dates[name]=(where,out)
        # Re-read both known voices at the common issuance time, without waiting.
        tf=np.array([a for a,k,o,v,x in rec if k==0]);sf=np.array([x for a,k,o,v,x in rec if k==0])
        tt=np.array([a for a,k,o,v,x in rec if k==1]);ss=np.array([x for a,k,o,v,x in rec if k==1])
        where=np.flatnonzero((cut>=lo)&(cut<=hi))
        i=np.searchsorted(tf,cut[where],"right")-1;j=np.searchsorted(tt,cut[where],"right")-1
        ok=(i>=0)&(j>=0);where,i,j=where[ok],i[ok],j[ok]
        if len(where):
            f,s=(2*(a>=2)-1 for a in (sf[i],ss[j]));fa=(cut[where]-tf[i])/unit;sa=(cut[where]-tt[j])/unit
            dest["open"][where]=np.c_[np.ones(len(i)),f,s,(sf[i]==0)|(sf[i]==3),(ss[j]==0)|(ss[j]==3),f*s,np.minimum(fa,12)/12,np.minimum(sa,12)/12,np.zeros((len(i),2)),np.sign(fa-sa)]
    return dest,marks
def run(out,mode):
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    h=mode=="H1";u=tr.H1 if h else tr.DAY
    dt,base=tr.hourly(root,54) if h else tr.daily_record(root,38)
    t,y,p,q=(dt[n] for n in ("t","y","prior","cut" if h else "additive"))
    assert len(t)==(43800 if h else 1826) and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);keep=ht<tr.END;ht,hx=ht[keep],hx[keep]
    lt,lx=(ht,hx) if h else as_daily(ht,hx)
    if not h:lt=lt+u
    ts=ht[(ht>=stamp("2012-01-01"))&((ht%u)==0)]
    hist,oo=gather(ht,np.log(hx[:,3]),ts,u,1); yy=hist[:,-1]>hist[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    cut=ts-(3 if h else 2)*u
    mat,markers=features(list(streams(lt,lx,u)),cut,u)
    barrier=mat["barrier"]; opened=mat["open"]
    mat.update(barrier_ages=barrier[:,[0,6,7,8,9,10]],barrier_without_order=barrier[:,:9],
        open_signs=opened[:,[0,1,2,3,4,5]],open_fast_only=opened[:,[0,1,3,6]],open_slow_only=opened[:,[0,2,4,7]],
        open_ages=opened[:,[0,6,7,10]])
    common=oo&np.logical_and.reduce([z[:,0]>0 for z in mat.values()]); eligible=common[ii]
    emb=stamp("2017-01-01")-20*u;lo=stamp("2013-01-01");hi=stamp("2015-01-01")
    forecasts={"base":q.copy()}
    for name,z in mat.items():
        for label,low in (("long",lo),("short",hi),("early",stamp("2012-01-01"))):
            train=common&(ts>=low)&(ts<emb); key=name+"_"+label
            forecasts[key]=q.copy()
            if train.sum()>=40:
                forecasts[key][eligible]=np.clip(q[eligible]+.5*fit(z,yy,train,ii[eligible]),0,1)
    forecasts["cross"]=forecasts.pop("barrier_long")
    support={}; anchor=set(markers["barrier"]);ep=set(cut[ii[eligible]])
    for name,z in markers.items():
        a,b=set(z)&ep,anchor&ep
        support[name]=dict(closes=len(a),intersection=len(a&b),union=len(a|b))
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol="ASYNC-WORLD-REFRESH-BARRIER-"+mode,source=tr.SOURCE,reference_sha256=base,monitor_eligible=int(eligible.sum()),train_long=int((common&(ts>=lo)&(ts<emb)).sum()),boundary_support=support,pooled=summary(t,y,p,forecasts))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**forecasts)
if __name__=="__main__":
    assert sys.argv[2] in ("H1","D1")
    run(Path(sys.argv[1]),sys.argv[2])
