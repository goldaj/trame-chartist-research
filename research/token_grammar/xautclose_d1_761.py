"""Bounded D1 XAU/USD bid archive pilot: fixed 17 UTC close quotient."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.minutelength_h1_814 import gather,fit
from research.token_grammar.xausyncext_h1_844 import SUMS,SOURCE,source,metrics
PROTOCOL="04a6f8f2861ec23a10684367e91089909978f932"

def run(out):
    root=Path(".");f=root/"input"
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t,y,p,q=(dt[n] for n in ("t","y","prior","additive"))
    assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    px=np.log(hx[:,3]); past,oo=gather(ht,px,ts,tr.DAY,1);lab=past[:,-1]>past[:,0]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t) and np.array_equal(lab[ii],y)
    e=ts-tr.DAY-7*tr.H1; b,bo=gather(ht,px,e,tr.DAY,1);btc=b[:,1]-b[:,0]
    gold=source(root/"exotic830")
    z=np.array([[gold.get(int(k-j*tr.DAY),np.nan) for j in (2,1,0)] for k in e])
    eligible=np.isfinite(z).all(1)&bo&oo
    short=(ts>=stamp("2015-01-01"))&(ts<stamp("2017-01-01")-20*tr.DAY)&eligible
    long=(ts<stamp("2017-01-01")-20*tr.DAY)&eligible
    c=eligible[ii];sel=ii[c]
    weeks=len(np.unique((t[c]//86400+3)//7))
    coverage=dict(short=int(short.sum()),long=int(long.sum()),monitor=int(c.sum()),weeks=weeks)
    if short.sum()<20 or long.sum()<45 or c.sum()<35 or weeks<10:
        out.mkdir(parents=True,exist_ok=True)
        (out/"metrics.json").write_text(json.dumps(dict(protocol=PROTOCOL,fit=False,source=SOURCE,coverage=coverage),sort_keys=True,indent=2)+"\n")
        return
    assert e[long].max()<e[sel].min()
    clip=lambda a:np.c_[np.nan_to_num(np.tanh(a/.03)),np.nan_to_num(np.sign(np.round(a,12)))]
    old=z[:,1]-z[:,0]; new=z[:,2]-z[:,1]
    projected=(b[:,1]-z[:,2])-(b[:,0]-z[:,1])
    np.testing.assert_allclose(projected[eligible],(btc-new)[eligible],atol=1e-12,rtol=0)
    weekday=(e//tr.DAY+3)%7
    mat=dict(gold=clip(btc-new),btc=clip(btc),lagged=clip(btc-old),
             separate=np.c_[clip(btc),clip(new)],cal=np.c_[np.sin(weekday*2*np.pi/7),np.cos(weekday*2*np.pi/7)])
    pp={"base":q.copy()}
    for label,train in (("short",short),("long",long)):
        for name,x in mat.items():
            k=name+"_"+label
            pp[k]=q.copy();pp[k][c]=np.clip(q[c]+.5*fit(x,lab,train,sel),0,1)
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      input_xau_sha=SUMS,source=SOURCE,fit=True,coverage=coverage,input_btc_sha=tr.SOURCE,reference_sha256=base,n_short=int(short.sum()),n_long=int(long.sum()),
      matched=metrics(t[c],y[c],p[c],{k:v[c] for k,v in pp.items()}))
    result["pooled"]={k:dict(ba=float(tr.ba(tr.confusion(y,v,p).sum(0))),brier=float(np.mean((v-y)**2))) for k,v in pp.items()}
    mo=tr.month(t)
    result["monthly"]={}
    for m in np.unique(mo[c]):
        k=c&(mo==m)
        two_classes=y[k].any() and not y[k].all()
        result["monthly"][str(m)]=dict(n=int(k.sum()),ba={a:float(tr.ba(tr.confusion(y[k],v[k],p[k]).sum(0))) if two_classes else None for a,v in pp.items()})
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t,y=y,prior=p,support=c,**pp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
