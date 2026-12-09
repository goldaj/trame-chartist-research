"""D1-781: different TRAIN targets, unchanged MONITOR direction label."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr, polybeat_d1_771 as r, oddletter_d1_776 as o
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="bda287fc2d9bbfa65fb9775a11909a5f9431bef8"

def label(a):
    s=np.sign(a);z=(a>0).astype(float)
    m=np.median(abs(a))
    assert m>0 and z.std()>0
    d=np.minimum(1,abs(a)/m)
    modes={"big":s*d,"small":s*(1-d),"binary":z,"ternary":s*(abs(a)>m)}
    for k in ("big","small","ternary"):
        q=modes[k];sd=q.std()
        assert sd>0
        modes[k]=(q-q.mean())*z.std()/sd+z.mean()
        np.testing.assert_allclose([modes[k].mean(),modes[k].std()],[z.mean(),z.std()],atol=1e-14)
    return modes,m

def check():
    a=np.array([.01,.02,-.03,-.05,-.10,.40,-.8,1.])
    b=a.copy();b[0]*=2
    u,_=label(a);v,_=label(b)
    np.testing.assert_array_equal(u["binary"],v["binary"])
    assert np.any(u["big"]!=v["big"])
    v=np.r_[a,b];t=np.arange(len(v))<len(a);w,_=label(v[t]);v[~t]*=2
    z,_=label(v[t]);np.testing.assert_equal(w,z)
    r.check();o.check()

def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);growth=old[:,1]-old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(growth[ii]>0,y)
    end=ts-2*tr.DAY
    panels={};predout={}
    for name,grammar,original in (("polybeat",r,53.3598),("oddletter",o,53.7321)):
        z,valid=grammar.forms(mt,mx,end);x=z["full"];good=oo&valid
        flag=x[:,0]>0
        closed=good&flag
        adj=closed[ii];ca=ii[adj]
        pp={"base":q.copy()};medians={};size={}
        for tag,begin in (("long","2013-01-01"),("short","2015-01-01")):
            tr0=(ts>=stamp(begin))&(ts<stamp("2017-01-01")-20*tr.DAY)&closed
            assert ts[tr0].max()<ts[ca].min()
            vals,md=label(growth[tr0]);medians[tag]=float(md);size[tag]=int(tr0.sum())
            for key,lab in vals.items():
                k="cross" if key=="big" and tag=="long" else key+"_"+tag
                yy=np.zeros(len(ts));yy[tr0]=lab
                pp[k]=q.copy();pp[k][adj]=np.clip(q[adj]+.5*fit(x,yy,tr0,ca),0,1)
        res=summary(t,y,p,pp)
        assert abs(res["scores"]["binary_long"]["ba"]*100-original)<.0001
        panels[name]=dict(results=res,median_log_abs_move=medians,closed_monitor=int(adj.sum()),n_train=size)
        predout.update({name+"_"+k:v for k,v in pp.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,grammar_sha256={v.__name__:sha256(Path(v.__file__).read_bytes()).hexdigest() for v in (r,o)},
      h1_sha256=tr.SOURCE,reference_sha256=base,panels=panels)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,**predout)
if __name__=="__main__":
    run(Path(sys.argv[1]))
