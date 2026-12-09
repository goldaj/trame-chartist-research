"""D1-762: time and event-support intersection for ROLEBRAID."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
from research.token_grammar.rolebraid_d1_759 import fields,pack,check
PROTOCOL="1815da04b18cc189f7cde00397511defac5b5ca5"
PARENT="6568f3f6ba4a2fa1d4dc4506cb3a736d3d1b2d75"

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
    a,b,v=fields(mt,mx,end,1)
    a5,b5,v5=fields(mt,mx,end,5)
    good=oo&ok&op&v&v5
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];pp={"base":q.copy()};counts={};age={}
    assert rich.sum()>short.sum()>500 and adj.any()
    m1=pack(a,b)
    m5=pack(a5,b5)
    closed1=(m1[:,0]>0)&good
    closed5=(m5[:,0]>0)&good
    common=closed1&closed5
    same=common&(m1[:,1]==m5[:,1])
    selected=common[ii]
    counts=dict(m1_only=int((closed1&~closed5)[ii].sum()),m5_only=int((closed5&~closed1)[ii].sum()),
                both=int(selected.sum()),same=int(same[ii].sum()))
    assert int(closed1[ii].sum())==1058 and int(closed5[ii].sum())==1047
    d={}
    for maskname,closed in (("matched",common),("same_time",same)):
        cut=closed[ii]
        e=int(np.count_nonzero(cut))
        d[maskname]=dict(n=e,train=dict(),fit=dict())
        if e<90:continue
        for label,train in (("short",short),("long",rich)):
            eligible=train&closed
            d[maskname]["train"][label]=int(eligible.sum())
            if eligible.sum()<90:continue
            local={"base":q.copy()}
            for k,x in (("minute",m1),("cross",m5)):
                dest=local[k]=q.copy()
                dest[cut]=np.clip(q[cut]+.5*fit(x,yy,eligible,ii[cut]),0,1)
                pp[f"{maskname}_{label}_{k}"]=dest
            a1=(local["minute"]>p)==y;a5=(local["cross"]>p)==y
            d[maskname]["fit"][label]=dict(pooled=summary(t,y,p,local),
              conditional=summary(t[cut],y[cut],p[cut],{k:v[cut] for k,v in local.items()}),
              m5_repairs=int((a5&~a1).sum()),m5_degrades=int((~a5&a1).sum()))
    result=dict(protocol=PROTOCOL,parent_protocol=PARENT,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,analyses=d)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=selected,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
