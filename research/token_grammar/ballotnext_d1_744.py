"""D1-744: forecast the next semantic closure state, not market direction."""
import json,sys
from hashlib import sha256
from pathlib import Path
import numpy as np
from sklearn import __version__ as sklearn_version
from sklearn.linear_model import LogisticRegression
from research.token_grammar import triscope as tr
from research.token_grammar.wickchoir import read
from research.token_grammar.ballotresolve_d1_741 import daily_fields
from research.token_grammar.ballotrich_d1_743 import richpack
PROTOCOL="241cac3682d493f9fd1d96041b335a33866a72b2"


def token(c):
    return np.where(c[:,0]==0,0,np.where(c[:,1]<=.5,1,2))


def scores(t,y,forecasts):
    n=len(y); out={}; tab={}
    _,inv=np.unique(tr.month(t),return_inverse=True)
    ct=np.bincount(inv)
    draws=np.random.default_rng(20261207).integers(len(ct),size=(2000,len(ct)))
    for k,p in forecasts.items():
        z=p.argmax(1);conf=np.bincount(3*y+z,minlength=9).reshape(3,3)
        loss=-np.log2(np.clip(p[np.arange(n),y],1e-14,1))
        out[k]=dict(bits=float(loss.mean()),accuracy=float((z==y).mean()),
                    balanced=float((np.diag(conf)/conf.sum(1)).mean()),confusion=conf.tolist())
        tab[k]=np.bincount(inv,weights=loss)/1.
    delta={}
    for k in ("freq","compact","markov"):
        a=(tab["rich"]-tab[k])[draws].sum(1)/ct[draws].sum(1)
        delta["rich-"+k]=dict(bits=out["rich"]["bits"]-out[k]["bits"],ci95=np.quantile(a,[.025,.975]).tolist())
    return dict(models=out,paired_month=delta)


def run(out):
    root=Path(".");f=root/"input"
    pins=tr.validate_minute_sources(f,root/"input-manifest.json")
    assert sha256(tr.files(f,"H1")[0].read_bytes()).hexdigest()==tr.SOURCE
    dt,base=tr.daily_record(root,38);t=dt["t"];assert len(t)==1826 and t.max()<tr.END
    ht,hx=read("H1",f,tr.H1);mt,mx=read("M1",f,60)
    stamp=lambda x:int(np.datetime64(x,"s").astype(int))
    ts=ht[(ht>=stamp("2013-01-01"))&(ht%tr.DAY==0)]
    ii=np.searchsorted(ts,t)
    assert np.array_equal(ts[ii],t)
    def build(end):
        s,a,b,proxy,v,ok=daily_fields(ht,hx,mt,mx,end)
        c,d=richpack(a,b,v)
        return c,np.c_[c,d],ok
    c,x,ok=build(ts-2*tr.DAY)
    target,_x,oy=build(ts)
    prev=token(c); y=token(target)
    good=ok&oy
    embargo=stamp("2017-01-01")-20*tr.DAY
    short=(ts>=stamp("2015-01-01"))&(ts<embargo)&good
    rich=(ts<embargo)&good
    adj=good[ii];sel=ii[adj];obs={}
    allp={}
    for name,trn in (("short",short),("long",rich)):
        yy=y[trn];cc=np.bincount(yy,minlength=3)+1
        table=np.bincount(3*prev[trn]+yy,minlength=9).reshape(3,3)+1
        pp=dict(freq=np.broadcast_to(cc/cc.sum(),(len(sel),3)).copy(),
                markov=table[prev[sel]]/table.sum(1)[prev[sel],None])
        for k,fx in (("compact",c),("rich",x)):
            z=fx[trn];mu=z.mean(0);sd=np.maximum(z.std(0),1.)
            m=LogisticRegression(C=.1,max_iter=400,random_state=744)
            m.fit((z-mu)/sd,yy);assert m.classes_.tolist()==[0,1,2]
            pp[k]=m.predict_proba((fx[sel]-mu)/sd)
        obs[name]=dict(train=int(trn.sum()),preceding_tokens=np.bincount(prev[trn],minlength=3).tolist(),
                       label_frequency=np.bincount(yy,minlength=3).tolist(),
                       **scores(t[adj],y[sel],pp))
        allp.update({name+"_"+k:v for k,v in pp.items()})
    result=dict(protocol=PROTOCOL,implementation_sha256=sha256(Path(__file__).read_bytes()).hexdigest(),
      minute_pins=pins,h1_sha256=tr.SOURCE,reference_sha256=base,sklearn=sklearn_version,coverage=int(adj.sum()),
      label_frequency=np.bincount(y[sel],minlength=3).tolist(),results=obs,btc_direction_tested=False)
    out.mkdir(parents=True,exist_ok=True)
    (out/"metrics.json").write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    np.savez_compressed(out/"private_predictions.npz",t=t[adj],y=y[sel],**allp)
if __name__=="__main__":
    run(Path(sys.argv[1]))
