"""Choose a frozen cutoff policy using nested TRAIN only."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.trame_parallel.gram_learned_causal_cut_policy import tokenize,ba
WARM=64
C=24
stamp=lambda x:int(np.datetime64(x,"s").astype(int))
MODES=tuple(range(16))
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
def fields(parts,ts,cut,mode,cdf=None):
    rows=np.zeros((len(ts),10)); marks=[]
    for t,v in parts:
        z=np.array(tokenize(v,mode),int)
        if len(z)<3:continue
        end=t[z[:,1]-1];marks.append(end[z[:,1]>WARM])
        sel=np.flatnonzero((cut>=t[WARM-1])&(cut<=t[-1]))
        last=np.searchsorted(end,cut[sel],side="right")-1
        use=last>=1;sel,last=sel[use],last[use]
        k=z[last];p=z[last-1];age=(cut[sel]-end[last])/(t[1]-t[0])
        assert (age>=0).all()
        w=(k[:,1]-k[:,0])/6;prev=(p[:,1]-p[:,0])/6
        rows[sel]=np.c_[np.ones(len(k)),w,k[:,3]/6,np.sign(k[:,3]),prev,p[:,3]/6,np.sign(p[:,3]),age/6,np.abs(k[:,3])/k[:,4],np.abs(p[:,3])/p[:,4]]
    return rows,(np.concatenate(marks) if marks else np.array([],int))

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
    hist,oo=gather(ht,np.log(hx[:,3]),ts,u,1); yy=hist[:,-1]>hist[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    cut=ts-(3 if h else 2)*u
    parts=list(segments(lt,lx,u));emb=stamp("2017-01-01")-20*u
    lo=stamp("2013-01-01");hi=stamp("2015-01-01")
    fields_by_policy={};bound={}
    for k in MODES:
        fields_by_policy[k],bound[k]=fields(parts,ts,cut,k)
    common=oo&np.logical_and.reduce([z[:,0]>0 for z in fields_by_policy.values()]); eligible=common[ii]
    rng=np.random.default_rng(5159);yfalse=yy.copy()
    # Circular permutation by whole calendar weeks inside each TRAIN year (no cross-year visits).
    for yr in (2013,2014,2015,2016):
        a,b=stamp(f"{yr}-01-01"),stamp(f"{yr+1}-01-01")
        z=np.flatnonzero(common&(ts>=a)&(ts<b)&(ts<emb))
        shift=(7*tr.DAY//u)*int(rng.integers(8,29));yfalse[z]=np.roll(yy[z],shift)
    folds=[]; track={}; trash={}
    for year in (2014,2015,2016):
        a,b=stamp(f"{year}-01-01"),stamp(f"{year+1}-01-01")
        aa=common&(ts>=lo)&(ts<a-20*u);bb=common&(ts>=a)&(ts<min(b,emb))
        assert aa.sum()>=100 and bb.sum()>=100
        folds.append((int(aa.sum()),int(bb.sum())))
        for k,m in fields_by_policy.items():
            z=fit(m,yy,aa,np.flatnonzero(bb))>0
            track.setdefault(k,[]).append(ba(yy[bb],z))
            zz=fit(m,yfalse,aa,np.flatnonzero(bb))>0
            trash.setdefault(k,[]).append(ba(yfalse[bb],zz))
    select=lambda p,opts:min(opts,key=lambda k:(-sum(p[k]),k))
    winner=select(track,MODES);negative=select(trash,MODES);fixed=select(track,(0,15))
    candidates=dict(best=winner,best_fixed=fixed,negative_selection=negative,escape=0,revisit=15,original=10)
    forecasts={"base":q.copy()}; z=fields_by_policy[winner];select_conf={}
    def pred(name,x,low=lo):
        train=common&(ts>=low)&(ts<emb)
        r=q.copy()
        r[eligible]=np.clip(q[eligible]+.5*fit(x,yy,train,ii[eligible]),0,1)
        forecasts[name]=r
    for name,k in candidates.items():pred(name,fields_by_policy[k])
    pred("duration",z[:,[0,1,4,7]]);pred("short_decoder",z,hi)
    forecasts["cross"]=forecasts.pop("best")
    anchors=set(bound[winner]);ep=set(t[eligible])
    for name,k in candidates.items():
        a,b=set(bound[k])&ep,anchors&ep
        select_conf[name]=dict(closes=len(a),intersection=len(a&b),union=len(a|b))
    out.mkdir(parents=True,exist_ok=True)
    pack=dict(protocol="LEARNED-CAUSAL-CUT-POLICY-"+mode,source=tr.SOURCE,reference_sha256=base,monitor_eligible=int(eligible.sum()),selection_folds=folds,train_policy_scores=track,permuted_policy_scores=trash,choice=candidates,boundary_support=select_conf,pooled=summary(t,y,p,forecasts))
    (out/"metrics.json").write_text(json.dumps(pack,indent=2,sort_keys=True)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**forecasts)
if __name__=="__main__":
    assert sys.argv[2] in ("H1","D1")
    run(Path(sys.argv[1]),sys.argv[2])
