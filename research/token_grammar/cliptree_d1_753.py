"""D1-753: saturation makes two temporal binary parses conflict."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read,summary
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.phasehandoff_d1_748 import daily_fields
from research.token_grammar.reciprocalecho_d1_749 import fields
PROTOCOL="100b83dcb41c08da36b5b7cdfd054a5e44b68d2c"
def pack(x,mode="full"):
    n,w=x.shape;res=np.zeros((n,5))
    def add(a,b):
        s=a+b
        return s if mode=="only_end" else np.clip(s,-1,1)
    left=np.zeros(n)
    for k in range(min(w,16)):
        left=add(left,x[:,k])
        if k+1 not in (4,8,16) or (mode=="fixed" and k+1!=8):
            continue
        tree=x[:,:k+1]
        while tree.shape[1]>1:
            tree=add(tree[:,::2],tree[:,1::2])
        l=np.round(np.clip(left,-1,1),12)
        r=np.round(np.clip(tree[:,0],-1,1),12)
        hit=(res[:,0]==0)&((np.sign(l)!=np.sign(r))|(mode=="fixed"))
        res[hit]=np.c_[np.ones(n),np.full(n,(k+1)/24),l,r,abs(l-r)][hit]
    return res


def check():
    a=np.array([[1.,1.,-1.,-1.]])
    z=pack(a)
    assert z[0,1]==4/24 and z[0,2]==-1 and z[0,3]==0
    assert not pack(a[:,:3])[0,0]
    assert not pack(a,"only_end")[0,0]
    np.testing.assert_array_equal(z,pack(np.c_[a,[.3],[.2],[-1.],[.5]]))
    rng=np.random.default_rng(20261209)
    assert not pack(rng.integers(-100,101,(4096,24))/100,"only_end").any()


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
    mat=dict(full=pack(a),coarse=pack(a5),fixed=pack(a,"fixed"),only_end=pack(a,"only_end"))
    for name,qx in mat.items():
        sel=ii[adj];closed=qx[sel,0]>0
        counts[name]=int(closed.sum());age[name]=float(24*np.mean(qx[sel,1][closed])) if closed.any() else None
        for label,train in (("short",short),("long",rich)):
            k=name+"_"+label
            c=adj&(qx[ii,0]>0);eligible=train&(qx[:,0]>0)
            pp[k]=q.copy()
            if eligible.any() and c.any():pp[k][c]=np.clip(q[c]+.5*fit(qx,yy,eligible,ii[c]),0,1)
    assert counts["only_end"]==0
    pp["cross"]=pp.pop("full_long")
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(rich.sum()),
      coverage=int(adj.sum()),counts=counts,mean_close_hours=age,
      matched=summary(t[adj],y[adj],p[adj],{k:v[adj] for k,v in pp.items()}),pooled=summary(t,y,p,pp))
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,adjustable=adj,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
