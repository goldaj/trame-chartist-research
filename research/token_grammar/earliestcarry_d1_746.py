"""D1-746: extend DIALECTCARRY to properly screened 2012."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
PROTOCOL="df7178aa21cb9271905fa48b76704200e4a144c8"
from research.token_grammar.dialectcarry_d1_742 import route,pack,check,daily_fields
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
    s,a,b,proxy,ok=daily_fields(ht,hx,mt,mx,end)
    sp,ap,prev,_proxy,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    sw,aw,_week,_q,ow=daily_fields(ht,hx,mt,mx,end-7*tr.DAY)
    good=oo&ok&op&ow
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    full=(ts<embargo)&good
    is12=ts<stamp("2013-01-01")
    rich=full&~is12
    vol=np.r_[0,np.cumsum(mx[:,4]>0,dtype=np.int32)]
    act=lambda e:(vol[np.searchsorted(mt,e,side="right")]-vol[np.searchsorted(mt,e-tr.DAY,side="right")])
    now=act(end);old_volume=act(end-tr.DAY)
    strict=full&(~is12|((now>=72)&(old_volume>=72)))
    adj=good[ii];pp={"base":q.copy()}
    mode=route(sp,ap);x=pack(s,b,mode);closed=x[:,0]>0;c=adj&closed[ii]
    counts={}
    for name,train in dict(short=short,long=rich,all12=full,cross=strict).items():
        trn=train&closed
        pp[name]=q.copy();pp[name][c]=np.clip(q[c]+.5*fit(x,yy,trn,ii[c]),0,1)
        n12=int((train&is12).sum())
        counts[name]=dict(train=int(train.sum()),closed_train=int(trn.sum()),added12=n12,
                          closed12=int((trn&is12).sum()),
                          activity12median=float(np.median(now[train&is12]/1440)) if n12 else None)
    if not (strict&is12).any():np.testing.assert_array_equal(pp["long"],pp["cross"])
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,coverage=int(adj.sum()),counts=counts,
      closed_monitor=int(c.sum()),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
