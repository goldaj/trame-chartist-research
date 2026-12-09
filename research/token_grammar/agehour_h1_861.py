"""H1-861. Extra 2012 Bitstamp data vs a budget-neutral replacement."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, recordrelay_h1_860 as r, doublemandate_h1_857 as d
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="f85135b0518b14c2ae31ac75e4b0a2c62aab926b"

def replace(old,new,h):
    use=old.copy()
    for hour in range(24):
        r=np.flatnonzero(old&(h==hour))
        z=np.flatnonzero(new&(h==hour))
        n=min(len(r),len(z))
        use[r[:n]]=False;use[z[:n]]=True
    assert use.sum()==old.sum()
    return use

def check():
    a=np.array([0,0,1,1,1],bool);b=np.array([1,1,0,0,0],bool)
    h=np.array([0,1,0,1,0])
    np.testing.assert_array_equal(replace(a,b,h),[1,1,0,0,1])
    r.check();d.check()

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.hourly(root,54);t,y,p,q=(dt[n] for n in ("t","y","prior","cut"))
    assert len(t)==43800 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60);ts=ht
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.H1,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-3*tr.H1
    a,ao=r.make(mt,mx,end);b,bo=d.make(mt,mx,end)
    want=end[:,None]-60*np.arange(59,-1,-1)
    j=np.minimum(np.searchsorted(mt,want),len(mt)-1)
    activity=(mx[j,4]>0).sum(1)
    got=(mt[j]==want).all(1)&oo
    st=lambda x:int(np.datetime64(x,"s").astype(int))
    age=ts<st("2013-01-01")
    embargo=st("2017-01-01")-20*tr.H1
    panels={}
    predout={}
    for name,fts,support,expected in (("recordrelay",a,ao,4810),("doublemandate",b,bo,14094)):
        good=support&oo
        x=fts["full"];flag=x[:,0]>0
        use=good[ii]&flag[ii]
        recent=good&(~age)&(ts<embargo)&flag
        assert recent.sum()==expected
        ancient=got&good&age
        active=ancient&(activity>=30)
        prev=ancient&flag;more=active&flag
        # The anchor hours for sampling are venue UTC closure hours, all known pre-fit.
        h=ts//tr.H1%24
        substitute=replace(recent,more,h)
        arms={"recent":recent,"full_2012":recent|prev,"cross":recent|more,"replace":substitute}
        pp={"base":q.copy()}
        for k,m in arms.items():
            pp[k]=q.copy();pp[k][use]=np.clip(q[use]+.5*fit(x,yy,m,ii[use]),0,1)
        panels[name]=dict(n_2012=int(ancient.sum()),n_2012_active=int(active.sum()),closed_2012=int(prev.sum()),
           closed_2012_active=int(more.sum()),activity_median_2012=float(np.median(activity[ancient])) if ancient.any() else None,
           n_train={k:int(m.sum()) for k,m in arms.items()},
           by_hour_active=np.bincount(h[more],minlength=24).tolist(),n_replaced=int((substitute&age).sum()),
           results=summary(t,y,p,pp))
        predout.update({name+"_"+k:v for k,v in pp.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      grammar_sha256={v.__name__:sha256(Path(v.__file__).read_bytes()).hexdigest() for v in (r,d)},
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,panels=panels)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**predout)
if __name__=="__main__":
    run(Path(sys.argv[1]))
