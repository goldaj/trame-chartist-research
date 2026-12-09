"""Fixed UTC-midnight MONITOR, causal staggered D1 training labels."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.tailrank_d1_755 import pack,check,fields
PROTOCOL="eb8588f5a5266bf988d21f8a3a531f23fff5c4c7"
PHASE=np.arange(4)*6*tr.H1

def labels(t,x,end):
    left=end-tr.DAY
    i=np.minimum(np.searchsorted(t,left),len(t)-1)
    j=np.minimum(np.searchsorted(t,end),len(t)-1)
    ok=(t[i]==left)&(t[j]==end)&(j-i==24)
    return x[j,3]>x[i,3],ok


def guard(ht,hx,mt,mx,pref,end):
    w=end[:,None]-tr.H1*np.arange(24,-1,-1)
    j=np.minimum(np.searchsorted(ht,w),len(ht)-1)
    i=np.minimum(np.searchsorted(mt,w),len(mt)-1)
    sign=lambda x:np.sign(np.round(x,12))
    h=sign(np.diff(np.log(hx[j,3]),axis=1));m=sign(np.diff(np.log(mx[i,3]),axis=1))
    return ((ht[j]==w).all(1)&(mt[i]==w).all(1)&(np.diff(i,axis=1)==60).all(1)
      &(np.diff(pref[i[:,::6]+1],axis=1)>0).all(1)&(h==m).all(1))


def tokens(ht,hx,mt,mx,pref,end):
    a,b,_head,v=fields(mt,mx,end,1)
    g=guard(ht,hx,mt,mx,pref,end)&guard(ht,hx,mt,mx,pref,end-tr.DAY)
    return pack(a,b),v&g


def check_phase():
    ticks=np.arange(80)*tr.H1
    prices=np.ones((80,5))
    prices[:,3]=np.arange(80,dtype=float)+1
    end=(40*tr.H1+PHASE)[None,:]
    up,ok=labels(ticks,prices,end)
    assert up.all() and ok.all()
    prices[41:,3]=1
    dn,ok=labels(ticks,prices,end)
    assert dn[0,0] and not dn[0,1:].any() and ok.all()
    _,missing=labels(np.delete(ticks,39),np.delete(prices,39,axis=0),end)
    assert not missing.any()


def weighted(x,y,w,b):
    w=w/w.sum()
    mu=w@x
    sd=np.maximum(1.,np.sqrt(w@((x-mu)**2)))
    a=(x-mu)/sd
    v=(b-mu)/sd
    return v@np.linalg.solve(a.T@(w[:,None]*a)+.1*np.eye(x.shape[1]),a.T@(w*(y-w@y)))


def run(out):
    check();check_phase()
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    pref=np.r_[0,np.cumsum(mx[:,4]>0,dtype=np.int32)]
    base_tokens,ok0=tokens(ht,hx,mt,mx,pref,end)
    ready=oo&ok0
    embargo=stamp("2017-01-01")-20*tr.DAY
    pre=(ts+PHASE[-1]<embargo)
    a=ts[pre];assert np.max(a+PHASE[-1])<embargo<t.min()
    starts=a[:,None]+PHASE
    states=np.zeros((len(a),4,5));oks=np.zeros((len(a),4),bool)
    states[:,0]=base_tokens[pre];oks[:,0]=ok0[pre]
    for k in range(1,4):
        states[:,k],oks[:,k]=tokens(ht,hx,mt,mx,pref,starts[:,k]-2*tr.DAY)
    sy,oky=labels(ht,hx,starts)
    agreement=sy[:,0]==yy[pre]
    capable=oks.all(1)&oky.all(1)&oo[pre]
    group=capable&agreement&(states[:,:,0]>0).all(1)
    closed=(base_tokens[:,0]>0)&ready
    eval0=closed[ii];ev=ii[eval0]
    pred={"base":q.copy()};detail={}
    for name,expand in (("short",False),("long",True)):
        recent=np.ones(len(a),bool) if expand else a>=stamp("2015-01-01")
        yes=group&recent
        X,Y=states[yes],sy[yes]
        idx=(a[yes]//tr.DAY)%4
        rows=np.arange(len(X));B=base_tokens[ev]
        arm={"a":(X[:,0],Y[:,0],np.ones(len(X))),
             "b":(np.repeat(X[:,0],4,axis=0),np.repeat(Y[:,0],4),np.full(4*len(X),.25)),
             "c":(X[rows,idx],Y[rows,idx],np.ones(len(X))),
             "d":(X.reshape(-1,5),Y.ravel(),np.full(4*len(X),.25))}
        hist=closed&(ts<embargo)
        if not expand:hist&=ts>=stamp("2015-01-01")
        assert len(X)>100
        detail[name]=dict(groups=len(X),raw_labels_four=Y.size,
            assigned_phase_histogram=np.bincount(idx,minlength=4).tolist(),
            discrepant_groups=int(np.count_nonzero(np.any(Y!=Y[:,[0]],axis=1))),
            adjacent_phase_disagreement=(Y[:,1:]!=Y[:,:-1]).mean(0).tolist(),
            rows_with_quarter_input_and_label=int((capable&recent).sum()),
            nonmatching_canonical_at_zero=int((capable&recent&~agreement).sum()),
            previous_historical_closed=int(hist.sum()))
        for k,(x,z,w) in arm.items():
            dest=pred[k+"_"+name]=q.copy()
            dest[eval0]=np.clip(q[eval0]+.5*weighted(x,z,w,B),0,1)
        orig=pred["prior_grammar_"+name]=q.copy()
        orig[eval0]=np.clip(q[eval0]+.5*fit(base_tokens,yy,hist,ev),0,1)
        da=pred["a_"+name];db=pred["b_"+name]
        detail[name]["clone_max_error"]=float(np.max(abs(da-db)))
        assert detail[name]["clone_max_error"]<1e-12
        np.testing.assert_array_equal(da>p,db>p)
    pred["cross"]=pred.pop("d_long")
    def repairs(a,b):
        g=(pred[a]>p)==y;h=(pred[b]>p)==y
        return dict(repairs=int((g&~h).sum()),degrades=int((~g&h).sum()))
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,monitor_closed=int(eval0.sum()),diagnostics=detail,
      matched=summary(t,y,p,pred),repairs_cross_a_long=repairs("cross","a_long"),
      latest_train_close=int((a+PHASE[-1]).max()),first_monitor_target=int(t.min()),train_embargo=int(embargo))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=eval0,**pred)

if __name__=="__main__":
    run(Path(sys.argv[1]))
