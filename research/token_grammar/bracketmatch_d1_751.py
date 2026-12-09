"""D1-751: close-only mask shared with the simple rivals."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
from research.token_grammar.bracketpardon_d1_750 import fields,pack,check
PROTOCOL="b12beb2084e67800ea9f4a523c623bdd96f3c520"
PARENT="be51b1d423b29c3a8854df0551ed67c629aae7bf"


def run(out):
    check();root=Path(".");f=root/"input"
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
    s,a,b,lo,hi,ok=daily_fields(ht,hx,mt,mx,end)
    _s,_a,prev,_lo,_hi,op=daily_fields(ht,hx,mt,mx,end-tr.DAY)
    a,v=fields(mt,mx,end,1)
    a5,v5=fields(mt,mx,end,5)
    good=oo&ok&op&v&v5
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    full=pack(*a)
    no_tail=pack(*a,"no_tail")
    immediate=pack(*a,"immediate")
    flat=full.copy()
    flat[:,3]=flat[:,0]
    mat=dict(full=full,no_tail=no_tail,immediate=immediate,flat=flat)
    closed=good&(full[:,0]>0); selected=closed[ii]
    assert (immediate[closed,0]>0).all() and (no_tail[closed,0]>0).all()
    assert (immediate[closed,1]<full[closed,1]).all()
    assert (no_tail[closed,1]<=full[closed,1]).all()
    for name,qx in mat.items():
        counts[name]=int((adj&(qx[ii,0]>0)).sum())
        age[name]=float(24*np.mean(qx[ii[selected],1]))
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            eligible=train&closed
            assert eligible.any()
            pp[k]=q.copy()
            pp[k][selected]=np.clip(q[selected]+.5*fit(qx,yy,eligible,ii[selected]),0,1)
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,parent_protocol=PARENT,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int((short&closed).sum()),n_long=int((rich&closed).sum()),
      coverage=int(adj.sum()),closed_origins=int(selected.sum()),counts_without_matching=counts,mean_close_hours_on_selected=age,
      conditional=summary(t[selected],y[selected],p[selected],{k:v[selected] for k,v in pp.items()}),
      pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=selected,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
