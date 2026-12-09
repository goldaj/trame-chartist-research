"""D1-747: transfer of screened 2012 to two fixed segmenters."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="6489110265c6103aa1223365601c70cc4aab5014"
from research.token_grammar.ballotresolve_d1_741 import pack as ballot, daily_fields, check
from research.token_grammar.inversionchain_d1_735 import pack as inversion
def run(out):
    check();root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2012-01-01"))&(ht%tr.DAY==0)]
    old,oo=gather(ht,np.log(hx[:,3]),ts,tr.DAY,1);yy=old[:,-1]>old[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(yy[ii],y)
    end=ts-2*tr.DAY
    s,a,b,proxy,v,ok=daily_fields(ht,hx,mt,mx,end)
    sp,ap,prev,_proxy,_v,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    good=oo&ok&op
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    full=(ts<embargo)&good
    is12=ts<stamp("2013-01-01")
    rich=full&~is12
    vol=np.r_[0,np.cumsum(mx[:,4]>0,dtype=np.int32)]
    act=lambda e:(vol[np.searchsorted(mt,e,side="right")]-vol[np.searchsorted(mt,e-tr.DAY,side="right")])
    now=act(end);old_volume=act(end-tr.DAY)
    strict=full&(~is12|((now>=72)&(old_volume>=72)))
    adj=good[ii]; private={}; exp={}
    for key,x in dict(inversion=inversion(s,b,a),ballot=ballot(a,b,v)).items():
        closed=x[:,0]>0;c=adj&closed[ii]
        pp={"base":q.copy()};counts={}
        for name,train in dict(long=rich,all12=full,cross=strict).items():
            trn=train&closed
            pp[name]=q.copy();pp[name][c]=np.clip(q[c]+.5*fit(x,yy,trn,ii[c]),0,1)
            assert np.array_equal(pp[name][~c],q[~c])
            counts[name]=dict(train=int(train.sum()),closed_train=int(trn.sum()),added12=int((train&is12).sum()),
                              closed12=int((trn&is12).sum()))
        exp[key]=dict(counts=counts,closed_monitor=int(c.sum()),pooled=summary(t,y,p,pp))
        private.update({key+"_"+k:v for k,v in pp.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(adj.sum()),experiments=exp)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**private)
if __name__=="__main__":
    run(Path(sys.argv[1]))
