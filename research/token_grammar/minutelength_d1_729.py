"""D1-729: separate resolution and training length, fixed identical origin."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import split,check,gather,fit
PROTOCOL="216680f8e64d155ad8efe090a6d536cdefc4a7db"
def enc(ts,cl,t,threshold,step):
    results=[];fix=[];checks=[]
    for j in range(0,len(t),384):
        s=slice(j,j+384)
        x,m=gather(ts,cl,t[s],step,tr.DAY//step)
        checks.extend(m.tolist())
        results.append(split(x,threshold[s]));fix.append(split(x,threshold[s],True))
    return np.concatenate(results),np.concatenate(fix),np.array(checks)
def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    pos=(mx[:,4]>0).astype(np.int32);pref=np.r_[0,pos.cumsum(dtype=np.int32)]
    datestr=lambda d:int(np.datetime64(d,"s").astype(int))
    ts=ht[(ht>=datestr("2013-01-01"))&(ht%tr.DAY==0)]
    prev,co=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1)
    yy=prev[:,-1]>prev[:,0]
    ev=np.searchsorted(ts,t)
    assert np.array_equal(ts[ev],t) and np.array_equal(yy[ev],y)
    end=ts-2*tr.DAY
    seed,so=gather(ht,np.log(hx[:,3]),end-tr.DAY,tr.DAY,20)
    th=np.maximum(.001,1.5*np.median(abs(np.diff(seed,axis=1)),axis=1))
    w=end[:,None]-6*tr.H1*np.arange(4,-1,-1)
    ix=np.minimum(np.searchsorted(mt,w),len(mt)-1)
    trade=(mt[ix]==w).all(1)&(np.diff(pref[ix+1],axis=1)>0).all(1)
    xx,fx,ok=enc(ht,np.log(hx[:,3]),end,th,tr.H1)
    xy,fy,oy=enc(mt,np.log(mx[:,3]),end,th,60)
    mask=ok&oy&trade&co&so
    embargo=datestr("2017-01-01")-20*tr.DAY
    short=(ts>=datestr("2015-01-01"))&(ts<embargo)&mask
    rich=(ts<embargo)&mask
    assert short.sum()>650 and rich.sum()>short.sum()
    pred={"base":q.copy()};adj=mask[ev]
    for s,x,xf in (("hour",xx,fx),("minute",xy,fy)):
        for mode,fx0 in (("event",x),("fixed",xf)):
            for age,trn in (("short",short),("long",rich)):
                name=s+"_"+mode+"_"+age
                pred[name]=q.copy();ii=ev[adj]
                pred[name][adj]=np.clip(q[adj]+.5*fit(fx0,yy,trn,ii),0,1)
    pred["cross"]=pred.pop("minute_event_long")
    def score(pv,sel):
        a=pv[sel]>p[sel];yy=y[sel];return .5*(a[yy].mean()+(~a[~yy]).mean())
    matched={k:v[adj] for k,v in pred.items()}
    ss={k:float(score(v,adj)) for k,v in pred.items()}
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      zero_trade_excluded_in_monitor=int((~trade[ev]).sum()),coverage=int(adj.sum()),
      min_train_long=int(ts[rich].min()),oldest_short=int(ts[short].min()),latest_train=int(ts[rich].max()),
      observed_boundary={k:float(x[ev[adj],0].mean()) for k,x in (("hour",xx),("minute",xy))},
      new_minute_boundaries=int(((xy[ev,0]>xx[ev,0])&adj).sum()),
      minute_effect_long=ss["cross"]-ss["hour_event_long"],minute_effect_short=ss["minute_event_short"]-ss["hour_event_short"],
      interaction=ss["cross"]-ss["hour_event_long"]-ss["minute_event_short"]+ss["hour_event_short"],
      matched=summary(t[adj],y[adj],p[adj],matched),pooled=summary(t,y,p,pred))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pred)
if __name__=="__main__":
    run(Path(sys.argv[1]))
