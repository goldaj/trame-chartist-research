"""Forecast from only lexically emitted tokens, not retrospectively assigned cuts."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.gram_deferred_lexicon_availability import parse,learn
WARM=64
C=24
stamp=lambda x:int(np.datetime64(x,"s").astype(int))
MODES=("lex","short","reverse_words","association","fixed","delay_fixed","letter")
def as_daily(t,y):
    days=t[t%tr.DAY==0]; j=np.searchsorted(t,days[:,None]+tr.H1*np.arange(24))
    j=np.minimum(j,len(t)-1)
    ok=(t[j]==days[:,None]+tr.H1*np.arange(24)).all(1)&np.isfinite(y[j]).all((1,2))
    q=y[j[ok]]
    return days[ok],np.c_[q[:,0,0],q[:,:,1].max(1),q[:,:,2].min(1),q[:,-1,3],q[:,:,4].sum(1)]
def segments(t,rows,u):
    valid=(rows[:,3]>0)&np.isfinite(rows[:,3])
    t=t[valid];price=rows[valid,3]
    for part in np.split(np.arange(len(t)),np.flatnonzero(np.diff(t)!=u)+1):
        if len(part)<C+WARM+2:continue
        dr=np.diff(np.log(price[part]))
        x=np.lib.stride_tricks.sliding_window_view(dr,C+1)
        p=x[:,-1];big=np.abs(p)>np.median(np.abs(x[:,:-1]),axis=1)
        v=np.where(p>0,1+big,-1-big)
        yield t[part][C+1:],v.astype(int)

def token_stream(v,name,lex,assoc,delay):
    # Input is signed magnitude; lexicon alphabet is 0..3 ordered by magnitude/sign.
    x=np.searchsorted(np.array([-2,-1,1,2]),v)
    if name in ("lex","short","reverse_words","association"):
        L=lex if name in ("lex","short") else tuple(w[::-1] for w in lex) if name=="reverse_words" else assoc
        return parse(x,L,short=name=="short")
    w=1 if name=="letter" else 2
    n=len(x);r=np.arange(w,n+1,w)
    if name=="delay_fixed":
        cdf=np.cumsum(delay)/sum(delay);u=np.random.default_rng(591).random(len(r))
        avail=np.maximum.accumulate(r+np.searchsorted(cdf,u,side="right"))
    else:avail=r
    return tuple((int(i-w),int(i),int(j),tuple(x[i-w:i])) for i,j in zip(r,avail) if j<=n)
def fields(parts,ts,cut,name,lex,assoc,delay):
    rows=np.zeros((len(ts),14)); stamps=[];physical=[];nwait=np.zeros(3,int);pos=None
    for t,v in parts:
        streams=token_stream(v,name,lex,assoc,delay)
        if len(streams)<4:continue
        z=np.array([(a,b,c) for a,b,c,w in streams],int); ends=t[z[:,2]-1];nwait+=np.bincount(z[:,2]-z[:,1],minlength=3)
        stamps.append(ends[z[:,2]>WARM]);physical.append(t[z[z[:,2]>WARM,1]-1])
        signed=np.array([-2,-1,1,2]); payload=np.array([(len(w)/3,*[list(w).count(i)/len(w) for i in range(4)],sum(signed[list(w)])/6) for a,b,c,w in streams])
        sel=np.flatnonzero((cut>=t[WARM-1])&(cut<=t[-1]))
        last=np.searchsorted(ends,cut[sel],side="right")-1
        use=last>=1;sel,last=sel[use],last[use]
        assert (ends[last]<=cut[sel]).all()
        age=(cut[sel]-ends[last])/(t[1]-t[0])
        rows[sel]=np.c_[np.ones(len(last)),payload[last],payload[last-1],age/4]
        if pos is None:pos=np.zeros((len(ts),4))
        jj=np.searchsorted(t,cut[sel]); assert (t[jj]==cut[sel]).all()
        tx=np.searchsorted(signed,v[jj]);pos[sel]=np.eye(4)[tx]
    return rows,(np.concatenate(stamps) if stamps else np.array([],int)),nwait,pos
def run(out,mode):
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    h=mode=="H1";u=tr.H1 if h else tr.DAY
    dt,base=tr.hourly(root,54) if h else tr.daily_record(root,38)
    t,y,p,q=(dt[n] for n in ("t","y","prior","cut" if h else "additive"))
    assert len(t)==(43800 if h else 1826) and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);keep=ht<tr.END;ht,hx=ht[keep],hx[keep]
    lt,lx=(ht,hx) if h else as_daily(ht,hx)
    ts=ht[(ht>=stamp("2012-01-01"))&((ht%u)==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,u,1); yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    cut=ts-(3 if h else 2)*u
    parts=list(segments(lt,lx,u));emb=stamp("2017-01-01")-20*u
    lo=stamp("2013-01-01");hi=stamp("2015-01-01")
    fits=[v[(z>=lo)&(z<emb)] for z,v in parts]
    a=[np.searchsorted(np.array([-2,-1,1,2]),v) for v in fits]
    lex=learn(a);assoc=learn(a,metric="association")
    delay=np.zeros(3,int)
    for v in a:
        delay+=np.bincount([c-b for s,b,c,w in parse(v,lex)],minlength=3)
    assert len(lex)==12 and delay.sum()>0
    matrices={};markers={};waiting={}
    for name in MODES:
        f=fields(parts,ts,cut,name,lex,assoc,delay)
        matrices[name],markers[name],waiting[name],_=f
        if name=="lex":pos=f[3]
    w=matrices["lex"]
    matrices.update(duration=w[:,[0,1,7,13]],latest_word=w[:,[0,1,2,3,4,5,6,13]],last_letter=np.c_[w[:,0],pos],lex_plus_letter=np.c_[w,pos])
    common=oo&np.logical_and.reduce([z[:,0]>0 for z in matrices.values()]); eligible=common[ii]
    forecasts={"base":q.copy()}
    for name,z in matrices.items():
        for label,low in (("long",lo),("short",hi),("early",stamp("2012-01-01"))):
            train=common&(ts>=low)&(ts<emb); key=name+"_"+label
            forecasts[key]=q.copy()
            if train.sum()>=40:
                forecasts[key][eligible]=np.clip(q[eligible]+.5*fit(z,yy,train,ii[eligible]),0,1)
    forecasts["cross"]=forecasts.pop("lex_long")
    support={}; anchor=set(markers["lex"]); ep=set(t[eligible])
    for name,z in markers.items():
        a,b=set(z)&ep,anchor&ep
        support[name]=dict(closes=len(a),intersection=len(a&b),union=len(a|b))
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol="DEFERRED-LEXICON-AVAILABILITY-"+mode,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),source=tr.SOURCE,reference_sha256=base,monitor_eligible=int(eligible.sum()),train_delay_counts=delay.tolist(),train_long=int((common&(ts>=lo)&(ts<emb)).sum()),train_short=int((common&(ts>=hi)&(ts<emb)).sum()),lexicon_sha256=sha256(json.dumps(lex).encode()).hexdigest(),association_lexicon_sha256=sha256(json.dumps(assoc).encode()).hexdigest(),boundary_support=support,waiting_all={k:v.tolist() for k,v in waiting.items()},pooled=summary(t,y,p,forecasts))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**forecasts)
if __name__=="__main__":
    assert sys.argv[2] in ("H1","D1")
    run(Path(sys.argv[1]),sys.argv[2])
